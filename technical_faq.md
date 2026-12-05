# HBEPA Technical FAQ: Network Identity & Attendance-Integrity Controls

**Home-Based Employment Preservation Accommodation (HBEPA)**  
**Author:** Anna Rashae Adamina  
**Purpose:** Operational reference for academic, legal, HR, and legislative reviewers  
**Primary Archival DOIs:** `10.5281/zenodo.24777602` | `10.5281/zenodo.24278485`

---

## 1. What is the purpose of the technical security layer?
The HBEPA model proposes that approved participants clock in and out from home through an employer-controlled electronic timekeeping system.

The security layer is designed to establish that **the person recording the attendance event is an authenticated employee using an authorized access method.**

It **does not** establish that the employee performed ordinary job duties.

---

## 2. How would identity be validated?
The proposed system could use standard corporate identity controls such as:

* Employee username/password
* Multifactor authentication (MFA)
* Authenticator applications or security keys
* Employer-managed devices
* Device certificates where appropriate
* Session authentication and expiration

The objective is to associate each clock-in/clock-out event with a verified employee account.

---

## 3. What role does a corporate VPN play?
If the employer requires VPN access, the VPN can provide an additional security and network-control layer.

A successful connection can generate records showing:

> **Employee account → authenticated session → connection time → network access → disconnection time**

The VPN should be treated as a **security and authentication control**, not as proof that work was performed.

---

## 4. What would the timekeeping system record?
An HBEPA timekeeping event could contain:

| Field | Purpose |
| :--- | :--- |
| **Employee ID** | Identifies participant |
| **Date** | Establishes calendar day |
| **Clock-in time** | Establishes start of approved period |
| **Clock-out time** | Establishes end of approved period |
| **Authentication event** | Confirms account access |
| **Accommodation status** | Identifies HBEPA time |
| **Correction history** | Prevents silent alteration |

---

## 5. How could the system detect attendance fraud?
The system could compare independent records across four layers:

```text
Identity Provider (IdP)
          ↓
VPN / Network Authentication
          ↓
Timekeeping System
          ↓
Payroll Record
```

An unexplained mismatch—for example, a timekeeping event without a corresponding authentication event—could generate an **audit flag for human review**.

A flag should not automatically constitute a finding of fraud.

---

## 6. Can VPN logs prove that the employee was physically at home?
**No.**

VPN and identity logs can help establish that an authenticated account connected to the employer's systems. They generally should not be represented as definitive proof of an employee's physical location.

The HBEPA model therefore should not require invasive continuous location surveillance merely to validate attendance.

---

## 7. Can these logs prove that the employee performed work?
**No.**

This distinction is fundamental to HBEPA. The proposed accommodation specifically contemplates periods in which the participant is **relieved of ordinary job-production duties**.

Therefore:
* **Authentication evidence = evidence of authorized attendance/timekeeping.**
* **Authentication evidence ≠ evidence of productive work.**

---

## 8. How would records be protected?
The proposed system should use:

* Access controls
* Multifactor authentication
* Encryption
* Immutable or tamper-evident audit logs
* Role-based administrative access
* Documented retention periods
* Security incident procedures

Medical information should remain segregated from ordinary timekeeping and network records.

---

## 9. What happens when records conflict?
A discrepancy should trigger a documented review. For example:

| Scenario | System Action |
| :--- | :--- |
| **Clock-in exists + VPN session exists** | → Normal validation |
| **Clock-in exists + authentication anomaly** | → Review required |
| **Clock-in exists + no VPN connection (where mandatory)** | → Review required |
| **Timekeeping record corrected** | → Correction retained in audit history |

The system should provide an opportunity to correct legitimate technical errors before an adverse determination is made.

---

## 10. What is the core technical principle?
**HBEPA should use technology to verify attendance integrity—not to manufacture evidence of work that was not performed.**

The purpose of the proposed security architecture is to create a transparent, auditable distinction between **authorized employment-preservation time** and **ordinary productive work**.

---

> **Policy Status:** This is a proposed technical framework for research and legislative review. It is not an existing legal entitlement and would require employment-law, wage-and-hour, privacy, cybersecurity, and disability-rights review before implementation.
