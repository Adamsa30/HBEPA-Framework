# HBEPA Enterprise REST & Binary-Broker API Specification

**Version:** `1.0` | **Transport Security:** Mutual TLS (`mTLS 1.3`) + OAuth 2.0 / OIDC (`RS256` / `ES256`)  
**Principal Architect:** Anna Rashae Adamina  
**Zenodo DOI Series:** `10.5281/zenodo.24776986` (`v7.0`) | `10.5281/zenodo.24218019` (`v1.0.1`) | Concept: `24218017`

> **API Data-Boundary Mandate:** All endpoints enforce HBEPA's **Operational Data Firewall**. Clinical payloads (`Form HBEPA-404`) terminate exclusively inside the isolated Occupational Health Vault (`/v1/clinical/*`). Downstream HRIS and Corporate Payroll consumers receive strictly schema-validated binary strings (`"Eligible"`, `"Additional Information Required"`, `"Not Eligible"`, or `{"op_verified": 1}`) and verified `HBEPA-PRES` presence hours.

---

## 1. Authentication & Security Headers

Every API request requires mutual TLS (`mTLS 1.3`) client certificates paired with short-lived (`<= 60 min`) OIDC bearer tokens scoped by Role-Based Access Control (`RBAC`):

```http
Authorization: Bearer <OIDC_JWT_TOKEN>
X-HBEPA-Gate-Scope: gate1-clinical | gate2-hris | gate3-timekeeping | gate4-payroll
X-Request-ID: <UUIDv4>
Content-Type: application/json
```

---

## 2. Core Gate Endpoints

| Gate | Method & Endpoint | Authorized Caller | Payload & Privacy Boundary |
| :--- | :--- | :--- | :--- |
| **Gate 1 (Clinical Vault)** | `POST /v1/clinical/evaluations` | Occupational Health Liaison | Ingests minimum-necessary functional certification (`Form HBEPA-404`) into encrypted HSM vault; never exposed to HR/Payroll. |
| **Gate 1 → Gate 2 Broker** | `GET /v1/broker/eligibility/{employee_id}` | Core HRIS Platform | Passes through `DPI` filter; returns **strictly** a flat binary status tag (`op_verified` + binary string) with zero diagnostic fields. |
| **Gate 2 (Authorization)** | `POST /v1/hris/accommodations` | HR Compliance Director | Activates fixed `30`, `60`, or `90`-day block, shift window, time zone, and production duty exemption. |
| **Gate 3 (Timekeeping)** | `POST /v1/timekeeping/punches` | Timekeeping Middleware | Validates active `VPN` tunnel ID + `NIST SP 800-63 AAL2` MFA token and appends immutable `HBEPA-PRES` timestamp. |
| **Gate 3 (Audit Amendment)** | `POST /v1/timekeeping/corrections` | HR Compliance / Security | Appends auditable `Form HBEPA-303` adjustment to SHA-256 hash chain without overwriting historical timestamps. |
| **Gate 4 (Payroll Feed)** | `GET /v1/payroll/packets/{employee_id}` | Corporate Payroll Dept. | Returns approved `HBEPA-PRES` hours and `productive_work_certified: false`; completely blind to clinical records. |

---

## 3. Schema-Enforced JSON Contracts

### A. Gate 1 → Gate 2 Binary Broker Response (`GET /v1/broker/eligibility/{employee_id}`)
*Any JSON key outside this schema is dropped by the Operational Data Firewall (`DPI`).*

```json
{
  "employee_id": "EMP-2026-0042",
  "op_verified": 1,
  "binary_determination": "Eligible",
  "recommended_block_days": 90,
  "evaluated_at_utc": "2026-12-07T14:00:00Z"
}
```

### B. Gate 3 Authenticated Timekeeping Punch (`POST /v1/timekeeping/punches`)
*Prohibits GPS coordinates, webcam frames, or keystroke metrics.*

```json
{
  "employee_id": "EMP-2026-0042",
  "event_type": "CLOCK-IN",
  "vpn_session_id": "VPN-8F3A91C04B2E",
  "mfa_assurance_level": "NIST-800-63-AAL2",
  "labor_classification_code": "HBEPA-PRES",
  "timestamp_utc": "2026-12-07T14:00:05Z"
}
```

### C. Gate 4 Medical-Blind Payroll Packet (`GET /v1/payroll/packets/{employee_id}`)

```json
{
  "employee_id": "EMP-2026-0042",
  "pay_period": "2026-12-01_to_2026-12-15",
  "approved_hours": 80.0,
  "accommodation_code": "HBEPA-PRES",
  "productive_work_certified": false,
  "overtime_review_flagged": false,
  "audit_chain_hash": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
}
```

---

## 4. Non-Punitive Error & Anomaly Status Codes

| HTTP Status | HBEPA Error Code | Operational Behavior & Non-Termination Safeguard |
| :---: | :--- | :--- |
| `403 Forbidden` | `HBEPA_MFA_OR_VPN_REQUIRED` | Blocks clock-in until active encrypted VPN tunnel and AAL2 MFA token are verified. |
| `409 Conflict` | `HBEPA_SESSION_MISMATCH_FLAG` | Routes timestamp discrepancy to **`Form HBEPA-SEC-01`** human review queue; **never triggers automatic termination**. |
| `422 Unprocessable` | `HBEPA_FIREWALL_SCHEMA_VIOLATION` | Rejects any payload attempting to pass clinical PHI fields across the Gate 1 boundary. |
