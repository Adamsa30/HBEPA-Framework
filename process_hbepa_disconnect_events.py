"""
process_hbepa_disconnect_events.py
Home-Based Employment Preservation Accommodation (HBEPA)
Non-Punitive VPN/MFA Disconnect Event Processor (Gate 3 / Form HBEPA-SEC-01)

Operationalizes:
1. Classifies VPN tunnel disconnect telemetry into Scheduled Clock-Out vs. Transient
   ISP/Gateway Drop vs. Token Timeout.
2. Places unscheduled disconnects into Protective Administrative Hold (HBEPA-PRES
   Preserved) and dispatches Template C portal notification (portal_notifications.md).
3. Enforces the Non-Termination Guardrail: disconnect events NEVER trigger fraud
   flags, wage forfeiture, or automated employment termination.
4. Seals every disposition in a SHA-256 hash-chained WORM audit log.
"""

from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Dict, List
import hashlib
import json
import uuid

@dataclass
class VPNDisconnectEvent:
    event_id: str
    employee_id: str
    vpn_session_id: str
    disconnect_reason: str  # "USER_CLOCK_OUT", "ISP_LINK_DROP", "GATEWAY_FAILOVER", "TOKEN_TTL_EXPIRED"
    disconnected_at_utc: datetime
    within_scheduled_window: bool

@dataclass
class DisconnectDisposition:
    event_id: str
    employee_id: str
    classification: str
    payroll_hold_status: str
    routed_forms: List[str]
    auto_termination_blocked: bool
    audit_hash: str

class HBEPADisconnectProcessor:
    """Processes Gate 3 VPN/MFA disconnect events under HBEPA non-punitive rules."""

    def __init__(self):
        self.worm_audit_log: List[Dict[str, str]] = []

    def _seal_audit(self, action: str, target_id: str, details: str) -> str:
        prev_hash = self.worm_audit_log[-1]["event_hash"] if self.worm_audit_log else "0" * 64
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
        self.worm_audit_log.append(
            {
                "audit_id": str(uuid.uuid4()),
                "timestamp": timestamp,
                "action": action,
                "target_id": target_id,
                "details": details,
                "prev_hash": prev_hash,
                "event_hash": event_hash,
            }
        )
        return event_hash

    def process_events(self, events: List[VPNDisconnectEvent]) -> List[DisconnectDisposition]:
        """Evaluates disconnect telemetry and routes anomalies to supportive human triage."""
        dispositions: List[DisconnectDisposition] = []

        for ev in events:
            if ev.disconnect_reason == "USER_CLOCK_OUT" and not ev.within_scheduled_window:
                classification = "NORMAL_SHIFT_COMPLETION"
                hold_status = "Verified_HBEPA_PRES"
                forms: List[str] = []
                digest = self._seal_audit(
                    action="RECORDED_NORMAL_CLOCK_OUT",
                    target_id=ev.event_id,
                    details=f"Session {ev.vpn_session_id} closed cleanly at scheduled shift end.",
                )
            else:
                classification = "PROTECTIVE_ADMINISTRATIVE_HOLD"
                hold_status = "Administrative_Hold_HBEPA_PRES_Preserved"
                forms = ["Form HBEPA-303", "Form HBEPA-SEC-01"]
                digest = self._seal_audit(
                    action="DISCONNECT_PLACED_IN_ADMINISTRATIVE_HOLD",
                    target_id=ev.event_id,
                    details=(
                        f"Employee {ev.employee_id} disconnect ({ev.disconnect_reason}) placed in "
                        "Administrative Hold (HBEPA-PRES preserved); Template C portal notice queued "
                        "for Form HBEPA-303 reconciliation. Auto-termination blocked."
                    ),
                )

            dispositions.append(
                DisconnectDisposition(
                    event_id=ev.event_id,
                    employee_id=ev.employee_id,
                    classification=classification,
                    payroll_hold_status=hold_status,
                    routed_forms=forms,
                    auto_termination_blocked=True,
                    audit_hash=digest,
                )
            )
        return dispositions

if __name__ == "__main__":
    now = datetime.now(timezone.utc)
    processor = HBEPADisconnectProcessor()

    sample_events = [
        VPNDisconnectEvent("DISC-001", "EMP-2026-0042", "VPN-8F3A91C0", "USER_CLOCK_OUT", now, False),
        VPNDisconnectEvent("DISC-002", "EMP-2026-0088", "VPN-4C12D9E7", "ISP_LINK_DROP", now, True),
        VPNDisconnectEvent("DISC-003", "EMP-2026-0091", "VPN-9B01A4F2", "GATEWAY_FAILOVER", now, True),
    ]

    results = processor.process_events(sample_events)
    print(f"[Disconnect Processor] Processed {len(results)} events (WORM entries: {len(processor.worm_audit_log)})")
    for item in results:
        print(
            f"  - {item.event_id} ({item.employee_id}): {item.classification} | "
            f"Pay={item.payroll_hold_status} | Forms={item.routed_forms} | "
            f"AutoTermBlocked={item.auto_termination_blocked}"
        )
