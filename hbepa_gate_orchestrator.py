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
