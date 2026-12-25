# Home-Based Employment Preservation Accommodation (HBEPA) Framework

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
| [`portal_notifications.md`](portal_notifications.md) | Non-coercive participant portal and out-of-band notification templates (`NOTIF-PORTAL-v1.0`) |
| [`pilot_implementation_tracker.md`](pilot_implementation_tracker.md) | Five-phase 12-month voluntary corporate pilot roadmap and empirical KPIs (`PILOT-TRK-12M-v1.0`) |
| [`pilot_program_proposal.md`](pilot_program_proposal.md) | Institutional corporate and academic pilot program charter |
| [`risk_mitigation_matrix.md`](risk_mitigation_matrix.md) | Cross-domain enterprise risk register and preventive/detective control matrix (`RISK-MTX-v1.0`) |
| [`regional_operational_integration_addendum.md`](regional_operational_integration_addendum.md) | Indiana & U.S. operational integration addendum (IU Health, external MSPs, payroll partners) |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) | Open-source contributor standards, zero-PII rules, and peer-review guidelines |

### 5. Statutory Drafts, Wage-and-Hour & Comparative Law (9 Files)

| File | Description |
| :--- | :--- |
| [`congressional_law_creation_form.md`](congressional_law_creation_form.md) | Model federal statutory bill text (*Home-Based Employment Preservation Accommodation Act*) |
| [`legislative_concept_paper.md`](legislative_concept_paper.md) | Legislative policy rationale, statutory definitions, and tax-credit offset options |
| [`legislative_brief_flsa.md`](legislative_brief_flsa.md) | Statutory policy brief aligning `HBEPA-PRES` presence tracking with the federal `FLSA` |
| [`wage_and_hour_compliance.md`](wage_and_hour_compliance.md) | Detailed `FLSA` (`29 U.S.C. § 201`) and state wage-payment recordkeeping compliance analysis |
| [`supplemental_payroll_tax_faq.md`](supplemental_payroll_tax_faq.md) | Supplemental Q&A on `HBEPA-PRES` payroll coding, wage auditing, and corporate tax integration |
| [`technical_compliance_brief.md`](technical_compliance_brief.md) | Regulatory compliance synthesis across `ADA`, `HIPAA`, `FLSA`, `NIST SP 800-63`, and `GDPR` |
| [`transatlantic_jurisprudence_memo.md`](transatlantic_jurisprudence_memo.md) | Comparative legal memorandum contrasting U.S. (`ADA`/`HIPAA`) and EU/UK (`GDPR`/`Equality Act`) law |
| [`legal_research_agenda.md`](legal_research_agenda.md) | Open legal scholarship questions for labor-law clinics and comparative disability researchers |
| [`release_announcement.md`](release_announcement.md) | Official Zenodo v7.0 (`10.5281/zenodo.24776986`) and bilingual repository release announcement |

### 6. Academic Papers, FAQs, Symposia & Institutional Outreach (16 Files)

| File | Description |
| :--- | :--- |
| [`working_paper_v1_0_1.md`](working_paper_v1_0_1.md) | Full scholarly working paper (`v1.0.1`, Zenodo record `24278485`) |
| [`academic_abstract.md`](academic_abstract.md) | Standardized academic abstract, keywords, and APA / Bluebook / BibTeX citations |
| [`academic_research_questions.md`](academic_research_questions.md) | Empirical and interdisciplinary research questions for university faculty and fellows |
| [`research_agenda_blueprint.md`](research_agenda_blueprint.md) | Multi-year empirical evaluation blueprint across health, labor economics, and HCI |
| [`researcher_policymaker_framework.md`](researcher_policymaker_framework.md) | Dual-track evaluation guide for academic researchers and legislative policy analysts |
| [`policy_foundation_faq.md`](policy_foundation_faq.md) | Core policy Q&A addressing workforce retention, non-driver inclusion, and employer safeguards |
| [`one_page_architecture_faq.md`](one_page_architecture_faq.md) | Executive one-page architectural overview and rapid-reference FAQ |
| [`technical_faq.md`](technical_faq.md) | Engineering Q&A covering HRIS integration, `DPI` filtering, and `HBEPA-PRES` payroll sync |
| [`it_security_faq.md`](it_security_faq.md) | CISO & IAM Q&A on `FIDO2` hardware keys, `VLAN-40` isolation, and anti-surveillance controls |
| [`symposium_presentation_outline.md`](symposium_presentation_outline.md) | 10-slide academic symposium and policy briefing outline with panelist Q&A prompts |
| [`presentation_pitch.md`](presentation_pitch.md) | Executive briefing script and stakeholder pitch narrative |
| [`reference_document_outline.md`](reference_document_outline.md) | Master architectural table of contents and cross-document taxonomy |
| [`portfolio_expansion.md`](portfolio_expansion.md) | Roadmap of archival Zenodo artifacts, bilingual editions, and open-source modules |
| [`master_campaign_registry.md`](master_campaign_registry.md) | Institutional outreach tracker for disability-rights organizations, law clinics, and legislators |
| [`patroncity_campaign_record.md`](patroncity_campaign_record.md) | Civic crowdfunding and public-policy advocacy campaign record |
| [`mailroom_status_ledger.md`](mailroom_status_ledger.md) | Institutional correspondence and legislative submission tracking ledger |

### Statutory Legalization, Congressional Bill Draft & Safe-Harbor Blueprints (`December 22, 2026`)

| Document Title | Reference ID | Zenodo DOI | Summary |
| :--- | :---: | :---: | :--- |
| **HBEPA Legalization Act — Model Legislative Blueprint** | `HBEPA-STAT-2026-V1` | [`10.5281/zenodo.25528267`](https://zenodo.org/records/25528267) | Codifies `HBEPA-PRES`, `FLSA`/`ADA` statutory alignment, refundable employer tax credits (`25%–50%`), and mandatory non-termination guardrails (`Concept DOI: 10.5281/zenodo.25528266`). |
| **Time-Theft & Payroll-Fraud Safe Harbor FAQ** | `HBEPA-SAFEHARBOR-FAQ-V1` | [`10.5281/zenodo.25529079`](https://zenodo.org/records/25529079) | Compliance defense guide distinguishing unauthorized time falsification from bilateral `Form HBEPA-101` / `HBEPA-PRES` presence under `29 C.F.R. § 785.15` (*"engaged to wait"*) and `Ind. Code § 22-2-5`. |
| **HBEPA and Workforce Retention Act of 2026 — Model Congressional Bill Draft** | `119th Cong., 2d Sess.` | [`10.5281/zenodo.25536555`](https://zenodo.org/records/25536555) | Formal `H.R.` bill text amending `ADA Title I` (adding `Sec. 102A`) and `FLSA Sec. 3(o)`, authorizing a 12-month DOL pilot and a 35% employer tax credit (up to `$15,000`/yr). |
| **Implementation Roadmap & Operational Action Brief** | `HBEPA-ROADMAP-V1` | [`10.5281/zenodo.25537076`](https://zenodo.org/records/25537076) | Dual-pathway guide covering legislative sponsorship (`Pathway A`), voluntary private-sector adoption via `Forms 101/303/505` (`Pathway B`), and existing `FLSA`/HCBS mechanisms. |
* **System Architecture & Data Flows:** [`ARCHITECTURE.md`](ARCHITECTURE.md) — End-to-end mTLS 1.3 ingress, SIEM/WORM audit logging, segregated HRIS/Payroll transmission, and Zero-PHI Clinical Boundary specification.

### Municipal & Local Government Outreach (December 25, 2026)

| Date | Recipient / Office | Contact / Channel | Submission Scope | Status |
| :--- | :--- | :--- | :--- | :--- |
| 2026-12-25 | **Avon Town Council** (D. Lowden, J. Puckett, S. Eisenbarth, R. Pope, G. Zusan) | Electronic Mail (`avonindiana.gov`) | HBEPA Policy Framework Hub, Zenodo DOI (`24278485`), GitHub Repository, Change.org Petition | Sent (04:20 AM EST) |
| 2026-12-25 | **Danville Town Council** (D. Potter, B. Doub, G. Irby, M. Chatham, C. Gearld) | Electronic Mail (`danvillein.gov`) | HBEPA Policy Framework Hub, Zenodo DOI (`24278485`), GitHub Repository, Change.org Petition | Sent (04:27 AM EST) |
| 2026-12-25 | **Indianapolis City-County Council** (M. Lewis, J. Barth, J. Evans, R. Allen, D. Boots, A. Nielsen, J. Brown, K. Graves, L. Robinson, R. Gibson, C. Perkins) | Electronic Mail (`indy.gov` + `City-County.Council@indy.gov`) | HBEPA Policy Framework Hub, Zenodo DOI (`24278485`), GitHub Repository, Change.org Petition | Sent (04:32 AM EST); Auto-replies logged for Dist. 8 & Dist. 13 |
| 2026-12-25 | **Office of Indianapolis Mayor Joe Hogsett** | Electronic Mail (`info@joehogsett.com`) | HBEPA Policy Framework Hub, Zenodo DOI (`24278485`), GitHub Repository, Change.org Petition | Sent (04:34 AM EST) |
| 2026-12-25 | **Indianapolis City-County Council — Direct Follow-Up** (Councilor J. Brown, Dist. 13; Councilman R. Gibson, Dist. 8) | Electronic Mail (`jesse@jesseforindy.com`, `rongibson.indy@gmail.com`) | Direct follow-up with HBEPA Policy Framework Hub, Zenodo DOI (`24278485`), GitHub Repository, Change.org Petition | Sent (04:41 AM EST) |
| 2026-12-25 | **The Association of Former Members of Congress (FMC)** (P. Weichlein, S. Schleidt, L. Harbison, P. Egenhofer, T. Baker, N. Kondo, E. Ardagna) | Electronic Mail (`usafmc.org`) | HBEPA Policy Framework Hub, Zenodo DOI (`24278485`), GitHub Repository, Change.org Petition | Sent (05:00 AM EST) |
| 2026-12-25 | **The National Judicial College (NJC)** (J. Lyngar, E. O'Brien, M. Burdick, E. Morgan-Beesley, A. Brandt, Info/Registrar/Dev/AR) | Electronic Mail (`judges.org` + `sesnyder@q.com`) | HBEPA Policy Framework Hub, Zenodo DOI (`24278485`), GitHub Repository, Change.org Petition | Sent (05:20 AM EST); Winter Break auto-replies logged (return Dec 28 / Jan 4) |
| 2026-12-25 | **Indiana Judicial College / Indiana Office of Court Services (IOCS)** (V. Davis, A. Moise, C. Pully, J. Wiese, J. Bauer, K. Elliott, Helpdesk + Legal Support & Education Divisions) | Electronic Mail (`courts.in.gov`) | HBEPA Policy Framework Hub, Zenodo DOI (`24278485`), GitHub Repository, Change.org Petition | Sent (05:36 AM & 05:39 AM EST); Ticket `ISC-142741-X2T7Y` logged; offices reopen Dec 28 |

---

## Standardized Citation

> Adamina, A. R. (2026). *Home-Based Employment Preservation Accommodation (HBEPA): A Proposed Policy Framework and Technical Reference Architecture* (Version 7.0). Zenodo. https://zenodo.org/records/24278485
