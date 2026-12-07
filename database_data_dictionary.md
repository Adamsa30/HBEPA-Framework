# HBEPA Enterprise Database Schema & Data Dictionary

**Normalized Relational Tables, Column Data Types, VLAN Isolation Zones & Privacy Boundaries**  
**Principal Architect:** Anna Rashae Adamina  
**Zenodo DOI Series:** `10.5281/zenodo.24776986` (`v7.0`) | `10.5281/zenodo.24218019` (`v1.0.1`) | Concept: `24218017`

> **Schema Isolation Mandate:** Tables in **Zone 3 (`VLAN-40` Clinical Vault)** and **Zone 2 (`VLAN-20` Core HRIS / Payroll)** are physically and logically separated. Cross-zone foreign keys are strictly prohibited; linkage relies exclusively on pseudonymous `employee_id` keys routed through the **DPI Binary String Broker** (`{"op_verified": 1}` or `{0}`).

---

## 1. Zone 3 (`VLAN-40` Air-Gapped Clinical Vault): `clinical_submissions`

*Maps to `ClinicalSubmission` (`hbepa_gate_orchestrator.py`) and `Form HBEPA-404`. Encrypted at rest (`AES-256` + HSM keys) with zero HR/Payroll read permissions.*

| Column Name | Data Type | Constraints | Description & Privacy Classification |
| :--- | :--- | :--- | :--- |
| `vault_id` | `UUID` | `PRIMARY KEY` | Unique internal clinical vault record identifier (`Form HBEPA-404` File ID). |
| `employee_id` | `VARCHAR(32)` | `NOT NULL, INDEXED` | Pseudonymous participant key (no raw SSN or diagnostic fields in key string). |
| `has_qualifying_condition` | `BOOLEAN` | `NOT NULL` | Clinician certification confirming qualifying physical, mental, or neurological condition. |
| `functional_limitations_summary` | `TEXT` | `ENCRYPTED (HSM)` | Minimum-necessary work/commuting restriction notes (never complete medical charts). |
| `driver_education_completed` | `BOOLEAN` | `NOT NULL` | Secondary-school transcript check (`FALSE` confirms lifelong driver-education void). |
| `expected_duration_days` | `INTEGER` | `CHECK IN (30,60,90)` | Clinically recommended stabilization block interval. |
| `binary_determination` | `VARCHAR(32)` | `NOT NULL` | Restricted outbound status: `'Eligible'`, `'Additional Information Required'`, or `'Not Eligible'`. |
| `retention_expires_utc` | `TIMESTAMPTZ` | `NOT NULL` | Statutory expiration timestamp triggering HSM cryptographic erasure (`database_cleanup_cron.py`). |

---

## 2. Zone 2 (`VLAN-20` Core HRIS): `accommodation_profiles`

*Maps to `AccommodationProfile` (`hbepa_gate_orchestrator.py`) and `Form HBEPA-101` / `Form HBEPA-202`. Medical-blind operational table.*

| Column Name | Data Type | Constraints | Description & Operational Rule |
| :--- | :--- | :--- | :--- |
| `profile_id` | `UUID` | `PRIMARY KEY` | Unique HBEPA accommodation agreement identifier (`Form HBEPA-101`). |
| `employee_id` | `VARCHAR(32)` | `UNIQUE, NOT NULL` | Links participant to Core HRIS record without exposing clinical data. |
| `op_verified` | `SMALLINT` | `CHECK IN (0, 1)` | Flat binary tag ingested from Gate 1 DPI Broker (`1` = Eligible, `0` = Unverified/Paused). |
| `accommodation_status` | `VARCHAR(40)` | `NOT NULL` | Lifecycle state: `'Authorized'`, `'Grace_Period_14d'`, `'Paused_Anomaly'`, or `'Pending_Interactive_Review'`. |
| `approved_start_time` | `TIME` | `NOT NULL` | Written daily shift start boundary (e.g., `09:00:00`). |
| `approved_end_time` | `TIME` | `NOT NULL` | Written daily shift end boundary (e.g., `17:00:00`). |
| `time_zone` | `VARCHAR(64)` | `NOT NULL` | IANA time zone identifier (e.g., `'America/Indiana/Indianapolis'`). |
| `evaluation_interval_days` | `INTEGER` | `CHECK IN (30,60,90)` | Fixed governance checkpoint interval (`Form HBEPA-202`). |
| `review_date_utc` | `TIMESTAMPTZ` | `NOT NULL` | Block boundary triggering `T-14 Days` automated recertification (`TOM-2026-v1.5`). |
| `production_duties_exempt` | `BOOLEAN` | `DEFAULT TRUE` | Enforces formal waiver of metric-driven baseline production duties. |

---

## 3. Zone 2 (`VLAN-20` Timekeeping Middleware): `timekeeping_entries`

*Maps to `TimekeepingEntry` (`hbepa_gate_orchestrator.py`) and `Form HBEPA-303`. Prohibits GPS, webcam, or keystroke columns.*

| Column Name | Data Type | Constraints | Description & FLSA Integrity Rule |
| :--- | :--- | :--- | :--- |
| `entry_id` | `UUID` | `PRIMARY KEY` | Immutable shift record identifier. |
| `employee_id` | `VARCHAR(32)` | `NOT NULL, INDEXED` | Participant identifier. |
| `vpn_session_id` | `VARCHAR(64)` | `NOT NULL` | Cryptographic enterprise VPN tunnel ID (`AES-256-GCM`). |
| `mfa_assurance_level` | `VARCHAR(32)` | `NOT NULL` | Hardware authentication level (`'NIST-800-63-AAL2'` or `'AAL3'`). |
| `clock_in_utc` | `TIMESTAMPTZ` | `NOT NULL` | Authenticated shift start timestamp. |
| `clock_out_utc` | `TIMESTAMPTZ` | `NULLABLE` | Authenticated shift end timestamp. |
| `labor_classification_code` | `VARCHAR(32)` | `DEFAULT 'HBEPA-PRES'` | Transparent FLSA pay code (*Approved Employment Preservation Accommodation Time*). |
| `hours_logged` | `NUMERIC(5,2)` | `CHECK >= 0` | Verified presence hours transmitted to Corporate Payroll. |
| `flagged_for_review` | `BOOLEAN` | `DEFAULT FALSE` | Routes technical session mismatches to human review (`Form HBEPA-SEC-01`); never auto-terminates. |

---

## 4. Zone 2 (`VLAN-20` WORM SIEM Storage): `immutable_audit_log`

*Maps to `AuditEvent` (`hbepa_gate_orchestrator.py`). Stored on Write-Once-Read-Many (`WORM`) object-lock storage.*

| Column Name | Data Type | Constraints | Description & Tamper-Evidence Rule |
| :--- | :--- | :--- | :--- |
| `event_id` | `UUID` | `PRIMARY KEY` | Unique append-only audit event identifier. |
| `timestamp_utc` | `TIMESTAMPTZ` | `NOT NULL` | Server-synchronized UTC timestamp. |
| `gate` | `VARCHAR(48)` | `NOT NULL` | Originating governance gate (`Gate 1` through `Gate 4`). |
| `actor_role` | `VARCHAR(64)` | `NOT NULL` | RBAC role executing action (e.g., `'Occupational Health Liaison'`, `'HR Compliance Director'`). |
| `action` | `VARCHAR(64)` | `NOT NULL` | Standardized audit event verb (e.g., `'ISSUED_BINARY_DETERMINATION'`, `'CLOCK_IN_RECORDED'`). |
| `previous_hash` | `CHAR(64)` | `NOT NULL` | `SHA-256` digest of immediately preceding audit record (`0`×64 for genesis event). |
| `event_hash` | `CHAR(64)` | `UNIQUE, NOT NULL` | `SHA-256` cryptographic digest sealing current payload and `previous_hash`. |
