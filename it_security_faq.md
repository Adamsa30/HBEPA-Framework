# HBEPA Enterprise IT Security, Identity & Privacy FAQ

**Technical Q&A for CISOs, IAM Engineers, External IT Vendors & Pilot Participants**  
**Document ID:** `TOM-SEC-FAQ-v1.0` | **Principal Architect:** Anna Rashae Adamina  
**Zenodo DOI Series:** `10.5281/zenodo.24776986` (`v7.0`) | `10.5281/zenodo.24218019` (`v1.0.1`) | Concept: `24218017`

---

## 1. Identity Assurance & Zero-Surveillance Verification

**Q1: How does HBEPA verify remote attendance without using webcams, keystroke loggers, or GPS tracking?**  
**A:** HBEPA verifies session presence exclusively at the network and identity gateway layers (`Gate 2` / `Gate 3`). Participants authenticate into an **AES-256-GCM / mTLS 1.3** enterprise VPN tunnel using **NIST SP 800-63 AAL2/AAL3** hardware-backed `FIDO2 / WebAuthn` security keys (`flags.UP = 1`, `flags.UV = 1`) or FIPS 140-3 OATH TOTP tokens (`enterprise_technical_reference_suite.md`). Background webcam frames, microphone audio, mouse/keystroke-quota telemetry, and GPS/Wi-Fi geolocation APIs are disabled by MDM policy (`SECURITY_HARDENING.md`).

**Q2: Why are SMS or voice-call one-time passcodes prohibited?**  
**A:** SMS and PSTN voice channels are vulnerable to SIM-swapping and SS7 interception and fail to prove physical presence at the managed workstation. HBEPA requires phishing-resistant `FIDO2 / WebAuthn` hardware keys or `BLE / UWB` `< 3m` proximity assertions (`SECURITY_HARDENING.md`).

---

## 2. Operational Data Firewall & Clinical Isolation (`VLAN-40`)

**Q3: Can IT administrators, external MSPs, or HR managers ever query the Occupational Health database?**  
**A:** **No.** Clinical submissions (`Form HBEPA-404`) and secondary-school driver-education transcripts reside in an air-gapped clinical datastore (`VLAN-40` / `hbepa_clinical_vault`) encrypted at rest with **AES-256** and HSM keys held solely by Occupational Health Liaisons (`data_flow_topology.md`). Downstream HRIS and Timekeeping systems communicate exclusively through a Deep Packet Inspection (`DPI`) **Secure Messaging Broker** that drops all clinical keys and emits strictly `{"op_verified": 1}` (`Eligible`) or `{"op_verified": 0}` (`api_specification.md`).

**Q4: What access do external IT managed service providers (e.g., Net Help 24/7 or Preeminent Technologies) hold?**  
**A:** Per `regional_operational_integration_addendum.md`, external MSPs hold scoped endpoint-maintenance permissions strictly for hardware health, OS security patches, EDR integrity, and enterprise VPN tunnel persistence audits. They possess zero access to IdP identity secrets, payroll records, or `VLAN-40` clinical vaults.

---

## 3. Non-Punitive Anomaly Handling & Incident Recovery

**Q5: What happens if a participant's residential ISP drops, a VPN session disconnects, or a `FIDO2` key fails?**  
**A:** Technical anomalies **never trigger automated fraud flags or employment termination**. Unclosed or mismatched sessions set `flagged_for_review = TRUE` (`database_schema.sql`), route the event to a supportive human-led review (`Form HBEPA-SEC-01` & `Form HBEPA-303`), and place the shift in **Administrative Hold (`HBEPA-PRES` Preserved)** while IT Asset Management ships a pre-configured replacement token or laptop with prepaid doorstep pickup (`EMERGENCY_RECOVERY.md` & `Form HBEPA-EQP-01`).

**Q6: How are audit logs protected against tampering by internal administrators?**  
**A:** Every authentication handshake, `DPI` broker transaction, timekeeping event, and administrative adjustment is appended to `immutable_audit_log` on Write-Once-Read-Many (`WORM`) storage, cryptographically sealed with `SHA-256` hash chaining (`hbepa_gate_orchestrator.py`) and protected by database triggers blocking `UPDATE` or `DELETE` operations (`database_schema.sql`).
