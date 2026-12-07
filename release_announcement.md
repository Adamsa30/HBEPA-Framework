# Official Release Announcement: HBEPA Reference Suite v7.0

**Release Date:** December 2026 | **Principal Architect:** Anna Rashae Adamina (Avon, Indiana, USA)  
**Primary Archival DOI (v7.0):** [`10.5281/zenodo.24776986`](https://zenodo.org/records/24776986) | **Concept DOI:** `24218017`  
**Bilingual Repositories:** [Adamsa30/HBEPA-Framework](https://github.com/Adamsa30/HBEPA-Framework) (English) • [Adamsa30/HBEPA-Cadre-Francais](https://github.com/Adamsa30/HBEPA-Cadre-Francais) (French)

---

## 1. Release Overview

We are pleased to announce the publication of **Version 7.0** of the **Home-Based Employment Preservation Accommodation (HBEPA)** Policy Framework & Technical Reference Architecture. Designed for disability-rights researchers, comparative labor-law clinics, HR innovation labs, cybersecurity engineers, and legislative drafters, v7.0 delivers an end-to-end, fully auditable reference suite for decoupling workforce continuity from immediate metric-driven production during **30-, 60-, or 90-day** stabilization blocks.

---

## 2. Key Highlights in Version 7.0

* **Congressional & Legislative Law Creation Form (`congressional_law_creation_form.md` & `legislative_brief_flsa.md`):** Translates HBEPA into model statutory text (*HBEPA Act*), codifying *Approved Employment Preservation Accommodation Time* (`HBEPA-PRES`), a 180-day U.S. Department of Labor study, and a 12-month voluntary corporate pilot program (`pilot_implementation_tracker.md`).
* **Unified Governance & Operational Forms Suite (`operational_forms_suite.md`):** Standardizes intake (`Form HBEPA-101`), 30/60/90-day lifecycle reviews (`Form HBEPA-202`), timekeeping dispute resolution (`Form HBEPA-303`), minimum-information clinical validation (`Form HBEPA-404`), Indiana & multi-state statutory addenda (`Form HBEPA-505`), due-process appeals (`Form HBEPA-606`), and zero-travel equipment provisioning (`Form HBEPA-EQP-01`).
* **Executable Zero-Trust Python & SQL Reference Stack (9 Python Modules + 2 SQL Scripts):** Includes zero-dependency standard-library implementations for multi-gate cohort validation (`process_hbepa_validation_gates.py`), SHA-256 WORM audit orchestration (`hbepa_gate_orchestrator.py`), `DPI` clinical firewall filtering (`mock_clinical_callback_server.py`), `T-14 Days` cron recertification (`database_cleanup_cron.py`), weekly FLSA payroll reconciliation (`weekly_reconciliation.py`), non-punitive disconnect triage (`process_hbepa_disconnect_events.py`), and PostgreSQL schema/rollback scripts (`database_schema.sql`, `database_rollback.sql`).
* **Automated GitHub Actions CI & Full Bilingual Parity:** Verified continuously by `.github/workflows/audit.yml` with complete 1:1 parity across English and French repositories.

---

## 3. Core Non-Negotiable Safeguards

1. **Strict Medical Segregation (`VLAN-40`):** Raw clinical certifications and secondary-school driver-education transcripts never cross into HRIS or Corporate Payroll—only flat binary determinations (`"Eligible"`, `"Additional Information Required"`, or `"Not Eligible"`).
2. **Absolute Reporting Integrity (`HBEPA-PRES`):** Presence-based stabilization shifts are never misrepresented as productive task output.
3. **Zero Environmental Surveillance:** Continuous webcam capture, microphone streams, keystroke-quota logging, and GPS tracking are strictly prohibited.
4. **Human-Led Non-Termination Guardrail:** Block expiration or technical VPN/ISP anomalies never trigger automatic employment termination.

---

## 4. Citation & Institutional Evaluation

> Adamina, A. R. (2026). *Home-Based Employment Preservation Accommodation (HBEPA): A Proposed Policy Framework and Technical Reference Architecture* (Version 7.0). Zenodo. https://zenodo.org/records/24278485
