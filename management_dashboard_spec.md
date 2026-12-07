# HBEPA Privacy-First Management & HR Compliance Dashboard Specification

**Role-Based Visibility Matrix, Abstracted Presence Indicators & Anti-Surveillance UI Guardrails**  
**Document ID:** `UI-SPEC-MGMT-v1.0` | **Principal Architect:** Anna Rashae Adamina  
**Zenodo DOI Series:** `10.5281/zenodo.24776986` (`v7.0`) | `10.5281/zenodo.24218019` (`v1.0.1`) | Concept: `24218017`

> **UI Privacy & Supervisory Blindness Mandate:** The HBEPA Management Dashboard is engineered under **Privacy-by-Design**. Line managers and HR Compliance Directors view only abstracted schedule adherence states (`AUTHENTICATED`, `AWAY / IDLING`, `GRACE_WINDOW`, `OFFLINE`) and upcoming 30/60/90-day review milestones. **Webcam feeds, microphone streams, keystroke/mouse telemetry, GPS maps, clinical diagnoses, and automated termination buttons are architecturally excluded from the UI.**

---

## 1. Role-Based Access Control (RBAC) Visibility Matrix

| Dashboard Module / Widget | Line Manager / Supervisor | HR Compliance Director | Corporate Payroll (`HBEPA-PRES`) | Occupational Health Liaison (`VLAN-40`) |
| :--- | :---: | :---: | :---: | :---: |
| **Abstracted Shift Presence Status** (`AUTHENTICATED` / `OFFLINE`) | **Read-Only** | **Read-Only** | **Read-Only** | No Access |
| **30 / 60 / 90-Day Checkpoint Countdown (`Form HBEPA-202`)** | **Read-Only** (Dates Only) | **Full Interactive** | No Access | **Recertification Queue** |
| **Verified `HBEPA-PRES` Payroll Hours & Batch Hashes** | No Access | **Read-Only** | **Full Reconciliation** | No Access |
| **Session Anomaly & Outage Hold Flags (`Form HBEPA-SEC-01`)** | No Access | **Triage & Approve** | **Read-Only Hold Status** | No Access |
| **Clinical Certifications & Transcripts (`Form HBEPA-404`)** | **BLOCKED (Zero Access)** | **BLOCKED (Binary Tag Only)** | **BLOCKED (Zero Access)** | **Full HSM Vault Access** |

---

## 2. Core UI Components & Prohibited Anti-Patterns

### A. Permitted Dashboard Widgets (`VLAN-20` HRIS Portal)
1. **Roster Presence Summary Card:** Displays scheduled shift window (`approved_start_time` – `approved_end_time`), IANA time zone, and abstracted cryptographic session status (`FIDO2 / AAL2 Verified`, `Camera/Mic Hardware Disabled`).
2. **Lifecycle Milestone Tracker (`Form HBEPA-202`):** Highlights upcoming **30-Day**, **60-Day**, and **90-Day** checkpoint dates and displays `14-Day Grace Window Active` badges (`TOM-2026-v1.5`) when automated `T-14` recertification is pending.
3. **Interactive Review & Appeal Routing Drawer (`Form HBEPA-202` / `HBEPA-606`):** Guides HR Compliance Directors through human-led transition pathways (`Pathway A` through `Pathway D`) and logs mandatory non-diagnostic interactive dialogue notes.
4. **Immutable Audit Verification Badge (`SHA-256`):** Displays real-time WORM log chain integrity status (`Chain Integrity Verified: True`) without exposing underlying clinical keys.

### B. Strictly Prohibited UI Elements (Hard-Coded Exclusion)
* **No Termination Action Button:** The UI provides **zero** single-click termination or automated separation controls upon block expiration or login mismatch.
* **No Surveillance Telemetry Panels:** Real-time screen thumbnails, webcam check-in modals, keystroke-per-minute charts, mouse-idle heatmaps, and Wi-Fi/GPS location pins are strictly forbidden.
* **No Productivity Quota Scorecards:** Because `production_duties_exempt = TRUE` (`database_schema.sql`), participant profiles omit standard task-output leaderboards or quota-deficit alerts.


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

---

## Standardized Citation

> Adamina, A. R. (2026). *Home-Based Employment Preservation Accommodation (HBEPA): A Proposed Policy Framework and Technical Reference Architecture* (Version 7.0). Zenodo. https://zenodo.org/records/24776986
