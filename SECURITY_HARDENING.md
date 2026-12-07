# HBEPA Enterprise Security Hardening & Cryptographic Baseline

**Zero-Trust Network Isolation, NIST SP 800-63 AAL2/AAL3 Identity Assurance, Deep Packet Inspection (DPI) Firewall Rules & WORM Audit Hardening**  
**Principal Architect:** Anna Rashae Adamina  
**Zenodo DOI Series:** `10.5281/zenodo.24776986` (`v7.0`) | `10.5281/zenodo.24218019` (`v1.0.1`) | Concept: `24218017`

> **Security & Privacy Mandate:** Every technical control in the HBEPA reference architecture is engineered to achieve high cryptographic assurance (`NIST SP 800-63 AAL2/AAL3`) **without introducing invasive employee surveillance**. Continuous webcam capture, microphone monitoring, keystroke-quota logging, and GPS geolocation tracking are strictly prohibited at the endpoint, gateway, and policy layers.

---

## 1. Cryptographic Transport & Identity Assurance Baseline

| Control Layer | Mandatory Hardening Standard | Prohibited Weak Configurations |
| :--- | :--- | :--- |
| **Transport & VPN Tunnel (`Gate 2`)** | **IPsec IKEv2** or **Mutual TLS (`mTLS 1.3`)** with **AES-256-GCM** encryption, **SHA-384** integrity hashing, and ECDHE Perfect Forward Secrecy (PFS) | TLS 1.0/1.1, SSLv3, static RSA key exchange, CBC-mode ciphers, or split-tunnel bypasses for timekeeping portals |
| **Authentication & MFA (`NIST SP 800-63`)** | **AAL2 / AAL3** hardware-backed **FIDO2 / WebAuthn** security keys (`flags.UP = 1`, `flags.UV = 1`) or FIPS 140-3 validated OATH TOTP tokens via SAML 2.0 / OIDC (`RS256` / `ES256` signed JWTs) | SMS/voice OTP fallback, reusable static passwords without MFA, or unsigned JWT payloads |
| **Session Lifecycle & Token TTL** | Short-lived OIDC access tokens (`<= 60 minutes`) bound to active VPN tunnel state; automatic session revocation upon anomalous token replay (`Form HBEPA-SEC-01`) | Indefinite session cookies or unauthenticated clock-in API endpoints |

---

## 2. Operational Data Firewall & Clinical Vault Hardening (`Gate 1`)

To enforce **Strict Medical Segregation** (`HIPAA 45 C.F.R. Parts 160 & 164`, `GDPR Art. 5(1)(c)`, and `Ind. Code § 24-4.9`), infrastructure teams must isolate the **Occupational Health Liaison Database** behind a non-routable VLAN and a strict **Secure Messaging Broker**:

1. **Schema-Enforced Payload Stripping (`DPI`):** Outbound traffic from the clinical vault passes through a Deep Packet Inspection filter that drops any JSON keys outside the allowed binary schema, emitting strictly `{"op_verified": 1}` (`Eligible`) or `{"op_verified": 0}` (`Not Eligible` / `Additional Information Required`).
2. **Encryption at Rest & Key Custody:** Clinical records and secondary-school driver-education transcripts (`Form HBEPA-404`) must be encrypted at rest using **AES-256** with dedicated Hardware Security Module (HSM) keys accessible exclusively to Occupational Health Liaisons—never shared with HRIS, Corporate Payroll, or external IT MSPs.
3. **Zero Local Endpoint Caching:** Provisioned workstations (`Form HBEPA-EQP-01`) must block local browser caching or offline file downloads from clinical intake portals.

---

## 3. Endpoint Hardening & Anti-Surveillance Verification (`Form HBEPA-EQP-01`)

Before shipping a managed workstation or thin client to a participant's residence, IT Asset Management must verify and sign off on the following endpoint baseline:

* **OS & EDR Integrity:** Automated OS security patching, Endpoint Detection and Response (EDR) malware protection, full-disk encryption (BitLocker / FileVault), and automatic screen-lock timeout (`15 minutes`).
* **Hardware Telemetry Lockout:** Group Policy / MDM profiles explicitly disable background webcam activation, microphone access, keystroke-quota trackers, and GPS/Wi-Fi geolocation APIs (`navigator.geolocation` blocked).
* **Least-Privilege Access (RBAC):** Participants operate under standard non-administrative user accounts; external IT vendors (`Net Help 24/7`, `Preeminent Technologies`) hold scoped endpoint-maintenance roles with zero access to IdP identity stores or payroll databases.

---

## 4. Immutable Audit Trail & WORM Storage Controls (`Gate 3`)

* **Cryptographic Hash Chaining:** Every gate transition, VPN/MFA handshake, clock-in/clock-out event, and administrative adjustment (`Form HBEPA-303`) is appended to an immutable audit log (`ImmutableAuditLog` in `hbepa_gate_orchestrator.py`) linked via **SHA-256** previous-event hashes.
* **Write-Once-Read-Many (`WORM`) Retention:** SIEM audit logs are replicated to immutable object-lock storage so neither system administrators nor HR managers can silently alter or delete historical attendance timestamps.
