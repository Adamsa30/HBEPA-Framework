# Occupational Health Liaison (OHL) Gate 1 Operations Manual

**Standard Operating Procedures for Segregated Clinical Intake, Minimum-Information Review, Transcript Verification & Binary Broker Routing**  
**Document ID:** `SOP-OHL-G1-v1.0` | **Principal Architect:** Anna Rashae Adamina  
**Zenodo DOI Series:** `10.5281/zenodo.24776986` (`v7.0`) | `10.5281/zenodo.24218019` (`v1.0.1`) | Concept: `24218017`

> **Clinical Segregation & Privacy Mandate:** The Occupational Health Liaison (`OHL`) operates as an independent clinical firewall inside **`VLAN-40` (`hbepa_clinical_vault`)**. Under `HIPAA 45 C.F.R. Parts 160 & 164` and `GDPR Art. 5(1)(c)`, OHL personnel **shall never transmit raw medical charts, specific diagnostic labels, medication lists, or educational transcripts to HR Compliance, line supervisors, or Corporate Payroll**. Outbound communication is restricted strictly to flat binary determinations via the `DPI` Secure Messaging Broker (`api_specification.md`).

---

## 1. Gate 1 Clinical Intake & Review Workflow

1. **Verify Limited Authorization (`hipaa_data_isolation_authorization.md`):** Confirm that the applicant has executed a valid, non-revoked limited release authorizing the treating health network (e.g., IU Health or designated provider) to transmit minimum-necessary documentation strictly to the OHL vault.
2. **Apply Minimum-Information Filtering (`Form HBEPA-404`):** Extract only functional work/commuting restriction indicators across the three HBEPA domains:
   * *Conventional Task Execution:* Inability to sustain standard metric-driven output quotas.
   * *Transportation / Commuting Barrier:* Inability to safely operate a motor vehicle or access conventional transit.
   * *Remote Presence Capacity:* Clinical capacity to maintain scheduled home-based electronic login/logout timestamps.
   *(If a treating clinic mistakenly sends complete medical charts, redact or quarantine extraneous records immediately.)*
3. **Verify Secondary-School Driver-Education Transcript (Supplementary Criterion):** When evaluating lifelong transportation exclusion, inspect the sealed secondary-school transcript confirming zero formal driver-education completion, store its encrypted hash in `hbepa_clinical_vault.clinical_submissions`, and never forward the transcript to HR.
4. **Select Stabilization Block Duration:** Document the clinically recommended evaluation interval (**30**, **60**, or **90 days**) based on anticipated functional stabilization timelines.

---

## 2. Binary Outbound Routing Matrix (`DPI` Broker)

| Clinical Review Outcome | Outbound Binary String (`To Gate 2 HRIS`) | `op_verified` Tag | Operational Effect |
| :--- | :--- | :---: | :--- |
| **Complete Qualifying Verification** | `"Eligible"` | `1` | Authorizes HR Compliance (`Gate 2`) to execute `Form HBEPA-101` and provision `Gate 3` VPN/MFA access. |
| **Incomplete Clinician Form / Unsigned Release** | `"Additional Information Required"` | `0` | Places intake in supportive pending queue; triggers confidential portal prompt to participant (zero adverse HR action). |
| **Does Not Meet Functional / Presence Criteria** | `"Not Eligible"` | `0` | Routes applicant to standard interactive ADA accommodation dialogue (`Form HBEPA-202` / `Form HBEPA-606` appeal rights). |

---

## 3. `T-14 Days` Automated Recertification & Cryptographic Retention (`TOM-2026-v1.5`)

* **Zero-Touch Recertification Loop:** When the Gate 4 **Status Sync Daemon** (`gate4_recertification_daemon.md`) dispatches an anonymized `mTLS 1.3` token at `T-14 Days`, the OHL reviews updated telehealth or clinician recertification forms (`Form HBEPA-404`) inside `VLAN-40` and updates the binary status before block expiration.
* **Revocation & Hospitalization Handling:** If a participant revokes HIPAA authorization or experiences an acute hospitalization (`EMERGENCY_RECOVERY.md`), the OHL pauses clinical processing and notifies HR Compliance via non-diagnostic status flag so the **Non-Termination Guardrail** remains active.
* **HSM Cryptographic Erasure (`database_cleanup_cron.py`):** Upon expiration of statutory medical-record retention limits (`retention_expires_utc`), vault entries are permanently purged via HSM key destruction (`CRYPTO_ERASED_HSM_KEY_DESTROYED`).
