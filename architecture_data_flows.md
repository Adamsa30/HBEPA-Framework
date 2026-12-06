# HBEPA Architecture & Data Flows

**End-to-End Cryptographic Security, Telemetry Auditing, Payroll Integration, and Clinical Isolation Blueprint**  
**Principal Architect:** Anna Rashae Adamina  
**Primary Archival DOIs:** `10.5281/zenodo.24777602` | `10.5281/zenodo.24278485`

---

## 1. Interactive System Architecture Diagram (Mermaid)

```mermaid
flowchart TB
    PARTICIPANT["[ PARTICIPANT ]<br/>Employee Home Environment"]

    subgraph EDGE["SECURITY GATEWAY / ENTERPRISE EDGE"]
        direction LR
        VPN["Enterprise Secure<br/>VPN Tunnel (AES)"]
        IDP["Identity Provider (IdP)"]
        VPN <-->|"2. MFA"| IDP
    end

    subgraph CENTRAL["CENTRAL ARCHITECTURE & LOGGING"]
        direction TB
        SIEM["Immutable SIEM Audit Trail<br/>(WORM Storage)"]
        MIDDLEWARE["HBEPA Custom Timekeeping Middleware"]
        MIDDLEWARE -->|"4. Sync Telemetry<br/>(Mismatches Trigger Flag)"| SIEM
    end

    subgraph BUSINESS["CORE ENTERPRISE BUSINESS UNITS"]
        direction LR
        HRIS["Core HRIS Platform<br/>(Status Management)"]
        PAYROLL["Corporate Payroll<br/>Department"]
    end

    subgraph CLINICAL["CLINICAL & COMPLIANCE BOUNDARY"]
        direction TB
        BROKER["Secure Messaging Broker<br/>(Strict Outbound Payload: BINARY STRING ONLY)"]
        OHDB["Isolated Occupational Health Liaison Database<br/>(PHI / Functional Medical Diagnostics Rest)"]
        OHDB -->|"6. Verify Status<br/>('Eligible' / 'Denied')"| BROKER
    end

    PARTICIPANT -->|"1. Initiate Connection (mTLS 1.3)"| EDGE
    VPN -->|"3. Log Persistence"| CENTRAL
    IDP -->|"3. Log Auth"| CENTRAL
    MIDDLEWARE -->|"5. Transmit Present-Hours<br/>(Accommodation Code Only)"| BUSINESS
    HRIS <-->|"7. Query Eligibility"| BROKER
```

---

## 2. ASCII Reference Schematic

```text
                    [ PARTICIPANT ] (Employee Home Environment)
                                         │
                                         │ 1. Initiate Connection (mTLS 1.3)
                                         ▼
               ┌───────────────────────────────────────────────────┐
               │        SECURITY GATEWAY / ENTERPRISE EDGE         │
               │                                                   │
               │  ┌─────────────────────┐   ┌───────────────────┐  │
               │  │ Enterprise Secure   │◄─►│ Identity          │  │
               │  │ VPN Tunnel (AES)    │ 2 │ Provider (IdP)    │  │
               │  └─────────────────────┘MFA└───────────────────┘  │
               └──────────┬──────────────────────────────┬─────────┘
                          │ 3. Log Persistence           │ 3. Log Auth
                          ▼                              ▼
               ┌───────────────────────────────────────────────────┐
               │          CENTRAL ARCHITECTURE & LOGGING           │
               │                                                   │
               │  ┌─────────────────────────────────────────────┐  │
               │  │   Immutable SIEM Audit Trail (WORM Storage) │  │
               │  └─────────────────────────────────────────────┘  │
               │                         ▲                         │
               │                         │ 4. Sync Telemetry       │
               │                         │ (Mismatches Trigger Flag)
               │  ┌─────────────────────────────────────────────┐  │
               │  │   HBEPA Custom Timekeeping Middleware       │  │
               │  └─────────────────────────────────────────────┘  │
               └─────────────────────────┬─────────────────────────┘
                                         │
                                         │ 5. Transmit Present-Hours
                                         │ (Accommodation Code Only)
                                         ▼
               ┌───────────────────────────────────────────────────┐
               │          CORE ENTERPRISE BUSINESS UNITS           │
               │                                                   │
               │  ┌─────────────────────┐   ┌───────────────────┐  │
               │  │ Core HRIS Platform  │   │ Corporate Payroll │  │
               │  │ (Status Management) │   │ Department        │  │
               │  └─────────────────────┘   └───────────────────┘  │
               └─────────────────────────┬─────────────────────────┘
                                         ▲
                                         │ 7. Query Eligibility
                                         ▼
               ┌───────────────────────────────────────────────────┐
               │          CLINICAL & COMPLIANCE BOUNDARY           │
               │                                                   │
               │  ┌─────────────────────────────────────────────┐  │
               │  │ Secure Messaging Broker                     │  │
               │  │ (Strict Outbound Payload: BINARY STRING ONLY)│  │
               │  └─────────────────────────────────────────────┘  │
               │                         ▲                         │
               │                         │ 6. Verify Status        │
               │                         │ ('Eligible' / 'Denied') │
               │  ┌─────────────────────────────────────────────┐  │
               │  │ Isolated Occupational Health Liaison DB     │  │
               │  │ (PHI / Functional Medical Diagnostics Rest) │  │
               │  └─────────────────────────────────────────────┘  │
               └───────────────────────────────────────────────────┘
```

---

## 3. Data Flow Control Matrix

| Step | Pathway | Protocol / Control Mechanism | Payload & Privacy Boundary |
| :--- | :--- | :--- | :--- |
| **1** | Participant → Enterprise Edge | Mutual TLS (`mTLS 1.3`) into AES-encrypted Enterprise VPN | Establishes authenticated transport without invasive home video or GPS tracking |
| **2** | VPN Gateway ↔ Identity Provider | Multi-Factor Authentication (`MFA`) & OIDC token handshake | Cryptographically binds session identity to authorized participant |
| **3** | Edge Gateways → Central SIEM | Automated server-side persistence & auth log streaming | Writes tamper-evident timestamps to Write-Once-Read-Many (`WORM`) storage |
| **4** | Timekeeping Middleware → SIEM | Real-time session telemetry reconciliation | Routes clock-in/VPN mismatches to human-review flag queue without auto-penalties |
| **5** | Timekeeping → HRIS & Payroll | Presence-only payroll feed | Transmits verified hours and *Approved Employment Preservation Accommodation Time* code only |
| **6** | Occupational Health DB → Broker | Isolated clinical evaluation boundary | Strips all PHI/diagnostics; emits strictly `Eligible` or `Denied` binary string |
| **7** | HRIS ↔ Secure Messaging Broker | Eligibility status query interface | Confirms active accommodation eligibility while keeping clinical records air-gapped |
