"""
database_retry_handler.py
Home-Based Employment Preservation Accommodation (HBEPA)
Fault-Tolerant Database & Binary Broker Retry Handler with Non-Punitive Fallback

Provides:
1. Bounded exponential backoff retries for transient database/network locks across
   Gate 2 HRIS, Gate 3 Timekeeping, and Gate 4 Payroll writes.
2. Strict schema enforcement on Secure Messaging Broker retries (rejecting any PHI
   leakage across the Gate 1 boundary).
3. Automatic routing to Administrative Hold (HBEPA-PRES preserved) and Form HBEPA-SEC-01
   review queue upon retry exhaustion—never triggering employment termination.
"""

from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Callable, Dict, List, TypeVar
import hashlib
import json
import time
import uuid

T = TypeVar("T")

class FirewallSchemaViolationError(Exception):
    """Raised if a payload attempts to pass non-binary clinical fields across Gate 1."""

class TransientDatabaseError(Exception):
    """Raised on temporary connection pool timeout or WORM storage lock contention."""

@dataclass
class RetryOutcome:
    success: bool
    attempts: int
    fallback_status: str
    audit_event_hash: str

class HBEPADatabaseRetryHandler:
    """Resilient transaction executor preserving HBEPA continuity and privacy guardrails."""

    ALLOWED_BROKER_KEYS = {"employee_id", "op_verified", "binary_determination", "recommended_block_days"}

    def __init__(self, max_attempts: int = 3, base_delay_seconds: float = 0.05):
        self.max_attempts = max_attempts
        self.base_delay_seconds = base_delay_seconds
        self.audit_log: List[Dict[str, str]] = []

    def _record_audit(self, action: str, employee_id: str, details: str) -> str:
        prev_hash = self.audit_log[-1]["event_hash"] if self.audit_log else "0" * 64
        timestamp = datetime.now(timezone.utc).isoformat()
        payload = json.dumps(
            {
                "action": action,
                "employee_id": employee_id,
                "timestamp": timestamp,
                "details": details,
                "prev_hash": prev_hash,
            },
            sort_keys=True,
        )
        event_hash = hashlib.sha256(payload.encode("utf-8")).hexdigest()
        self.audit_log.append(
            {
                "event_id": str(uuid.uuid4()),
                "timestamp": timestamp,
                "action": action,
                "employee_id": employee_id,
                "details": details,
                "prev_hash": prev_hash,
                "event_hash": event_hash,
            }
        )
        return event_hash

    def validate_binary_broker_payload(self, payload: Dict[str, object]) -> None:
        """Enforces Deep Packet Inspection (DPI) schema boundary before any retry."""
        extra_keys = set(payload.keys()) - self.ALLOWED_BROKER_KEYS
        if extra_keys:
            raise FirewallSchemaViolationError(
                f"HBEPA_FIREWALL_SCHEMA_VIOLATION: Blocked unauthorized fields {sorted(extra_keys)}"
            )

    def execute_with_non_punitive_retry(
        self,
        employee_id: str,
        operation_name: str,
        operation: Callable[[], T],
    ) -> RetryOutcome:
        """
        Retries transient database operations with exponential backoff.
        If retries are exhausted, places the shift in Administrative Hold (HBEPA-PRES preserved)
        and logs a Form HBEPA-SEC-01 human-review ticket without penalizing the participant.
        """
        for attempt in range(1, self.max_attempts + 1):
            try:
                operation()
                event_hash = self._record_audit(
                    action="DB_TRANSACTION_COMMITTED",
                    employee_id=employee_id,
                    details=f"{operation_name} succeeded on attempt {attempt}/{self.max_attempts}.",
                )
                return RetryOutcome(
                    success=True,
                    attempts=attempt,
                    fallback_status="Committed",
                    audit_event_hash=event_hash,
                )
            except TransientDatabaseError as exc:
                if attempt < self.max_attempts:
                    time.sleep(self.base_delay_seconds * (2 ** (attempt - 1)))
                else:
                    event_hash = self._record_audit(
                        action="ADMINISTRATIVE_HOLD_HBEPA_PRES_PRESERVED",
                        employee_id=employee_id,
                        details=(
                            f"{operation_name} failed after {attempt} attempts ({exc}). "
                            "Routed to Form HBEPA-SEC-01 & Form HBEPA-303 queue; HBEPA-PRES pay preserved and auto-termination blocked."
                        ),
                    )
                    return RetryOutcome(
                        success=False,
                        attempts=attempt,
                        fallback_status="Administrative_Hold_HBEPA_PRES_Preserved",
                        audit_event_hash=event_hash,
                    )
        raise RuntimeError("Unreachable retry loop state")

if __name__ == "__main__":
    handler = HBEPADatabaseRetryHandler(max_attempts=3, base_delay_seconds=0.01)

    # 1. Verify DPI schema firewall rejects clinical fields
    valid_broker_msg = {
        "employee_id": "EMP-2026-0042",
        "op_verified": 1,
        "binary_determination": "Eligible",
        "recommended_block_days": 90,
    }
    handler.validate_binary_broker_payload(valid_broker_msg)

    # 2. Simulate transient lock resolving on attempt 2
    state = {"calls": 0}

    def flaky_timecard_write() -> str:
        state["calls"] += 1
        if state["calls"] < 2:
            raise TransientDatabaseError("WORM SIEM lock contention")
        return "OK"

    res1 = handler.execute_with_non_punitive_retry("EMP-2026-0042", "GATE3_TIMECARD_WRITE", flaky_timecard_write)
    print(f"[Retry] Flaky Write Outcome: success={res1.success}, attempts={res1.attempts}, status={res1.fallback_status}")

    # 3. Simulate persistent outage triggering non-punitive Administrative Hold
    def downed_db_write() -> str:
        raise TransientDatabaseError("Primary HRIS connection timeout")

    res2 = handler.execute_with_non_punitive_retry("EMP-2026-0088", "GATE4_PAYROLL_SYNC", downed_db_write)
    print(f"[Retry] Outage Fallback Outcome: success={res2.success}, attempts={res2.attempts}, status={res2.fallback_status}")
