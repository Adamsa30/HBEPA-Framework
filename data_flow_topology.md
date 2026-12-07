# HBEPA Enterprise Data Flow & Network Segmentation Topology

**VLAN Isolation, Firewall Port Matrix, Cryptographic Trust Boundaries & Data Residency Specification**  
**Principal Architect:** Anna Rashae Adamina  
**Zenodo DOI Series:** `10.5281/zenodo.24776986` (`v7.0`) | `10.5281/zenodo.24218019` (`v1.0.1`) | Concept: `24218017`

> **Topological Security Mandate:** HBEPA enforces strict **Zero-Trust Micro-Segmentation** across four isolated enterprise network zones. Raw clinical files (`Form HBEPA-404`) and secondary-school driver-education transcripts are confined to a non-routable Clinical VLAN (`VLAN-40`), bridged to corporate HRIS/Payroll zones solely through a schema-enforced **Deep Packet Inspection (`DPI`) Binary String Broker**.

---

## 1. End-to-End Segmented Topology Diagram

```mermaid
flowchart LR
    subgraph Z0["ZONE 0: RESIDENTIAL EDGE"]
        WS["Managed Workstation<br/>FIDO2 / WebAuthn Key<br/>(Cam/Mic/GPS Disabled)"]
    end

    subgraph Z1["ZONE 1: DMZ / IDENTITY GATEWAY (VLAN-10)"]
        VPN["Next-Gen VPN Gateway<br/>IPsec IKEv2 / mTLS 1.3"]
        IDP["Identity Provider (IdP)<br/>SAML 2.0 / OIDC + AAL2 MFA"]
        VPN <-->|"UDP 1812 / TCP 443"| IDP
    end

    subgraph Z2["ZONE 2: TELEMETRY & HRIS CORE (VLAN-20)"]
        MW["Timekeeping Middleware<br/>(HBEPA-PRES Engine)"]
        SIEM["Immutable SIEM / WORM<br/>(SHA-256 Audit Chain)"]
        HRIS["Core HRIS & Payroll<br/>(Medical-Blind)"]
        MW -->|"TCP 6514 (Syslog TLS)"| SIEM
        MW -->|"TCP 443 (mTLS)"| HRIS
    end

    subgraph Z3["ZONE 3: CLINICAL VAULT (VLAN-40 — AIR-GAPPED)"]
        BROKER["DPI Binary String Broker<br/>(Allows ONLY op_verified 1/0)"]
        OHDB["Occupational Health Vault<br/>(AES-256 + HSM Keys)"]
        OHDB -->|"Internal mTLS 1.3"| BROKER
    end

    WS ==>|"UDP 500/4500 or TCP 443<br/>(AES-256-GCM)"| VPN
    VPN -->|"TCP 443 (mTLS)"| MW
    HRIS <-->|"TCP 443 (Binary Only)"| BROKER
```

---

## 2. Firewall Access Control List (ACL) & Port Matrix

| Source Zone | Destination Zone | Protocol & Port | Encryption & Auth | Permitted Payload / Strict Drop Rule |
| :--- | :--- | :---: | :--- | :--- |
| **Zone 0 (Home Endpoint)** | **Zone 1 (VPN Gateway)** | `UDP 500/4500` or `TCP 443` | `IPsec IKEv2` / `mTLS 1.3` (`AES-256-GCM`) | Encrypted tunnel handshake only; split-tunneling and background camera/GPS telemetry blocked. |
| **Zone 1 (VPN Gateway)** | **Zone 1 (IdP / MFA)** | `TCP 443` / `UDP 1812` | `OIDC / SAML 2.0` (`RS256` / `ES256`) | Hardware `FIDO2` / `AAL2` assertion verification; drops unauthenticated requests. |
| **Zone 1 (Edge Gateways)** | **Zone 2 (Middleware & SIEM)** | `TCP 443` & `TCP 6514` | `mTLS 1.3` + `TLS 1.3` | Session start/heartbeat/logout events and SHA-256 chained audit records. |
| **Zone 2 (Timekeeping)** | **Zone 2 (HRIS & Payroll)** | `TCP 443` | `mTLS 1.3` + `RBAC` JWT | Approved `HBEPA-PRES` hours and `productive_work_certified: false`; zero clinical fields. |
| **Zone 3 (Clinical Vault)** | **Zone 2 (Core HRIS)** | `TCP 443` (via Broker) | `mTLS 1.3` + `DPI` Schema Filter | **Permits ONLY:** `{"op_verified": 1}` or `{0}` + binary status string. **Drops all PHI/JSON keys.** |
| **Zone 2 (HRIS / Managers)** | **Zone 3 (Clinical Vault)** | **DENY ALL** | Hardware VLAN Isolation | Direct queries, SQL connections, or file reads into `VLAN-40` are blocked at the firewall. |

---

## 3. Data Residency, Encryption & Retention Lifecycle

| Data Classification | Storage Zone | Encryption & Key Custody | Retention & Destruction Policy |
| :--- | :--- | :--- | :--- |
| **Clinical Certifications & Transcripts (`Form HBEPA-404`)** | `VLAN-40` Clinical Vault | `AES-256` at rest; HSM keys held solely by Occupational Health Liaisons | Retained per HIPAA / state medical-record statutes; purged via cryptographic erasure upon expiry. |
| **VPN, IdP & Timekeeping Audit Logs (`Gate 3`)** | `VLAN-20` WORM SIEM | `AES-256` + `SHA-256` hash chaining (`ImmutableAuditLog`) | Immutable object-lock retention per FLSA (`29 C.F.R. § 516`) and state wage-audit mandates. |
| **Payroll & Tax Packets (`HBEPA-PRES`)** | `VLAN-20` Payroll DB | `AES-256` + strict `RBAC` | Standard corporate payroll & IRS/state tax retention schedule (medical-blind). |
| **Ephemeral Broker Tokens (`T-14 Days` Cron)** | `VLAN-10 / 40` Memory | `mTLS 1.3` ephemeral session keys | Zero persistent disk storage; purged immediately upon `DPI` binary handshake completion. |
