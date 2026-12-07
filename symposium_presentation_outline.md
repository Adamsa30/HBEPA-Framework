# Academic Symposium & Policy Briefing Presentation Outline

**Title:** Home-Based Employment Preservation Accommodation (HBEPA): Decoupling Workforce Continuity from Immediate Task Production Through a Privacy-Preserving Three-Gate Architecture  
**Presenter & Principal Architect:** Anna Rashae Adamina (Avon, Indiana, USA)  
**Document ID:** `SYMP-OUTLINE-v1.0` | **Format:** 20-Minute Keynote / Panel Briefing + 10-Minute Q&A  
**Zenodo DOI Series:** [`10.5281/zenodo.24776986`](https://zenodo.org/records/24278485) (`v7.0`) | [`10.5281/zenodo.24218019`](https://zenodo.org/records/24776986) (`v1.0.1`) | Concept: `24218017`

---

## 1. Slide-by-Slide Presentation Structure (10 Slides)

| Slide | Section & Duration | Key Talking Points & Visual Anchors | Reference Artifacts |
| :---: | :--- | :--- | :--- |
| **01** | **Title & Archival Attribution** (`1 min`) | Introduce HBEPA v7.0, Zenodo DOI (`10.5281/zenodo.24776986`), bilingual open-source repositories, and institutional disability-rights submissions. | `release_announcement.md` & `academic_abstract.md` |
| **02** | **The All-or-Nothing Production Trap** (`2 min`) | Contrast conventional ADA/Equality Act task-modification models against chronic/episodic illness, neurodevelopmental boundaries, and lifelong non-driver transportation voids. | `legislative_brief_flsa.md` |
| **03** | **Core Concept: Employment Preservation** (`2 min`) | Define *Approved Employment Preservation Accommodation Time* (`HBEPA-PRES`) during fixed **30-, 60-, or 90-day** stabilization blocks without false work certification. | `operational_forms_suite.md` (`Form HBEPA-101`) |
| **04** | **Three-Gate Control Architecture** (`3 min`) | Walk through sequential Gate 1 (Clinical Firewall), Gate 2 (Authorization & Quota Waiver), and Gate 3 (Cryptographic Attendance) + Gate 4 Payroll Sync. | `data_flow_topology.md` & `network_topology.md` |
| **05** | **Gate 1: Operational Data Firewall (`VLAN-40`)** (`2 min`) | Demonstrate how `Form HBEPA-404` and driver-education transcripts stay inside an HSM-encrypted clinical vault, emitting only `{"op_verified": 1}` via `DPI` filtering. | `ohl_operations_manual.md` & `mock_clinical_callback_server.py` |
| **06** | **Gate 3: Zero-Trust Security Without Surveillance** (`2 min`) | Contrast **NIST SP 800-63 AAL2/AAL3** (`FIDO2` + `AES-256-GCM` VPN) against prohibited webcam capture, keystroke logging, and GPS tracking. | `SECURITY_HARDENING.md` & `it_security_faq.md` |
| **07** | **FLSA Alignment & Wage Auditing** (`2 min`) | Explain transparent `HBEPA-PRES` payroll segregation (`productive_work_certified = FALSE`), `> 40.0 hr/week` overtime flags, and WORM `SHA-256` logs. | `weekly_reconciliation.py` & `database_schema.sql` |
| **08** | **Human Dignity & Non-Termination Guardrail** (`2 min`) | Detail `T-14 Days` recertification, the **14-day administrative grace window**, non-punitive ISP disconnect holds, zero-travel equipment kits, and `Form HBEPA-606` appeals. | `gate4_recertification_daemon.md` & `EMERGENCY_RECOVERY.md` |
| **09** | **Model Legislation & 12-Month Pilot** (`2 min`) | Present the *HBEPA Act* (`congressional_law_creation_form.md`), 180-day DOL study, 25%–50% retention tax credit evaluation, and 5-phase corporate pilot roadmap. | `pilot_implementation_tracker.md` |
| **10** | **Live Reference Stack & Q&A** (`2 min + Q&A`) | Showcase open-source Python/SQL prototypes, GitHub Actions CI verification, and invite law-clinic, HR-lab, and legislative partnerships. | `simulate_end_to_end_session.py` & `CONTRIBUTING.md` |

---

## 2. Moderator & Panelist Q&A Prompts

1. **Labor & Disability Law:** *How does separating presence-based employment preservation (`HBEPA-PRES`) from standard production quotas protect employers against false-certification liability while expanding retention beyond conventional ADA job restructuring?*
2. **Privacy & Cybersecurity:** *How does the `VLAN-40` Deep Packet Inspection (`DPI`) binary broker prevent clinical diagnostic leakage while maintaining cryptographic auditability under `NIST SP 800-63 AAL2`?*
3. **Human Dignity & Governance:** *Why are hard-coded non-termination guardrails, 14-day administrative grace windows, and zero-travel doorstep hardware logistics essential for workers navigating chronic illness or transportation exclusion?*
