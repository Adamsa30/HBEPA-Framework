# Technical Operations Specification — Employment Preservation Accommodation

**Proposal:** Home-Based Employment Preservation Accommodation (HBEPA)  
**Author:** Anna Rashae Adamina  
**Status:** Proposed policy framework for legal, disability-rights, HR, and legislative review  
**Primary Archival DOIs:** `10.5281/zenodo.24777602` | `10.5281/zenodo.24278485`

---

## 1. Purpose

This specification establishes the proposed operational controls for a Home-Based Employment Preservation Accommodation in which an approved employee may remain employed, perform the approved work schedule from home, clock in and out electronically, and be relieved of ordinary job-production duties for the duration of the approved accommodation.

The system is divided into three principal validation gates:
1. **Network Security Gate**
2. **Wage-and-Hour Tracking Gate**
3. **Medical Validation Gate**

These gates are intended to protect employees, employers, payroll systems, medical information, and the integrity of the proposed program.

---

## 2. Network Security Gate

### 2.1 Purpose
The Network Security Gate verifies that timekeeping and accommodation-management activity originates from an authorized employee and authorized device or authentication method. The security system must verify identity without requiring the employee to disclose unnecessary medical information.

### 2.2 Authentication
An employee must authenticate before accessing the accommodation timekeeping system. Acceptable authentication methods may include:
* Username and password;
* Multifactor authentication;
* Authenticator application;
* Hardware security key;
* Approved biometric authentication; or
* Another employer-approved authentication mechanism.

Multifactor authentication should be required whenever technically feasible.

### 2.3 Device Security
An employer may require reasonable technical safeguards, including:
* Current operating-system security updates;
* Supported browser versions;
* Endpoint security software;
* Encrypted communications;
* Screen-lock protection;
* Malware protection; and
* Automatic session expiration.

The employee should not be required to purchase specialized equipment unless the applicable policy provides an appropriate mechanism for supplying or reimbursing it.

### 2.4 Timekeeping Authentication
When beginning an approved accommodation period, the employee would:
1. Authenticate;
2. Select **Clock In**;
3. Receive a timestamp;
4. Receive confirmation that the clock-in was recorded; and
5. Retain access to the employee's timekeeping record.

At the end of the approved period, the employee would select **Clock Out** and receive a corresponding timestamp. The system must prevent an employee from silently modifying historical timestamps.

### 2.5 Audit Logging
The system should maintain an immutable audit record containing, as appropriate:
* Employee identifier;
* Date;
* Clock-in timestamp;
* Clock-out timestamp;
* Authentication event;
* Timekeeping corrections;
* Administrator changes;
* Approval status; and
* System-generated security events.

Audit records should be retained according to applicable employment, payroll, privacy, and records-retention requirements.

### 2.6 Security Incident Procedure
If unauthorized access is detected:
1. The account may be temporarily suspended.
2. The employee should be notified when appropriate.
3. Security personnel should investigate the event.
4. Payroll records should be preserved.
5. No accommodation determination should automatically be made solely because of a cybersecurity incident.
6. Corrective action should be documented.

---

## 3. Wage-and-Hour Tracking Gate

### 3.1 Purpose
The Wage-and-Hour Gate separates time employed and compensation eligibility from ordinary job-production activity. Because the proposed model specifically contemplates periods in which no ordinary job duties are assigned, the compensation structure must be expressly established rather than assuming that ordinary wage-and-hour rules automatically authorize payment for nonproductive time.

### 3.2 Approved Schedule
Each approved employee must have a written schedule identifying:
* Approved start time;
* Approved end time;
* Approved workdays;
* Applicable time zone;
* Meal periods, if applicable;
* Rest periods, if applicable;
* Overtime rules, if applicable; and
* The effective dates of the accommodation.

### 3.3 Clock-In Record
A valid clock-in creates a timekeeping event containing:
```text
Employee ID + Date + Start Time + Accommodation Status
```
The system should not treat a clock-in as proof that ordinary job duties were performed. Instead, it establishes that the employee entered the approved accommodation period.

### 3.4 Clock-Out Record
A valid clock-out creates:
```text
Employee ID + Date + End Time + Accommodation Status
```
The system calculates the scheduled interval according to the employer's approved compensation rules.

### 3.5 No False Work Certification
The employee must not be required to certify that ordinary job duties were completed when the approved accommodation specifically relieves the employee from those duties. The timekeeping system should therefore distinguish between:
* Time present under the accommodation;
* Productive work performed;
* Approved nonproductive accommodation time;
* Meal/rest periods; and
* Unapproved absence.

### 3.6 Payroll Integration
The accommodation system should transmit only the information necessary for payroll processing. A payroll record might contain:

| Field | Purpose |
| :--- | :--- |
| **Employee ID** | Identifies employee |
| **Pay period** | Establishes payroll period |
| **Approved hours** | Calculates compensation |
| **Accommodation code** | Identifies approved status |
| **Overtime status** | Applies applicable wage rules |
| **Corrections** | Documents authorized adjustments |

Medical records must not be transmitted to payroll merely to explain the accommodation.

### 3.7 Timekeeping Corrections
If an employee forgets to clock in or out:
1. The employee submits a correction request.
2. The system records the original missing event.
3. The employee provides the actual time to the best of their knowledge.
4. An authorized administrator reviews the correction where required.
5. The final correction is permanently logged.

Administrators must not silently overwrite historical records.

### 3.8 Overtime
The system must automatically flag hours that could create overtime obligations. An employer may not use the accommodation classification as a mechanism for avoiding otherwise applicable wage-and-hour requirements. Any overtime policy must be reviewed under applicable federal and state law before implementation.

### 3.9 Payroll Dispute
If an employee disputes compensation:
1. The employee receives access to their relevant timekeeping records.
2. Payroll reviews the disputed period.
3. Corrections are documented.
4. The employee receives the applicable explanation.
5. Any legally required wage correction is processed promptly.

---

## 4. Medical Validation Gate

### 4.1 Purpose
The Medical Validation Gate determines whether an individual satisfies the medical/disability-related eligibility requirements established by the governing policy. The gate must not become a mechanism for collecting unlimited medical records.

### 4.2 Minimum-Information Principle
Only information reasonably necessary to determine eligibility should be requested. The system should distinguish between:

* **Required determination information:**
  * Existence of a qualifying condition or disability, where applicable;
  * Functional limitations relevant to the requested accommodation;
  * Expected duration;
  * Relevant restrictions; and
  * Professional certification when required.
* **Information that generally should not be required:**
  * Unrelated medical history;
  * Unrelated diagnoses;
  * Complete medical charts;
  * Unrelated treatment records;
  * Family medical history; or
  * Detailed clinical information unnecessary to the accommodation decision.

### 4.3 Independent Review
Medical documentation should be reviewed by an authorized occupational-health professional, disability-accommodation specialist, or other legally qualified reviewer rather than by ordinary payroll personnel.

The reviewer should issue a limited determination:
* `Eligible`
* `Additional Information Required`
* `Not Eligible`

The reviewer should provide only the information necessary for the accommodation decision to the employer's accommodation administrator.

### 4.4 Employee Privacy
