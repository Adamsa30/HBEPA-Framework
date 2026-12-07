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

> Adamina, A. R. (2026). *Home-Based Employment Preservation Accommodation (HBEPA): A Proposed Policy Framework and Technical Reference Architecture* (Version 7.0). Zenodo. https://zenodo.org/records/24776986
