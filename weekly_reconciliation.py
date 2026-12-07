"""
weekly_reconciliation.py
Home-Based Employment Preservation Accommodation (HBEPA)
Weekly FLSA Payroll Batch Reconciliation Engine with Fault-Tolerant Retries

Operationalizes Gate 3 / Gate 4 weekly payroll reconciliation:
1. Aggregates verified weekly HBEPA-PRES remote presence hours per participant.
2. Enforces FLSA overtime review flags (> 40.0 hours/week) and zero false work certification.
3. Routes unclosed or mismatched VPN/MFA shifts to Form HBEPA-303 / SEC-01 human review
   without blocking verified shift payouts or triggering termination.
4. Executes payroll batch transmission with bounded exponential backoff retries.
"""

from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Dict, List
import hashlib
import json
import time
import uuid

class TransientPayrollSyncError(Exception):
    """Raised when the external payroll processor endpoint temporarily times out."""

@dataclass
class WeeklyShiftRecord:
    entry_id: str
    employee_id: str
    date_str: str
    hours_logged: float
    vpn_verified: bool
    mfa_verified: bool
    clocked_out: bool

@dataclass
class WeeklyPayrollBatchItem:
    employee_id: str
    week_ending: str
    verified_hbepa_pres_hours: float
    overtime_review_flagged: bool
    held_entries_for_review: List[str]
    productive_work_certified: bool
    batch_hash: str

class WeeklyFLSAReconciliationEngine:
    """Weekly FLSA-aligned payroll batch reconciler with non-punitive retry logic."""

    def __init__(self, max_retries: int = 3, base_delay_seconds: float = 0.02):
        self.max_retries = max_retries
        self.base_delay_seconds = base_delay_seconds
        self.audit_log: List[Dict[str, str]] = []

    def _append_audit(self, action: str, target_id: str, details: str) -> str:
        prev_hash = self.audit_log[-1]["event_hash"] if self.audit_log else "0" * 64
        timestamp = datetime.now(timezone.utc).isoformat()
        payload = json.dumps(
            {
                "action": action,
                "target_id": target_id,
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
                "target_id": target_id,
                "details": details,
                "prev_hash": prev_hash,
                "event_hash": event_hash,
            }
        )
        return event_hash

    def reconcile_week(
        self, week_ending: str, shifts: List[WeeklyShiftRecord]
    ) -> List[WeeklyPayrollBatchItem]:
        """Groups weekly shifts by employee_id and separates verified hours from review flags."""
        grouped: Dict[str, List[WeeklyShiftRecord]] = {}
        for shift in shifts:
            grouped.setdefault(shift.employee_id, []).append(shift)

        batch_items: List[WeeklyPayrollBatchItem] = []
        for employee_id, emp_shifts in sorted(grouped.items()):
            verified_hours = 0.0
            held_ids: List[str] = []

            for s in emp_shifts:
                if s.clocked_out and s.vpn_verified and s.mfa_verified:
                    verified_hours += s.hours_logged
                else:
                    held_ids.append(s.entry_id)
                    self._append_audit(
                        action="SHIFT_ROUTED_TO_FORM_HBEPA_303_REVIEW",
                        target_id=s.entry_id,
                        details=(
                            f"Employee {employee_id} shift on {s.date_str} held for supportive "
                            "Form HBEPA-303 / SEC-01 review; auto-termination blocked."
                        ),
                    )

            verified_hours = round(verified_hours, 2)
            overtime_flagged = verified_hours > 40.0
            digest_payload = json.dumps(
                {
                    "employee_id": employee_id,
                    "week_ending": week_ending,
                    "verified_hbepa_pres_hours": verified_hours,
                    "overtime_review_flagged": overtime_flagged,
                    "productive_work_certified": False,
                },
                sort_keys=True,
            )
            batch_hash = hashlib.sha256(digest_payload.encode("utf-8")).hexdigest()

            batch_items.append(
                WeeklyPayrollBatchItem(
                    employee_id=employee_id,
                    week_ending=week_ending,
                    verified_hbepa_pres_hours=verified_hours,
                    overtime_review_flagged=overtime_flagged,
                    held_entries_for_review=held_ids,
                    productive_work_certified=False,
                    batch_hash=batch_hash,
                )
            )
        return batch_items

    def transmit_batch_with_retry(
        self, week_ending: str, batch: List[WeeklyPayrollBatchItem], simulate_flaky: bool = False
    ) -> bool:
        """Transmits weekly HBEPA-PRES batch with exponential backoff retries."""
        attempts = 0
        for attempt in range(1, self.max_retries + 1):
            attempts = attempt
            try:
                if simulate_flaky and attempt == 1:
                    raise TransientPayrollSyncError("Payroll processor gateway timeout")
                self._append_audit(
                    action="WEEKLY_PAYROLL_BATCH_TRANSMITTED",
                    target_id=week_ending,
                    details=(
                        f"Transmitted {len(batch)} medical-blind HBEPA-PRES records on attempt "
                        f"{attempts}/{self.max_retries}."
                    ),
                )
                return True
            except TransientPayrollSyncError as exc:
                if attempt < self.max_retries:
                    time.sleep(self.base_delay_seconds * (2 ** (attempt - 1)))
                else:
                    self._append_audit(
                        action="WEEKLY_BATCH_QUEUED_ADMINISTRATIVE_HOLD",
                        target_id=week_ending,
                        details=(
                            f"Payroll sync deferred after {attempts} attempts ({exc}); "
                            "HBEPA-PRES balances preserved for next cycle."
                        ),
                    )
                    return False
        return False

if __name__ == "__main__":
    engine = WeeklyFLSAReconciliationEngine(max_retries=3, base_delay_seconds=0.01)
    sample_shifts = [
        WeeklyShiftRecord("SHF-001", "EMP-2026-0042", "2026-12-07", 8.0, True, True, True),
        WeeklyShiftRecord("SHF-002", "EMP-2026-0042", "2026-12-08", 8.0, True, True, True),
        WeeklyShiftRecord("SHF-003", "EMP-2026-0042", "2026-12-09", 8.0, True, True, True),
        WeeklyShiftRecord("SHF-004", "EMP-2026-0042", "2026-12-10", 8.0, True, True, True),
        WeeklyShiftRecord("SHF-005", "EMP-2026-0042", "2026-12-11", 8.0, True, True, True),
        WeeklyShiftRecord("SHF-006", "EMP-2026-0088", "2026-12-07", 8.0, False, True, True),
    ]

    reconciled = engine.reconcile_week("2026-12-11", sample_shifts)
    transmitted = engine.transmit_batch_with_retry("2026-12-11", reconciled, simulate_flaky=True)

    print(f"[Weekly FLSA] Batch Transmitted: {transmitted} ({len(reconciled)} employees)")
    for item in reconciled:
        print(
            f"  - {item.employee_id}: {item.verified_hbepa_pres_hours}h HBEPA-PRES | "
            f"OT Flag={item.overtime_review_flagged} | Held={item.held_entries_for_review}"
        )
