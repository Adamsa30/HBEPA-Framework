# HBEPA Enterprise Onboarding & Participant Launch Checklist

**End-to-End Multi-Gate Readiness Checklist for HR Compliance, Occupational Health, IT Security, Payroll & Participants**  
**Principal Architect:** Anna Rashae Adamina  
**Zenodo DOI Series:** `10.5281/zenodo.24776986` (`v7.0`) | `10.5281/zenodo.24218019` (`v1.0.1`) | Concept: `24218017`

> **Onboarding Privacy & Dignity Mandate:** A participant's accommodation block cannot go live until all four cross-departmental gates confirm **Strict Medical Segregation**, **Zero Out-of-Pocket Equipment Provisioning**, **Anti-Surveillance Endpoint Lockout**, and **Transparent `HBEPA-PRES` Payroll Coding**.

---

## Stage 1: Gate 1 Clinical Vault & Privacy Boundary (Occupational Health Only)

- [ ] **Limited HIPAA / Privacy Release Executed (`hipaa_data_isolation_authorization.md`):** Participant signs limited disclosure authorizing treating clinician(s) to send minimum-necessary records strictly to the isolated Occupational Health Liaison (`VLAN-40`).
- [ ] **Clinician Functional Certification Logged (`Form HBEPA-404`):** Licensed clinician confirms qualifying functional or commuting barrier and recommends a **30-, 60-, or 90-day** stabilization block.
- [ ] **Secondary-School Driver-Education Check (If Applicable):** Transcript confirming absence of historical driver education is stored exclusively in the HSM-encrypted clinical vault (`hbepa_clinical_vault.clinical_submissions`).
- [ ] **Binary Status Routed via DPI Broker:** Occupational Health transmits strictly `"Eligible"` (`{"op_verified": 1}`) to HR Compliance with zero diagnostic attachments.

---

## Stage 2: Gate 2 Accommodation Agreement & Legal Rider (HR Compliance)

- [ ] **Master Accommodation Agreement Signed (`Form HBEPA-101`):** Written agreement specifies daily shift window, IANA time zone, fixed evaluation interval (`30`, `60`, or `90` days), benefit continuity, and explicit **Production Duty Exemption**.
- [ ] **Jurisdiction Compliance Rider Attached (`Form HBEPA-505`):** **Track A (State of Indiana)** or **Track B (Custom State Jurisdiction)** executed for wage payment schedules, overtime rules, and remote worksite tax withholding.
- [ ] **30 / 60 / 90-Day Checkpoint Calendar Scheduled (`Form HBEPA-202`):** Automated `T-14 Days` recertification cron (`TOM-2026-v1.5`) and human-led **Non-Termination Guardrail** enabled in HRIS (`hbepa_enterprise_core.accommodation_profiles`).
- [ ] **Due-Process & Grievance Rights Provided (`Form HBEPA-606`):** Participant receives written notice of the 15-business-day internal appeal process and anti-retaliation protections.

---

## Stage 3: Gate 3 Zero-Trust Endpoint & Network Provisioning (IT Security)

- [ ] **Zero Out-of-Pocket Hardware Shipped (`Form HBEPA-EQP-01`):** Managed laptop/workstation, hardware `FIDO2 / WebAuthn` security key, and monthly connectivity stipend provisioned with a **prepaid doorstep return kit** (zero travel required).
- [ ] **Anti-Surveillance Endpoint Hardening Verified (`SECURITY_HARDENING.md`):** MDM policy confirms full-disk encryption, EDR protection, and **hard lockout of background webcam, microphone, keystroke logging, and GPS geolocation APIs**.
- [ ] **Identity & VPN Tunnel Tested (`NIST SP 800-63 AAL2/AAL3`):** Participant completes `mTLS 1.3` / `AES-256-GCM` VPN login and `FIDO2` hardware token handshake without errors.

---

## Stage 4: Gate 4 Payroll Isolation & Stakeholder Training (Payroll & Operations)

- [ ] **`HBEPA-PRES` Payroll Code Mapped (`weekly_reconciliation.py`):** Corporate Payroll configures pay code **`HBEPA-PRES`** (*Approved Employment Preservation Accommodation Time*) with `productive_work_certified = FALSE` and FLSA `> 40.0 hr/week` review flags.
- [ ] **Participant & Supervisor Training Completed (`Form HBEPA-TRN-01 v2`):** Participant completes the 5-step daily clock-in/clock-out walkthrough; line managers sign off on **Prohibited Supervisory Actions** (no production quota demands or ad-hoc check-in surveillance).
- [ ] **Immutable WORM Audit Genesis Event Verified (`database_schema.sql`):** Initial onboarding event is sealed in `hbepa_enterprise_core.immutable_audit_log` with a verified `SHA-256` hash chain.
