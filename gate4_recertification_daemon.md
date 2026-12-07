# Gate 4 Automated Recertification Daemon (`Status Sync Daemon`) Specification

**Zero-Touch `T-14 Days` Lifecycle Cron Service, Ephemeral `mTLS 1.3` Token Architecture & Non-Termination State Machine**  
**Document ID:** `TOM-G4-DAEMON-v1.0` | **Reference Implementation:** `database_cleanup_cron.py`  
**Principal Architect:** Anna Rashae Adamina  
**Zenodo DOI Series:** `10.5281/zenodo.24776986` (`v7.0`) | `10.5281/zenodo.24218019` (`v1.0.1`) | Concept: `24218017`

> **Daemon Privacy & Continuity Mandate:** The Gate 4 **Status Sync Daemon** automates 30-, 60-, and 90-day accommodation block renewals without human supervisor intervention or clinical exposure. It operates strictly on pseudonymous keys over `mTLS 1.3`, purges ephemeral broker tokens from memory immediately after each Deep Packet Inspection (`DPI`) binary handshake, and enforces a mandatory **14-day administrative grace window** plus the **Non-Termination Guardrail**.

---

## 1. Daemon Execution Pipeline & State Transitions

```mermaid
stateDiagram-v2
    [*] --> Authorized: Gate 2 Activation (30/60/90d)
    Authorized --> T14_Query_Dispatched: Cron detects T-14 Days boundary
    T14_Query_Dispatched --> Authorized: DPI Broker returns {"op_verified": 1} (Block Extended)
    T14_Query_Dispatched --> Grace_Period_14d: Expiration reached without renewal (0 / Pending)
    Grace_Period_14d --> Authorized: Telehealth Form HBEPA-404 verified within 14d
    Grace_Period_14d --> Pending_Interactive_Review: 14d grace elapsed (Non-Termination Guardrail)
    Pending_Interactive_Review --> [*]: Human-Led HR Review (Form HBEPA-202)
```

---

## 2. Scheduled Cron Jobs & Operational Parameters

| Cron Job | Schedule | Target Zone & Table | Execution Logic & Safeguard |
| :--- | :---: | :--- | :--- |
| **`hbepa-t14-boundary-scan`** | Daily `02:00 UTC` | `VLAN-20` `accommodation_profiles` | Scans `review_date_utc`; when `days_remaining <= 14`, dispatches an anonymized `mTLS 1.3` token to the Secure Messaging Broker (`/v1/broker/eligibility/{employee_id}`). |
| **`hbepa-ephemeral-token-gc`** | Every `5 Minutes` | `VLAN-10 / 40` Volatile Memory | Purges completed or expired (`> 300s`) broker tokens (`purge_ephemeral_broker_tokens`); guarantees zero persistent disk storage of session keys. |
| **`hbepa-grace-window-guard`** | Hourly | `VLAN-20` `accommodation_profiles` | Transitions expired unrenewed blocks into `'Grace_Period_14d'` (keeping VPN persistence and `HBEPA-PRES` payroll active) and routes elapsed grace blocks to `'Pending_Interactive_Review'` (**blocking auto-termination**). |
| **`hbepa-vault-retention-gc`** | Daily `03:30 UTC` | `VLAN-40` `clinical_submissions` | Executes HSM key destruction (`CRYPTO_ERASED_HSM_KEY_DESTROYED`) on expired clinical records (`purge_expired_clinical_records`) while leaving `VLAN-20` WORM audit logs intact. |

---

## 3. Daemon Security & Observability Controls

* **Least-Privilege Service Account:** Runs under a non-interactive RBAC service identity (`svc-hbepa-sync`) permitted to query `accommodation_profiles` and invoke the `DPI` Binary String Broker, with **zero read access** to `hbepa_clinical_vault.clinical_submissions`.
* **Cryptographic Audit Sealing:** Every state transition, token purge, and grace-window activation appends a `SHA-256` hash-chained event to `hbepa_enterprise_core.immutable_audit_log`.
* **Fault-Tolerant Retry Integration:** Transient network timeouts between the daemon and the Secure Messaging Broker invoke `HBEPADatabaseRetryHandler` (`database_retry_handler.py`) with bounded exponential backoff before raising a non-punitive `Form HBEPA-SEC-01` alert.
