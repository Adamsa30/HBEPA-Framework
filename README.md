# Home-Based Employment Preservation Accommodation (HBEPA) Framework

| File | Description |
| :--- | :--- |
[![HBEPA Integrity Audit](https://github.com)](https://github.com)
[![Zenodo Record](https://shields.io)](https://zenodo.org)
[![License: CC BY 4.0](https://shields.io)](https://creativecommons.org)
[![Bilingual Edition: Français](https://shields.io)](https://github.com)

**An open-source public policy framework, model statutory draft (*HBEPA Act*), and Zero-Trust technical reference architecture engineered to preserve active employment and employer-sponsored health coverage during 30-, 60-, or 90-day stabilization blocks without invasive employee surveillance.**

**Principal Architect:** Anna Rashae Adamina (Avon, Indiana, USA)  
* **HBEPA Policy Framework Hub:** [https://sites.google.com/view/hbepapolicyframework/home](https://sites.google.com/view/hbepapolicyframework/home)
* **Published Working Paper (Zenodo DOI):** [zenodo.org/records/24278485](https://zenodo.org/records/24776986) (`v7.0` DOI: `10.5281/zenodo.24776986`)
* **Technical Reference Repository (GitHub):** [https://github.com/Adamsa30/HBEPA-Framework](https://github.com/Adamsa30/HBEPA-Framework)
* **French Edition (GitHub):** [https://github.com/Adamsa30/HBEPA-Cadre-Francais](https://github.com/Adamsa30/HBEPA-Cadre-Francais)
* **Public Congressional Study Petition (Change.org):** [c.org/pMJW5t9xQ4](https://c.org/pMJW5t9xQ4)

---

## Core Architectural Pillars


| File | Description |
| :--- | :--- |
1. **Gate 1 — Operational Data Firewall & Clinical Validation (`VLAN-40`):** Clinical certifications (`Form HBEPA-404`) and secondary-school driver-education transcripts are isolated in an HSM-encrypted Occupational Health vault, transmitting strictly flat binary tags (`"Eligible"`, `"Additional Information Required"`, or `"Not Eligible"`) to HR via Deep Packet Inspection (`DPI`).
2. **Gate 2 — Accommodation Authorization & Quota Waiver (`VLAN-20`):** Written agreements (`Form HBEPA-101`) establish fixed **30-, 60-, or 90-day** evaluation blocks, preserve health/retirement benefits, waive baseline production quotas, and enforce a human-led **Non-Termination Guardrail**.
3. **Gate 3 & Gate 4 — Cryptographic Attendance & FLSA Payroll (`HBEPA-PRES`):** Verifies shift boundaries via `AES-256-GCM` VPN + `NIST SP 800-63 AAL2/AAL3` hardware MFA—prohibiting continuous webcam, keystroke, or GPS surveillance—while logging hours transparently under **`HBEPA-PRES`** (`productive_work_certified = FALSE`).

---

## Complete Repository Index (75 Sub-Files)

### 1. Executable Python Prototypes, Test Suites & Telemetry (13 Files)

| File | Description |
| :--- | :--- |
| [`hbepa_gate_orchestrator.py`](hbepa_gate_orchestrator.py) | Core Four-Gate state machine, `DPI` binary router, and `SHA-256` hash-chained WORM audit log |
| [`hbepa_validation_gate.py`](hbepa_validation_gate.py) | Standalone Gate 2 / Gate 3 accommodation & cryptographic presence validator |
| [`process_hbepa_validation_gates.py`](process_hbepa_validation_gates.py) | Batch multi-gate cohort validation and `HBEPA-PRES` routing engine |
| [`process_hbepa_disconnect_events.py`](process_hbepa_disconnect_events.py) | Non-punitive VPN/ISP disconnect processor enforcing Administrative Hold (`Form HBEPA-SEC-01`) |
| [`database_cleanup_cron.py`](database_cleanup_cron.py) | Gate 4 `T-14 Days` recertification daemon, 14-day grace window guard, and HSM cryptographic erasure |
| [`database_retry_handler.py`](database_retry_handler.py) | Bounded exponential backoff retry handler with non-punitive fallback on database outages |
| [`weekly_reconciliation.py`](weekly_reconciliation.py) | Weekly FLSA `HBEPA-PRES` payroll batch reconciler with `> 40.0 hr/week` overtime audit flags |
| [`mock_clinical_callback_server.py`](mock_clinical_callback_server.py) | Standard-library HTTP server simulating `VLAN-40` clinical vault and `DPI` binary stripping |
| [`simulate_end_to_end_session.py`](simulate_end_to_end_session.py) | End-to-end integration simulator verifying Gates 1–4 and `SHA-256` WORM chain integrity |
| [`performance_benchmark.py`](performance_benchmark.py) | Throughput and microsecond latency benchmark for `DPI` filtering and `SHA-256` audit sealing |
| [`test_database_constraints.py`](test_database_constraints.py) | Automated SQLite-in-memory `unittest` suite verifying binary checks and WORM triggers |
| [`test_integration_pipeline.py`](test_integration_pipeline.py) | Cross-module end-to-end `unittest` suite validating clinical firewall, disconnect triage, and payroll |
| [`runtime_telemetry.log`](runtime_telemetry.log) | Reference `JSONL` WORM audit log demonstrating tamper-evident hash chaining across Gates 1–4 |

### 2. SQL Schemas, API Contracts & Security Architecture (13 Files)

| File | Description |
| :--- | :--- |
| [`database_schema.sql`](database_schema.sql) | PostgreSQL / ANSI SQL DDL with `VLAN-40` vs. `VLAN-20` schema isolation and WORM triggers |
| [`database_rollback.sql`](database_rollback.sql) | Safe transaction rollback script protecting `immutable_audit_log` and active accommodations |
| [`database_data_dictionary.md`](database_data_dictionary.md) | Normalized relational table and column reference across all security zones |
| [`api_specification.md`](api_specification.md) | `mTLS 1.3` + OIDC REST & `DPI` Binary Broker JSON interface specification |
| [`SECURITY_HARDENING.md`](SECURITY_HARDENING.md) | Cryptographic transport, `NIST SP 800-63 AAL2/AAL3` identity, and anti-surveillance endpoint baseline |
| [`network_security_architecture.md`](network_security_architecture.md) | Defense-in-depth Zero-Trust zone architecture and Layer-7 `DPI` clinical firewall rules |
| [`network_topology.md`](network_topology.md) | High-availability VPN concentrator, subnet (`VLAN-10/20/40`), and failover topology |
| [`data_flow_topology.md`](data_flow_topology.md) | End-to-end segmented data flow diagram, firewall ACL port matrix, and retention lifecycle |
| [`architecture_data_flows.md`](architecture_data_flows.md) | Visual Mermaid & ASCII architectural schematics for policy, clinical, and enterprise pipelines |
| [`enterprise_technical_reference_suite.md`](enterprise_technical_reference_suite.md) | Six-module technical reference covering Zero-Trust VPN, `DPI` broker, `FLSA`, and `SIEM` |
| [`technical_operations_specifications.md`](technical_operations_specifications.md) | Core technical operations specifications (`TOM-2026`) and runtime SLA guarantees |
| [`technical_sow_blueprints.md`](technical_sow_blueprints.md) | Enterprise Statement of Work (SOW) blueprints for IAM, HRIS, and Payroll engineering teams |
| [`.github/workflows/audit.yml`](.github/workflows/audit.yml) | Automated GitHub Actions CI/CD workflow executing Python prototypes and zero-PII scans |

### 3. Operational Manuals, Governance & Forms Suite (16 Files)

| File | Description |
| :--- | :--- |
| [`operational_forms_suite.md`](operational_forms_suite.md) | Master operational forms (`Form HBEPA-101` through `606`, `EQP-01`, `TRN-01`, `SEC-01`, `GOV-01`) |
| [`ohl_operations_manual.md`](ohl_operations_manual.md) | Gate 1 Occupational Health Liaison (`OHL`) SOP for segregated clinical intake (`SOP-OHL-G1-v1.0`) |
| [`gate1_medical_request_template.md`](gate1_medical_request_template.md) | Minimum-information functional clinician request template (`Form HBEPA-404`) |
| [`hipaa_data_isolation_authorization.md`](hipaa_data_isolation_authorization.md) | Limited HIPAA / privacy release confining records strictly to the isolated OHL vault |
| [`medical_eligibility_validation.md`](medical_eligibility_validation.md) | Clinical eligibility criteria, secondary-school driver-education check, and binary routing rules |
| [`privacy_records_management.md`](privacy_records_management.md) | Clinical vault custody, HSM key management, and statutory retention/destruction controls |
| [`gate2_technical_manual_purpose.md`](gate2_technical_manual_purpose.md) | Gate 2 architectural scope, quota waiver mandate, and responsibility boundary matrix |
| [`gate4_lifecycle_manual.md`](gate4_lifecycle_manual.md) | Gate 4 lifecycle governance manual (`30/60/90`-day checkpoints and human transition pathways) |
| [`gate4_recertification_protocol.md`](gate4_recertification_protocol.md) | Automated `T-14 Days` recertification and 14-day grace-window protocol (`TOM-2026-v1.5`) |
| [`gate4_recertification_daemon.md`](gate4_recertification_daemon.md) | Technical state-machine specification for the Gate 4 `Status Sync Daemon` |
| [`lifecycle_relapse_exit_guidelines.md`](lifecycle_relapse_exit_guidelines.md) | Non-punitive relapse re-entry, voluntary transition, and exit dignity guidelines |
| [`program_governance_raci.md`](program_governance_raci.md) | Cross-departmental RACI governance matrix (`Form HBEPA-GOV-01`) |
| [`enterprise_onboarding_checklist.md`](enterprise_onboarding_checklist.md) | Four-stage enterprise and participant readiness checklist |
| [`enterprise_training_handout.md`](enterprise_training_handout.md) | Participant 5-step attendance guide and prohibited supervisory actions charter (`Form HBEPA-TRN-01`) |
| [`DEPLOYMENT.md`](DEPLOYMENT.md) | Production deployment guide for HRIS, IdP, VPN, and clinical vault environments |
| [`EMERGENCY_RECOVERY.md`](EMERGENCY_RECOVERY.md) | Business continuity, `< 2h` VPN failover, out-of-band attendance, and disaster recovery runbook |

### 4. UI/UX Specifications, Notifications & Pilot Operations (8 Files)

| File | Description |
| :--- | :--- |
| [`user_portal_spec.md`](user_portal_spec.md) | `WCAG 2.2 AA` Participant Portal UI/UX specification and direct `VLAN-40` upload bridge |
| [`management_dashboard_spec.md`](management_dashboard_spec.md) | Privacy-first HR & Supervisory Dashboard UI specification (`UI-SPEC-MGMT-v1.0`) |
