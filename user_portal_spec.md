# HBEPA Participant Portal UI/UX & Accessibility Specification

**WCAG 2.2 AA Accessible Interface, Direct `VLAN-40` Clinical Upload Bridge & Transparent Audit Access**  
**Document ID:** `UI-SPEC-USER-v1.0` | **Principal Architect:** Anna Rashae Adamina  
**Zenodo DOI Series:** `10.5281/zenodo.24776986` (`v7.0`) | `10.5281/zenodo.24218019` (`v1.0.1`) | Concept: `24218017`

> **Participant Dignity & Accessibility Mandate:** The HBEPA Participant Portal is engineered for individuals navigating chronic episodic fatigue, neurological/visual sensitivity, or neurodevelopmental task barriers. The interface conforms to **`WCAG 2.2 Level AA`**, avoids punitive countdown timers or quota scorecards, routes clinical uploads (`Form HBEPA-404`) directly into the isolated **`VLAN-40` Clinical Vault** (bypassing HR and supervisors completely), and provides one-click access to **`Form HBEPA-303`** timekeeping reconciliation and **`Form HBEPA-606`** due-process appeals.

---

## 1. Participant Portal Core Views & Privacy Routing

| Portal View / Module | User Capabilities | Network & Privacy Boundary |
| :--- | :--- | :--- |
| **1. Hardware MFA Login (`NIST SP 800-63 AAL2/AAL3`)** | Single-tap login via `FIDO2 / WebAuthn` security key or FIPS 140-3 OATH token inside the `AES-256-GCM` VPN tunnel. | Terminates at `VLAN-10` IdP; confirms `Camera/Mic/GPS Disabled` badge on screen. |
| **2. Daily Shift Check-In & Presence Card** | Displays written shift schedule (`approved_start_time` – `approved_end_time`), IANA time zone, and simple **Start Shift / End Shift** buttons under **`HBEPA-PRES`**. | Writes strictly presence timestamps (`productive_work_certified = FALSE`) to `VLAN-20` middleware; zero webcam or keystroke tracking. |
| **3. Direct Clinical Vault Uploader (`Form HBEPA-404`)** | Encrypted upload dropzone for clinician certifications, telehealth recertifications, and secondary-school driver-education transcripts. | Posts **directly** to `POST /v1/clinical/evaluations` inside **`VLAN-40`** (`hbepa_clinical_vault`); zero local browser caching; HR/managers have zero access. |
| **4. Protective Hold & Discrepancy Helper (`Form HBEPA-303`)** | Displays any shift placed in **Administrative Hold (`HBEPA-PRES` Preserved)** after an ISP/power drop and lets the participant submit out-of-band shift times. | Appends auditable adjustment to `SHA-256` WORM log without attendance penalties. |
| **5. Read-Only Audit Inspector & Appeal Desk (`Form HBEPA-606`)** | Lets the participant download read-only copies of their timekeeping/VPN audit logs and file a 15-business-day independent appeal. | Enforces due-process transparency and anti-retaliation protections (`Form HBEPA-202`). |

---

## 2. Accessibility & Low-Cognitive-Load Design Standards (`WCAG 2.2 AA`)

* **Sensory & Cognitive Comfort:** High-contrast dark/light mode toggle (`>= 4.5:1` contrast ratio), reduced-motion defaults (`prefers-reduced-motion`), plain-language status labels (`"Protected — Payroll Active"`), and full screen-reader (`ARIA`) + keyboard-only navigation.
* **No Stress-Inducing Timers or Quotas:** Session token renewals occur silently over `mTLS 1.3` without jarring pop-up alarms, and the portal displays **zero** task-output quotas or comparative productivity charts.
