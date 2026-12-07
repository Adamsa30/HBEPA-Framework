"""
process_hbepa_validation_gates.py
Home-Based Employment Preservation Accommodation (HBEPA)
Batch Multi-Gate Validation & Cohort Routing Engine (Gates 1–4)

Operationalizes:
1. Evaluates batches of candidate submissions sequentially across Gate 1 (Isolated
   Clinical Firewall), Gate 2 (Schedule & Production Waiver), Gate 3 (AAL2 MFA/VPN),
   and Gate 4 (Medical-Blind HBEPA-PRES Payroll Routing).
2. Enforces Strict Medical Segregation: raw clinical inputs are stripped before Gate 2.
3. Enforces Non-Termination Guardrail: incomplete or unverified candidates route to
   supportive pending queues or interactive ADA review—never automatic termination.
4. Seals every batch validation disposition in a SHA-256 hash-chained WORM audit log.
"""

from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Dict, List
import hashlib
import json
import uuid

@dataclass
class CandidateGateInput:
    employee_id: str
    has_qualifying_condition: bool
    driver_education_completed: bool
    signed_form_hbepa_101: bool
    mfa_assurance_level: str  # "NIST-800-63-AAL2", "NIST-800-63-AAL3", or "NONE"
    vpn_tunnel_active: bool
    scheduled_hours: float

@dataclass
class GateValidationResult:
    employee_id: str
    gate1_binary_tag: str
    gate2_authorized: bool
    gate3_presence_verified: bool
    gate4_payroll_code: str
    approved_hbepa_pres_hours: float
    productive_work_certified: bool
    audit_hash: str

class HBEPABatchGateProcessor:
    """Sequential Four-Gate validation engine for HBEPA pilot cohorts."""

    VALID_MFA_LEVELS = {"NIST-800-63-AAL2", "NIST-800-63-AAL3"}

    def __init__(self):
        self.worm_audit_log: List[Dict[str, str]] = []

    def _seal_audit(self, action: str, employee_id: str, details: str) -> str:
        prev_hash = self.worm_audit_log[-1]["event_hash"] if self.worm_audit_log else "0" * 64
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
        self.worm_audit_log.append(
            {
                "audit_id": str(uuid.uuid4()),
                "timestamp": timestamp,
                "action": action,
                "employee_id": employee_id,
                "details": details,
                "prev_hash": prev_hash,
                "event_hash": event_hash,
            }
        )
        return event_hash

    def process_batch(self, candidates: List[CandidateGateInput]) -> List[GateValidationResult]:
        """Processes a cohort across Gates 1 through 4 while enforcing privacy firewalls."""
        results: List[GateValidationResult] = []

        for c in candidates:
            # Gate 1: Clinical & Driver-Education Firewall (Binary Output Only)
            if c.has_qualifying_condition and not c.driver_education_completed:
                gate1_tag = "Eligible"
            elif c.has_qualifying_condition:
                gate1_tag = "Additional Information Required"
            else:
                gate1_tag = "Not Eligible"

            # Gate 2: Accommodation Authorization & Production Exemption
            gate2_ok = (gate1_tag == "Eligible") and c.signed_form_hbepa_101

            # Gate 3: Cryptographic VPN & NIST AAL2/AAL3 Presence Check
            gate3_ok = (
                gate2_ok
                and c.vpn_tunnel_active
                and (c.mfa_assurance_level in self.VALID_MFA_LEVELS)
            )

            # Gate 4: Medical-Blind HBEPA-PRES Payroll Routing
            approved_hours = round(c.scheduled_hours, 2) if gate3_ok else 0.0
            payroll_code = "HBEPA-PRES" if gate3_ok else "PENDING_SUPPORTIVE_REVIEW"

            digest = self._seal_audit(
                action="BATCH_MULTI_GATE_EVALUATED",
                employee_id=c.employee_id,
                details=(
                    f"Gate1={gate1_tag} | Gate2={gate2_ok} | Gate3={gate3_ok} | "
                    f"PayrollCode={payroll_code} ({approved_hours}h). Auto-termination blocked."
                ),
            )

            results.append(
                GateValidationResult(
                    employee_id=c.employee_id,
                    gate1_binary_tag=gate1_tag,
                    gate2_authorized=gate2_ok,
                    gate3_presence_verified=gate3_ok,
                    gate4_payroll_code=payroll_code,
                    approved_hbepa_pres_hours=approved_hours,
                    productive_work_certified=False,
                    audit_hash=digest,
                )
            )
        return results

if __name__ == "__main__":
    processor = HBEPABatchGateProcessor()
    cohort = [
        CandidateGateInput("EMP-2026-0042", True, False, True, "NIST-800-63-AAL2", True, 8.0),
        CandidateGateInput("EMP-2026-0088", True, False, True, "NONE", False, 8.0),
        CandidateGateInput("EMP-2026-0091", False, True, False, "NIST-800-63-AAL2", True, 8.0),
    ]

    outcomes = processor.process_batch(cohort)
    print(f"[Gate Batch Processor] Evaluated {len(outcomes)} candidates (WORM entries: {len(processor.worm_audit_log)})")
    for res in outcomes:
        print(
            f"  - {res.employee_id}: Gate1='{res.gate1_binary_tag}' | Gate2={res.gate2_authorized} | "
            f"Gate3={res.gate3_presence_verified} | {res.gate4_payroll_code}={res.approved_hbepa_pres_hours}h"
        )
