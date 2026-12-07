# HBEPA Enterprise Risk Register & Governance Mitigation Matrix

**Legal, Clinical Privacy, Cybersecurity, Wage-and-Hour & Human-Dignity Risk Controls**  
**Document ID:** `RISK-MTX-v1.0` | **Principal Architect:** Anna Rashae Adamina  
**Zenodo DOI Series:** `10.5281/zenodo.24776986` (`v7.0`) | `10.5281/zenodo.24218019` (`v1.0.1`) | Concept: `24218017`

> **Enterprise Risk Governance Mandate:** HBEPA is engineered to eliminate the four primary failure modes of remote disability-accommodation programs: **(1) unauthorized clinical PHI leakage**, **(2) FLSA false certification of productive work**, **(3) invasive employee surveillance**, and **(4) automated punitive termination upon technical or medical disruption**.

---

## 1. Cross-Domain Risk & Control Matrix

| Risk ID & Domain | Risk Scenario & Potential Impact | Residual Level | Preventive & Detective Controls | Verification Artifact |
| :--- | :--- | :---: | :--- | :--- |
| **`RSK-01` Clinical Privacy (`VLAN-40`)** | Unauthorized exposure of medical diagnoses, medications, or secondary-school driver-education transcripts to HR managers, supervisors, or Corporate Payroll (`HIPAA` / `GDPR` violation). | **Low** | Air-gapped `VLAN-40` Clinical Vault (`AES-256` + HSM keys); outbound traffic restricted to a schema-enforced `DPI` Binary String Broker (`{"op_verified": 1}` or `{0}`). | `mock_clinical_callback_server.py` & `ohl_operations_manual.md` |
| **`RSK-02` Wage & Hour (`FLSA`)** | Misrepresenting non-productive stabilization presence as completed task output, or omitting overtime tracking (`29 U.S.C. §§ 206–207`, `29 C.F.R. Part 516`). | **Low** | Transparent payroll coding under **`HBEPA-PRES`** with `productive_work_certified = FALSE`, written rates (`Form HBEPA-101` / `505`), and automated `> 40.0 hr/week` audit flags. | `weekly_reconciliation.py` & `legislative_brief_flsa.md` |
| **`RSK-03` Punitive Auto-Termination** | Block expiration (`30/60/90` days) or clinical telehealth scheduling delays causing automatic job separation or loss of healthcare coverage. | **Low** | `T-14 Days` automated recertification daemon (`TOM-2026-v1.5`), mandatory **14-day administrative grace window**, and human-led **Non-Termination Guardrail** (`Form HBEPA-202`). | `database_cleanup_cron.py` & `gate4_recertification_daemon.md` |
| **`RSK-04` Technical Outages & Disconnections** | Residential ISP/power failure, VPN concentrator failover, or broken `FIDO2` key misclassified as attendance fraud or wage forfeiture. | **Low** | Out-of-band attendance check-in, **Administrative Hold (`HBEPA-PRES` Preserved)**, non-punitive disconnect triage, and zero-travel doorstep hardware replacement (`Form HBEPA-EQP-01`). | `process_hbepa_disconnect_events.py` & `EMERGENCY_RECOVERY.md` |
| **`RSK-05` Invasive Employee Surveillance** | Creep toward continuous webcam monitoring, keystroke-quota logging, or GPS tracking eroding employee dignity and statutory privacy. | **Low** | Hard MDM endpoint lockout of camera/mic/GPS APIs, RBAC UI exclusion (`management_dashboard_spec.md`), and `NIST SP 800-63 AAL2` server-level session verification only. | `SECURITY_HARDENING.md` & `it_security_faq.md` |
| **`RSK-06` Audit Log Tampering** | Internal administrator or database mutation altering historical attendance timestamps or gate transitions. | **Low** | Append-only `SHA-256` cryptographic hash chaining (`hbepa_gate_orchestrator.py`), Write-Once-Read-Many (`WORM`) SIEM storage, and SQL `BEFORE UPDATE OR DELETE` triggers. | `database_schema.sql` & `database_rollback.sql` |

---

## 2. Continuous Assurance & Due-Process Escalation

1. **Automated CI Verification (`.github/workflows/audit.yml`):** Every repository update executes all Python reference prototypes and scans for accidental PII exposure.
2. **15-Business-Day Internal Appeal (`Form HBEPA-606`):** Any participant contesting a Gate 1 clinical determination, Gate 2 non-renewal, or Gate 3 session audit flag receives independent, non-retaliatory due-process review.
