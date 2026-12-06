# HBEPA Enterprise Technical Reference Suite

**Cryptographic Gate Topology, NIST SP 800-63 Presence Validation, Operational Data Firewall, RACI Governance, FLSA Logic, Intake Templates & Privacy-First HRIS UX**  
**Principal Architect:** Anna Rashae Adamina  
**Primary Archival DOIs:** `10.5281/zenodo.24777602` | `10.5281/zenodo.24278485`

---

## Module 1: Cryptographic Network Security Gate Topology

**Reference Architecture:** Enterprise VPN & Multi-Factor Authentication Interfacing

```mermaid
flowchart LR
    CLIENT["Remote Client<br/>VPN Endpoint w/ MFA Token"]
    VPN["Enterprise VPN Gateway<br/>Next-Gen Firewall"]
    MFA["MFA Auth Server / IdP<br/>FortiToken / Duo / Azure"]
    LAN["Protected Corporate LAN<br/>Internal Trusted Network Zone"]

    CLIENT <-->|"1. Initiate (IKEv2 / TLS)"| VPN
    VPN <-->|"2. RADIUS / SAML 2.0"| MFA
    VPN -->|"3. Tunnel Established (AES-256)"| LAN
```

### Sequential Verification & Traffic Flow
1. **Phase 1 — Tunnel Initiation & Primary Authentication:** The remote client initiates an encrypted session (via IPsec IKEv2 or SSL/TLS) to the Enterprise VPN Gateway and submits primary credentials.
2. **Phase 2 — Authentication Delegation:** The VPN Gateway suspends final tunnel assembly and proxies the identity verification payload to the MFA Server / Identity Provider (IdP) using secure RADIUS or SAML 2.0 protocols.
3. **Phase 3 — Secondary Token Challenge:** The MFA Server verifies primary credentials, triggers a push notification or requests a Time-Based One-Time Password (TOTP) from the user's hardware/software token, and performs validation.
4. **Phase 4 — Cryptographic Gate Enforcement:** Upon receiving an `Access-Accept` response from the MFA server, the VPN Gateway authorizes Phase 2 of the IPsec handshake, instantiating the symmetric **AES-256 encrypted tunnel** and routing data into the Protected Corporate LAN.

### Component Specifications & Protocol Matrix

| Component | Protocols & Tech | Cryptographic & Operational Role |
| :--- | :--- | :--- |
| **Remote Endpoint** | `IPSEC / TLS`, TOTP Client | Generates primary credentials and time-synchronized cryptographic authentication tokens. Terminates one end of the secure network gate. |
| **Enterprise VPN Gateway** | `NEXT-GEN FIREWALL`, AES-256-GCM, SHA-384 | Acts as the network perimeter gatekeeper. Decrypts tunnel payload data and manages access control lists (ACLs) into trusted segments. |
| **MFA Validation Engine** | `RADIUS / SAML 2.0`, OATH TOTP / Push API | Centralized identity validator. Matches incoming token attributes against active authentication matrices to grant policy approval. |
| **Trusted Network Zone** | VLAN Segmentation, Zero-Trust Policies | Secure destination zone holding core corporate resources, strictly unreachable until cryptographic and multi-factor gates are cleared. |

---

## Module 2: NIST SP 800-63 Aligned Presence Validation Flowcharts

### 2.1 Cryptographic User Presence Verification Flowchart (AAL2 / AAL3)
1. **Authentication Challenge Initiated:** Relying Party (RP) server issues a unique cryptographic challenge nonce over TLS to the client device.
2. **Local Authenticator Invocation:** The client system communicates with the local hardware authenticator (e.g., FIDO2 Security Key or TPM) via WebAuthn API. **No location API is invoked.**
3. **User Presence (`UP`) Test:** Authenticator prompts for local physical interaction (capacitive touch or button press). *If NO:* Fail authentication. *If YES:* Proceed.
4. **User Verification (`UV`) Test (Optional for AAL3):** Authenticator checks local PIN or biometric matching within the secure enclave. *If NO:* Deny signature generation. *If YES:* Proceed.
5. **Cryptographic Assertion Generation:** The authenticator signs the challenge nonce using the device's private key (`flags.UP = 1`, `flags.UV = 1`).
6. **Server Validation:** The server validates the signature and confirms presence based strictly on the cryptographically signed flags. **Zero geolocation data is processed.**

### 2.2 Proximity-Based Presence Verification Flowchart
1. **Out-of-Band (OOB) Channel Establishment:** Desktop initiates login; server sends push notification to the user's registered mobile device via secure token channels.
2. **Local Wireless Discovery (`BLE / UWB`):** Mobile device broadcasts an ephemeral, single-use cryptographically rotated beacon ID over Bluetooth LE or Ultra-Wideband (UWB). Desktop scans locally for this specific ID.
3. **RTT / Signal Strength Threshold Check:** Desktop measures Round-Trip Time (RTT) or RSSI to ensure the signal originates within physical proximity (`< 3 meters`), mitigating remote relay attacks.
4. **Symmetric Proof Transmission:** Desktop confirms receipt of the local beacon while the mobile device signs the session request; the server matches tokens to prove physical co-location without latitude/longitude data.

### 2.3 Security Properties & NIST SP 800-63 Alignment

| Mechanism | Presence Proof Method | Privacy Profile | NIST SP 800-63B Alignment |
| :--- | :--- | :--- | :--- |
| **FIDO2 / WebAuthn** | Hardware token capacitive gesture or local biometric validation | **Excellent:** No telemetry or geographic data leaves the secure boundary | Meets AAL2 (`UP` flag) and AAL3 (`UV` flag with multi-factor cryptographic hardware) |
| **BLE / UWB Proximity** | Time-of-flight / signal-range validation across local peer-to-peer radios | **Excellent:** Only ensures relative distance; absolute coordinates remain completely unexposed | Satisfies Out-of-Band channel security requirements against remote session hijacking |

---

## Module 3: Operational Data Firewall Schematic

```text
┌───────────────────────────┐      ┌────────────────────────────────────────┐      ┌───────────────────────────┐
│ ADMINISTRATIVE ENVIRONMENT│      │       OPERATIONAL DATA FIREWALL        │      │ HRIS SOFTWARE ENVIRONMENT │
│                           │      │  Deep Packet Inspection & Stripping    │      │                           │
│ • Admin Directory / IdP   │─────►│ BLOCKED: user_id, salary, ssn, SQL     │─────►│ • HRIS API Gateway        │
│ • Internal Operations Eng.│      │        ↓ STRIPPED TO BINARY TAG ↓      │      │ • Status Sync Daemon      │
│ • Outbound Data Broker    │      │ ALLOWED: {"op_verified": 1} or {0}     │      │ • Isolated Personnel DB   │
└───────────────────────────┘      └────────────────────────────────────────┘      └───────────────────────────┘
```

* **Zero PII Leakage:** No names, emails, salaries, or identifiers are transmitted. The firewall strips out all schema variations, dropping any unexpected keys or content.
* **Binary State Mapping:** The system maps complex administrative lifecycles into a flat boolean indicator (`1` for verified active status, `0` for unverified/suspended status).

---

## Module 4: RACI Matrix & Governance Chart

**Legend:** **R** = Responsible | **A** = Accountable | **C** = Consulted | **I** = Informed

| Process / Deliverable Task | Human Resources | IT Support | Operations | Employee |
| :--- | :---: | :---: | :---: | :---: |
| **1. Onboarding:** Define role requirements, workplace specs & hardware needs | C | I | A | R |
| **1. Onboarding:** Provision corporate accounts, identity access & hardware imaging | I | A / R | C | I |
| **1. Onboarding:** Conduct company orientation, policy reviews & benefits enrollment | A / R | I | C | R |
| **2. Daily Ops:** Report day-to-day software bugs, outages or hardware damage | I | C | I | A / R |
| **2. Daily Ops:** Troubleshoot infrastructure failures & fulfill technical requests | I | A / R | C | I |
| **2. Daily Ops:** Manage departmental SOPs & workflows | C | I | A / R | C |
| **3. Governance:** Enforce security protocols, data compliance & breach investigations | C | A / R | C | I |
| **3. Governance:** Handle workplace policy violations, grievances & formal mediation | A / R | I | C | C |
| **3. Governance:** Revoke system access & coordinate asset collection upon exit | C | R | A | I |

* **Escalation Mandates:** **HR** owns policy compliance and mediation; **IT Support** resolves hardware failures and security alerts; **Operations** manages delivery workflows and bottlenecks; **Employee** flags technical limits to IT and functional limits to Operations.

---

## Module 5: Labor Tracking Logic Models (FLSA Alignment)

| Stage / Interval | Technical Telemetry / Trigger | FLSA Legal Status | Operational Impact & Logic |
| :--- | :--- | :--- | :--- |
| **Stage 1: Session Initiation** | User authenticates; JWT/OAuth token issuance; keep-alive packets begin | Presumed *"Suffer or Permit to Work"* (`29 U.S.C. § 203(g)`) | System initializes the continuous workday clock |
| **Stage 2: Persistent Activity** | Active network packets, API calls, and heartbeat tokens within evaluation intervals | Compensable Time (Continuous Workday Rule) | Time is aggregated toward daily/weekly hours; short breaks (`< 20 min`) are included |
| **Stage 3: Exemption Evaluation** | *Production Trigger* evaluates active routing or system interaction flags | Production Exemption Check (`29 C.F.R. § 541.201`) | Distinguishes non-exempt production line metrics from exempt administrative/accommodation tracking |
| **Stage 4: Session Expiration** | Token expires, manual logout, or prolonged idling breaks telemetry sequence | End of Compensable Workday | Terminates active time log and generates FLSA-compliant record for payroll |

---

## Module 6: Standardized Reasonable Accommodation Request Brief

```markdown
### Reasonable Accommodation Request Brief (Employee Submission Template)
* **Employee & Role Info:** Full Name | Employee ID | Job Title | Department/Team | Supervisor | Email/Phone
