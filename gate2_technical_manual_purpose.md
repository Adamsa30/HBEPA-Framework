# Gate 2 Technical Manual: Purpose, Architectural Scope & Operational Mandate

**Accommodation Authorization, Production Duty Exemption & Non-Termination Governance Layer**  
**Document ID:** `TOM-G2-PURPOSE-v1.0` | **Principal Architect:** Anna Rashae Adamina  
**Zenodo DOI Series:** `10.5281/zenodo.24776986` (`v7.0`) | `10.5281/zenodo.24218019` (`v1.0.1`) | Concept: `24218017`

> **Core Gate 2 Mandate:** Gate 2 bridges isolated clinical clearance (**Gate 1**) with cryptographic remote attendance (**Gate 3**) and medical-blind payroll processing (**Gate 4**). Its sole purpose is to codify written schedule parameters, formally waive baseline production quotas, preserve employment benefits, and enforce a human-led **Non-Termination Guardrail**—without ever exposing clinical diagnostics to Human Resources or line management.

---

## 1. Purpose & Structural Role in the Three-Gate Architecture

Within the Home-Based Employment Preservation Accommodation (HBEPA) reference architecture, **Gate 2** serves as the administrative governance and contractual authorization engine:

1. **Decoupling Continuity from Immediate Output:** Gate 2 formally relieves an eligible participant of standard metric-driven production quotas during fixed **30-, 60-, or 90-day** stabilization intervals while preserving active headcount status, tenure, retirement accrual, and employer-sponsored health coverage (`Form HBEPA-101`).
2. **Enforcing the Operational Data Firewall:** Gate 2 ingests strictly a flat binary determination (`{"op_verified": 1}` — `"Eligible"`) from the Gate 1 Secure Messaging Broker (`api_specification.md`). HR Compliance Directors and operational supervisors never receive raw medical charts, diagnoses, or secondary-school driver-education transcripts (`Form HBEPA-404`).
3. **Establishing Written Wage-and-Hour Boundaries:** Gate 2 defines exact daily shift windows, IANA time zones, meal/rest intervals, and written overtime pre-authorization rules, binding downstream timekeeping systems to the transparent payroll classification **`HBEPA-PRES`** (*Approved Employment Preservation Accommodation Time*).
4. **Blocking Automated Separation:** Gate 2 governs lifecycle transitions (`Form HBEPA-202`) under a strict **Non-Termination Guardrail**, ensuring that block expiration or administrative pauses trigger a documented human-led interactive review rather than automatic termination.

---

## 2. Gate 2 Input / Output & Responsibility Boundary Matrix

| Dimension | Permitted Gate 2 Scope | Strictly Prohibited Outside Scope |
| :--- | :--- | :--- |
| **Inbound Data (`From Gate 1`)** | Binary eligibility tag (`"Eligible"` / `op_verified = 1`), recommended block duration (`30`, `60`, or `90` days), and non-diagnostic functional availability notes. | Clinical diagnoses, physician letters, treatment histories, or educational transcripts (`VLAN-40` isolated). |
| **Core HRIS Configuration** | Written schedule (`approved_start_time` / `approved_end_time`), IANA `time_zone`, `production_duties_exempt = TRUE`, and state compliance rider (`Form HBEPA-505`). | Retroactive quota penalties, undocumented schedule changes, or discretionary benefit reductions. |
| **Outbound Routing (`To Gate 3 & 4`)** | Active authorization status (`Authorized` / `Grace_Period_14d`), shift window rules, and `HBEPA-PRES` pay code mapping. | Continuous webcam/GPS surveillance mandates or false certification of productive task completion. |
| **Primary Governance Owners** | **Accountable:** HR Compliance Director \| **Consulted:** Occupational Health Liaison & IT Security \| **Informed:** Corporate Payroll. | Ad-hoc supervisor medical inquiries or unilateral manager termination overrides. |

---

## 3. Related Gate 2 Implementation Artifacts

* **Intake & Execution Contract:** `operational_forms_suite.md` (`Form HBEPA-101`, `Form HBEPA-202`, `Form HBEPA-505`, `Form HBEPA-606`)
* **Database Schema & State Machine:** `database_schema.sql` (`hbepa_enterprise_core.accommodation_profiles`) & `hbepa_gate_orchestrator.py` (`AccommodationAuthorizationGate`)
* **Continuity & Recertification Loop:** `gate4_lifecycle_manual.md` & `gate4_recertification_protocol.md` (`TOM-2026-v1.5`)
