"""
hbepa_gate_orchestrator.py
Home-Based Employment Preservation Accommodation (HBEPA)
Three-Gate Operational Workflow & Compliance Orchestrator

Reference Implementation based on the HBEPA Technical Operations Specification.
Enforces strict logical separation between Medical Validation, Accommodation
Authorization, Network Security/Timekeeping, and Wage-and-Hour Payroll layers.

Note: This software prototype models a proposed policy framework for academic,
legal, HR, and legislative research. It does not establish an existing legal
entitlement.
"""

from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum
from typing import Dict, List, Optional
import hashlib
import json
import uuid


class MedicalEligibilityStatus(Enum):
    ELIGIBLE = "Eligible"
    ADDITIONAL_INFO_REQUIRED = "Additional Information Required"
    NOT_ELIGIBLE = "Not Eligible"


class AccommodationStatus(Enum):
    PENDING_MEDICAL = "Pending Medical Validation"
    AUTHORIZED = "Authorized"
    PAUSED_ANOMALY = "Paused - Security/Session Anomaly"
    EXPIRED_REVIEW = "Expired - Pending Interactive Review"
    TERMINATED = "Terminated"


class TimeClassificationCode(Enum):
    APPROVED_HBEPA_TIME = "Approved Employment Preservation Accommodation Time"
    PRODUCTIVE_WORK = "Productive Work Performed"
    MEAL_REST_PERIOD = "Meal/Rest Period"
    UNAPPROVED_ABSENCE = "Unapproved Absence"


@dataclass
class AuditEvent:
    event_id: str
    timestamp_utc: str
    gate: str
    actor_role: str
    employee_id: str
    action: str
    details: Dict[str, str]
    previous_hash: str
    event_hash: str = ""

    def __post_init__(self):
        payload = json.dumps({
            "event_id": self.event_id,
            "timestamp_utc": self.timestamp_utc,
            "gate": self.gate,
            "actor_role": self.actor_role,
            "employee_id": self.employee_id,
            "action": self.action,
            "details": self.details,
            "previous_hash": self.previous_hash,
        }, sort_keys=True)
        self.event_hash = hashlib.sha256(payload.encode("utf-8")).hexdigest()


class ImmutableAuditLog:
    """Tamper-evident append-only audit log for HBEPA compliance."""

    def __init__(self):
        self._events: List[AuditEvent] = []

    def record(self, gate: str, actor_role: str, employee_id: str, action: str, details: Dict[str, str]) -> AuditEvent:
        prev_hash = self._events[-1].event_hash if self._events else "0" * 64
        event = AuditEvent(
            event_id=str(uuid.uuid4()),
            timestamp_utc=datetime.now(timezone.utc).isoformat(),
            gate=gate,
            actor_role=actor_role,
            employee_id=employee_id,
            action=action,
            details=details,
            previous_hash=prev_hash,
        )
        self._events.append(event)
        return event

    def verify_integrity(self) -> bool:
        prev_hash = "0" * 64
        for event in self._events:
            if event.previous_hash != prev_hash:
                return False
            expected_payload = json.dumps({
                "event_id": event.event_id,
                "timestamp_utc": event.timestamp_utc,
                "gate": event.gate,
                "actor_role": event.actor_role,
                "employee_id": event.employee_id,
                "action": event.action,
                "details": event.details,
                "previous_hash": event.previous_hash,
            }, sort_keys=True)
            if hashlib.sha256(expected_payload.encode("utf-8")).hexdigest() != event.event_hash:
                return False
            prev_hash = event.event_hash
        return True

    @property
    def events(self) -> List[AuditEvent]:
        return list(self._events)


@dataclass
class ClinicalSubmission:
    """Stored strictly inside the isolated Occupational Health environment."""
    employee_id: str
    has_qualifying_condition: bool
    functional_limitations_summary: str
    expected_duration_days: int
    professional_certification_verified: bool
    driver_education_completed: bool
    submitted_at_utc: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())


class MedicalValidationGate:
    """
    Gate 1: Isolated Medical & Eligibility Validation Environment.
    Enforces Minimum-Information Principle and Binary Output Routing.
    """

    def __init__(self, audit_log: ImmutableAuditLog):
        self._isolated_medical_records: Dict[str, ClinicalSubmission] = {}
        self._binary_determinations: Dict[str, MedicalEligibilityStatus] = {}
        self._audit_log = audit_log

    def evaluate_submission(self, submission: ClinicalSubmission) -> MedicalEligibilityStatus:
        self._isolated_medical_records[submission.employee_id] = submission

        if not submission.professional_certification_verified:
            status = MedicalEligibilityStatus.ADDITIONAL_INFO_REQUIRED
        elif submission.has_qualifying_condition and not submission.driver_education_completed:
            status = MedicalEligibilityStatus.ELIGIBLE
        else:
            status = MedicalEligibilityStatus.NOT_ELIGIBLE

        self._binary_determinations[submission.employee_id] = status

        self._audit_log.record(
            gate="Gate 1 - Medical Validation",
            actor_role="Occupational Health Liaison",
            employee_id=submission.employee_id,
            action="ISSUED_BINARY_DETERMINATION",
            details={"determination": status.value},
        )
        return status

    def get_binary_status(self, employee_id: str) -> Optional[MedicalEligibilityStatus]:
        """Returns ONLY the binary string determination to HR administration."""
        return self._binary_determinations.get(employee_id)


@dataclass
class AccommodationProfile:
    employee_id: str
    status: AccommodationStatus
    approved_start_time: str
    approved_end_time: str
    approved_workdays: List[str]
    time_zone: str
    evaluation_interval_days: int
    effective_date: str
    review_date: str
    ordinary_production_duties_exempt: bool = True


class AccommodationAuthorizationGate:
    """
    Gate 2: HR Compliance Authorization Environment.
    Operates blind to clinical diagnostics; consumes only Gate 1 binary output.
    """

    def __init__(self, medical_gate: MedicalValidationGate, audit_log: ImmutableAuditLog):
        self._medical_gate = medical_gate
        self._profiles: Dict[str, AccommodationProfile] = {}
        self._audit_log = audit_log

    def authorize_accommodation(
        self,
        employee_id: str,
        approved_start_time: str,
        approved_end_time: str,
        approved_workdays: List[str],
        time_zone: str,
        evaluation_interval_days: int,
        effective_date: str,
        review_date: str,
    ) -> AccommodationProfile:
        if evaluation_interval_days not in (30, 60, 90):
            raise ValueError("Evaluation interval must be a fixed 30, 60, or 90-day block.")

        med_status = self._medical_gate.get_binary_status(employee_id)
        if med_status != MedicalEligibilityStatus.ELIGIBLE:
            raise PermissionError(
                f"Cannot authorize accommodation: Gate 1 status is '{med_status.value if med_status else 'Missing'}'."
            )

        profile = AccommodationProfile(
            employee_id=employee_id,
            status=AccommodationStatus.AUTHORIZED,
            approved_start_time=approved_start_time,
            approved_end_time=approved_end_time,
            approved_workdays=approved_workdays,
            time_zone=time_zone,
            evaluation_interval_days=evaluation_interval_days,
            effective_date=effective_date,
            review_date=review_date,
        )
        self._profiles[employee_id] = profile

        self._audit_log.record(
            gate="Gate 2 - Accommodation Authorization",
            actor_role="HR Compliance Director",
            employee_id=employee_id,
            action="ACTIVATED_ACCOMMODATION_BLOCK",
            details={
                "status": profile.status.value,
                "interval_days": str(evaluation_interval_days),
                "schedule": f"{approved_start_time}-{approved_end_time} ({time_zone})",
            },
        )
        return profile

    def trigger_checkpoint_review(self, employee_id: str, checkpoint_day: int) -> AccommodationStatus:
        """
        Enforces 30/60/90-day governance checkpoints.
        Expiration never commands automatic employment termination.
        """
        profile = self._profiles.get(employee_id)
        if not profile:
            raise KeyError(f"No accommodation profile found for {employee_id}")

        if checkpoint_day >= profile.evaluation_interval_days:
            profile.status = AccommodationStatus.EXPIRED_REVIEW
            self._audit_log.record(
                gate="Gate 2 - Evaluation & Exit",
                actor_role="HR Compliance Director",
                employee_id=employee_id,
                action="BLOCK_EXPIRED_INTERACTIVE_REVIEW_REQUIRED",
                details={
                    "checkpoint_day": str(checkpoint_day),
                    "guardrail": "Expiration does not trigger employment termination; interactive review initiated.",
                },
            )
        else:
            self._audit_log.record(
                gate="Gate 2 - Evaluation & Exit",
                actor_role="HR Compliance Director",
                employee_id=employee_id,
                action="CHECKPOINT_PASSED",
                details={"checkpoint_day": str(checkpoint_day), "status": profile.status.value},
            )
        return profile.status

    def get_profile(self, employee_id: str) -> Optional[AccommodationProfile]:
        return self._profiles.get(employee_id)


@dataclass
class TimekeepingEntry:
    entry_id: str
    employee_id: str
    date: str
    clock_in_utc: str

    clock_out_utc: Optional[str]
    vpn_session_id: str
    mfa_verified: bool
    classification: TimeClassificationCode
    hours_logged: float = 0.0
    flagged_for_review: bool = False
    correction_history: List[Dict[str, str]] = field(default_factory=list)


class NetworkSecurityAndTimekeepingGate:
    """
    Gate 3: Network Security (IdP/VPN/MFA) & Attendance-Integrity Tracking.
    Verifies authenticated remote presence without invasive location surveillance
    and prohibits false certification of production work.
    """

    def __init__(self, auth_gate: AccommodationAuthorizationGate, audit_log: ImmutableAuditLog):
        self._auth_gate = auth_gate
        self._active_vpn_sessions: Dict[str, str] = {}
        self._entries: Dict[str, TimekeepingEntry] = {}
        self._audit_log = audit_log

    def authenticate_vpn_session(self, employee_id: str, mfa_verified: bool) -> str:
        if not mfa_verified:
            self._audit_log.record(
                gate="Gate 3 - Network Security",
                actor_role="Network Security Admin",
                employee_id=employee_id,
                action="MFA_AUTHENTICATION_FAILED",
                details={"reason": "MFA verification required"},
            )
            raise PermissionError("Multi-Factor Authentication (MFA) is required before VPN connection.")

        session_id = f"VPN-{uuid.uuid4().hex[:12].upper()}"
        self._active_vpn_sessions[employee_id] = session_id

        self._audit_log.record(
            gate="Gate 3 - Network Security",
            actor_role="Network Security Admin",
            employee_id=employee_id,
            action="VPN_SESSION_ESTABLISHED",
            details={"vpn_session_id": session_id, "mfa_verified": "True"},
        )
        return session_id

    def clock_in(self, employee_id: str, date_str: str) -> TimekeepingEntry:
        profile = self._auth_gate.get_profile(employee_id)
        if not profile or profile.status != AccommodationStatus.AUTHORIZED:
            raise PermissionError("Employee does not have an active, authorized HBEPA profile.")

        vpn_session_id = self._active_vpn_sessions.get(employee_id)
        flagged = vpn_session_id is None

        entry = TimekeepingEntry(
            entry_id=str(uuid.uuid4()),
            employee_id=employee_id,
            date=date_str,
            clock_in_utc=datetime.now(timezone.utc).isoformat(),
            clock_out_utc=None,
            vpn_session_id=vpn_session_id or "MISSING_VPN_SESSION",
            mfa_verified=not flagged,
            classification=TimeClassificationCode.APPROVED_HBEPA_TIME,
            flagged_for_review=flagged,
        )
        self._entries[entry.entry_id] = entry

        if flagged:
            profile.status = AccommodationStatus.PAUSED_ANOMALY
            self._audit_log.record(
                gate="Gate 3 - Timekeeping Integrity",
                actor_role="Network Security Admin",
                employee_id=employee_id,
                action="ANOMALY_FLAGGED_NO_VPN",
                details={
                    "entry_id": entry.entry_id,
                    "note": "Flagged for human review; does not automatically constitute fraud.",
                },
            )
        else:
            self._audit_log.record(
                gate="Gate 3 - Timekeeping Integrity",
                actor_role="Participant",
                employee_id=employee_id,
                action="CLOCK_IN_RECORDED",
                details={
                    "entry_id": entry.entry_id,
                    "classification": entry.classification.value,
                    "vpn_session_id": vpn_session_id,
                },
            )
        return entry

    def clock_out(self, entry_id: str, calculated_hours: float) -> TimekeepingEntry:
        entry = self._entries.get(entry_id)
        if not entry:
            raise KeyError(f"Timekeeping entry {entry_id} not found.")
        if entry.clock_out_utc is not None:
            raise ValueError("Entry is already clocked out.")

        entry.clock_out_utc = datetime.now(timezone.utc).isoformat()
        entry.hours_logged = round(calculated_hours, 2)

        self._audit_log.record(
            gate="Gate 3 - Timekeeping Integrity",
            actor_role="Participant",
            employee_id=entry.employee_id,
            action="CLOCK_OUT_RECORDED",
            details={
                "entry_id": entry.entry_id,
                "hours_logged": str(entry.hours_logged),
                "classification": entry.classification.value,
            },
        )
        return entry

    def submit_time_correction(self, entry_id: str, corrected_hours: float, reason: str) -> TimekeepingEntry:
        """Logs corrections transparently without silently overwriting historical records."""
        entry = self._entries.get(entry_id)
        if not entry:
            raise KeyError(f"Timekeeping entry {entry_id} not found.")

        previous_hours = entry.hours_logged
        entry.hours_logged = round(corrected_hours, 2)
        entry.flagged_for_review = False
        correction_record = {
            "timestamp_utc": datetime.now(timezone.utc).isoformat(),
            "previous_hours": str(previous_hours),
            "corrected_hours": str(entry.hours_logged),
            "reason": reason,
        }
        entry.correction_history.append(correction_record)

        self._audit_log.record(
            gate="Gate 3 - Timekeeping Integrity",
            actor_role="HR Compliance Director",
            employee_id=entry.employee_id,
            action="TIMEKEEPING_CORRECTION_LOGGED",
            details=correction_record,
        )
        return entry

    def get_entries_for_employee(self, employee_id: str) -> List[TimekeepingEntry]:
        return [e for e in self._entries.values() if e.employee_id == employee_id]


class WageAndHourPayrollGate:
    """
    Gate 4: Wage-and-Hour Payroll Integration.
    Processes ONLY employee ID, pay period, approved hours, and accommodation code.
    Strictly blind to medical files and diagnostic reasons.
    """

    def __init__(self, timekeeping_gate: NetworkSecurityAndTimekeepingGate, audit_log: ImmutableAuditLog):
        self._timekeeping_gate = timekeeping_gate
        self._audit_log = audit_log

    def generate_payroll_packet(self, employee_id: str, pay_period: str) -> Dict[str, object]:
        entries = self._timekeeping_gate.get_entries_for_employee(employee_id)
        verified_entries = [
            e for e in entries
            if e.clock_out_utc is not None and not e.flagged_for_review
        ]

        total_approved_hours = round(sum(e.hours_logged for e in verified_entries), 2)
        overtime_flagged = total_approved_hours > 40.0

        payroll_packet = {
            "employee_id": employee_id,
            "pay_period": pay_period,
            "approved_hours": total_approved_hours,
            "accommodation_code": TimeClassificationCode.APPROVED_HBEPA_TIME.value,
            "overtime_review_flagged": overtime_flagged,
            "productive_work_certified": False,
        }

        self._audit_log.record(
            gate="Gate 4 - Wage-and-Hour Payroll",
            actor_role="Corporate Payroll Dept.",
            employee_id=employee_id,
            action="PAYROLL_PACKET_GENERATED",
            details={
                "pay_period": pay_period,
                "approved_hours": str(total_approved_hours),
                "overtime_flagged": str(overtime_flagged),
            },
        )
        return payroll_packet


class HBEPAGateOrchestrator:
    """Top-level coordinator connecting the isolated HBEPA governance gates."""

    def __init__(self):
        self.audit_log = ImmutableAuditLog()
        self.medical_gate = MedicalValidationGate(self.audit_log)
        self.authorization_gate = AccommodationAuthorizationGate(self.medical_gate, self.audit_log)
        self.security_timekeeping_gate = NetworkSecurityAndTimekeepingGate(self.authorization_gate, self.audit_log)
        self.payroll_gate = WageAndHourPayrollGate(self.security_timekeeping_gate, self.audit_log)


if __name__ == "__main__":
    orchestrator = HBEPAGateOrchestrator()
    emp_id = "EMP-2026-0042"

    # Gate 1: Medical & Driver-Education Eligibility Validation
    submission = ClinicalSubmission(
        employee_id=emp_id,
        has_qualifying_condition=True,
        functional_limitations_summary="Severe task-related barriers and systemic transportation void.",
        expected_duration_days=90,
        professional_certification_verified=True,
        driver_education_completed=False,
    )
    med_result = orchestrator.medical_gate.evaluate_submission(submission)
    print(f"[Gate 1] Binary Determination: {med_result.value}")

    # Gate 2: HR Compliance Authorization (30/60/90-day block)
    profile = orchestrator.authorization_gate.authorize_accommodation(
        employee_id=emp_id,
        approved_start_time="09:00",
        approved_end_time="17:00",
        approved_workdays=["Mon", "Tue", "Wed", "Thu", "Fri"],
        time_zone="America/Indiana/Indianapolis",
        evaluation_interval_days=90,
        effective_date="2026-12-07",
        review_date="2027-03-07",
    )
    print(f"[Gate 2] Profile Status: {profile.status.value}")

    # Gate 3: VPN + MFA Authentication & Electronic Timekeeping
    vpn_id = orchestrator.security_timekeeping_gate.authenticate_vpn_session(emp_id, mfa_verified=True)
    entry = orchestrator.security_timekeeping_gate.clock_in(emp_id, "2026-12-07")
    orchestrator.security_timekeeping_gate.clock_out(entry.entry_id, calculated_hours=8.0)
    print(f"[Gate 3] Recorded Entry {entry.entry_id} under VPN {vpn_id} ({entry.classification.value})")

    # Gate 4: Isolated Payroll Packet Generation
    payroll = orchestrator.payroll_gate.generate_payroll_packet(emp_id, pay_period="2026-12-01_to_2026-12-15")

    print(f"[Gate 4] Payroll Packet: {json.dumps(payroll, indent=2)}")

    # Verify Tamper-Evident Audit Log Integrity
    print(f"[Audit] Chain Integrity Verified: {orchestrator.audit_log.verify_integrity()} ({len(orchestrator.audit_log.events)} events)")
