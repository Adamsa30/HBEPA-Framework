## HBEPA Architecture & Data Flows

```text
[ PARTICIPANT ] (Employee Home Environment)
      |
      | 1. Initiate Connection (mTLS 1.3)
      v
+-------------------------------------------------------------+

|             SECURITY GATEWAY / ENTERPRISE EDGE              |
|                                                             |
|  +-----------------------+       +-----------------------+  |
|  | Enterprise Secure     | ----> | Identity              |  |
|  | VPN Tunnel (AES)      |  2.   | Provider (IdP)        |  |
|  +-----------------------+  MFA  +-----------------------+  |
+------------|---------------------------------|--------------+

             | 3. Log Persistence              | 3. Log Auth
             v                                 v
+-------------------------------------------------------------+

|               CENTRAL ARCHITECTURE & LOGGING                |
|                                                             |
|  +-------------------------------------------------------+  |
|  | Immutable SIEM Audit Trail (WORM Storage)             |  |
|  +-------------------------------------------------------+  |
|                         ^                                   |
|                         | 4. Sync Telemetry                 |
|                         |    (Mismatches Trigger Flag)      |
|                         v                                   |
|  +-------------------------------------------------------+  |
|  | HBEPA Custom Timekeeping Middleware                   |  |
|  +-------------------------------------------------------+  |
+-----------------------------|-------------------------------+
                              |
                              | 5. Transmit Present-Hours
                              |    (Accommodation Code Only)
                              v
+-------------------------------------------------------------+

|               CORE ENTERPRISE BUSINESS UNITS                |
|                                                             |
|  +-----------------------+       +-----------------------+  |
|  | Core HRIS Platform    |       | Corporate Payroll     |  |
|  | (Status Management)   |       | Department            |  |
|  +-----------------------+       +-----------------------+  |
+-----------------------------^-------------------------------+
                              |
                              | 7. Query Eligibility
                              v
+-------------------------------------------------------------+

|               CLINICAL & COMPLIANCE BOUNDARY                |
|                                                             |
|  +-------------------------------------------------------+  |
|  | Secure Messaging Broker                               |  |
|  | (Strict Outbound Payload: BINARY STRING ONLY)         |  |
|  +-------------------------------------------------------+  |
|                         ^                                   |
|                         | 6. Verify Status                  |
|                         |    ('Eligible' / 'Denied')        |
|                         v                                   |
|  +-------------------------------------------------------+  |
|  | Isolated Occupational Health Liaison Database         |  |
|  | (PHI / Functional Medical Diagnostics Rest)           |  |
|  +-------------------------------------------------------+  |
+-------------------------------------------------------------+
```

### Step-by-Step System Interface Operations

1. **Secure Edge Ingress:** The participant initiates a session using mutual TLS (`mTLS 1.3`) to establish a network pathway into the enterprise.
2. **NIST AAL2 Identity Challenges:** The request passes directly to the Identity Provider (`IdP`). The employee completes a multi-factor authentication check using cryptographic hardware keys or software authenticator tokens.
3. **Session Persistence Mapping:** Upon validation, the Enterprise Secure VPN Tunnel and IdP stream session and authentication logs to the Immutable SIEM Audit Trail (`WORM Storage`).
4. **Telemetry Reconciliation:** The HBEPA Custom Timekeeping Middleware continuously reconciles active session telemetry against the SIEM audit trail, automatically flagging any mismatches.
5. **Segregated Timekeeping Transmission:** Verified present-hours are transmitted to the Core HRIS Platform and Corporate Payroll Department tagged exclusively with an `Accommodation Code Only`, preventing misclassification as conventional production output.
6. **Isolated Clinical Verification:** Protected Health Information (`PHI`) and functional medical diagnostics remain isolated within the Occupational Health Liaison Database, resolving strictly to an `'Eligible'` or `'Denied'` status.
7. **Zero-PHI Eligibility Query:** When HRIS queries participant eligibility, the Secure Messaging Broker enforces a strict outbound boundary, returning only the binary string payload without exposing clinical records.
