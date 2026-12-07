# HBEPA Secure Portal & Out-of-Band Notification Templates

**Privacy-Preserving Participant Alerts, `T-14 Days` Recertification Prompts & Non-Punitive Anomaly Notices**  
**Document ID:** `NOTIF-PORTAL-v1.0` | **Principal Architect:** Anna Rashae Adamina  
**Zenodo DOI Series:** `10.5281/zenodo.24776986` (`v7.0`) | `10.5281/zenodo.24218019` (`v1.0.1`) | Concept: `24218017`

> **Notification Privacy & Anti-Coercion Mandate:** External email and SMS alerts act solely as neutral pointers inviting the recipient to authenticate into the encrypted **HBEPA Participant Portal** (`NIST SP 800-63 AAL2`). **Notifications shall never contain clinical diagnoses, medical terminology, supervisor pressure, or threats of automatic termination.**

---

## 1. Automated Notification Trigger Matrix

| Trigger Event | Source System | Recipient(s) | Delivery Channel | Privacy & Tone Guardrail |
| :--- | :--- | :--- | :--- | :--- |
| **1. Gate 2 Block Activation (`Form HBEPA-101`)** | Core HRIS (`VLAN-20`) | Participant | Encrypted Portal + Neutral Email | Confirms start date, shift window, IANA time zone, `HBEPA-PRES` pay code, and `FIDO2` kit tracking; zero clinical details. |
| **2. `T-14 Days` Recertification Reminder (`TOM-2026-v1.5`)** | Status Sync Daemon (`Gate 4`) | Participant + OHL Vault (`VLAN-40`) | Encrypted Portal Prompt | Invites participant to upload updated telehealth/clinician form (`Form HBEPA-404`) inside `VLAN-40` before block boundary. |
| **3. `14-Day Grace Window` Activation** | `database_cleanup_cron.py` | Participant + HR Compliance | Encrypted Portal Notice | Confirms network persistence and **`HBEPA-PRES` payroll remain 100% active** during the 14-day administrative grace window. |
| **4. Session Mismatch or Outage Hold (`Form HBEPA-SEC-01`)** | Timekeeping Middleware (`Gate 3`) | Participant + HR Compliance | Encrypted Portal + Out-of-Band SMS | Supportive notice confirming shift is held under **Administrative Hold (`HBEPA-PRES` Preserved)** for `Form HBEPA-303` reconciliation. |
| **5. 30 / 60 / 90-Day Interactive Review (`Form HBEPA-202`)** | HR Compliance (`Gate 2`) | Participant | Encrypted Portal Calendar | Schedules human-led interactive dialogue and includes written notice of 15-business-day appeal rights (`Form HBEPA-606`). |

---

## 2. Standardized Participant Portal Message Templates

### Template A: `T-14 Days` Recertification Boundary Notice (`TOM-2026-v1.5`)
> **Subject:** Action Optional: Upcoming 14-Day Accommodation Block Checkpoint  
> **Portal Message:** Your current Home-Based Employment Preservation Accommodation (`HBEPA`) evaluation block reaches its scheduled checkpoint in **14 days** (`[MM/DD/YYYY]`). If you plan to continue your accommodation block, please submit an updated minimum-information clinician or telehealth certification (`Form HBEPA-404`) directly through your encrypted **Occupational Health Vault** portal. Your employment status, benefits, and `HBEPA-PRES` payroll remain fully protected throughout this review.

### Template B: `14-Day Administrative Grace Window` Confirmation
> **Subject:** Continuity Update: 14-Day Administrative Grace Window Active  
> **Portal Message:** Your evaluation block has entered a **14-day administrative grace window** through `[MM/DD/YYYY]` while updated verification (`Form HBEPA-404`) is pending. **Your remote network access and `HBEPA-PRES` payroll continuity remain active without interruption.** Please upload your telehealth verification inside the Occupational Health portal at your earliest convenience, or contact HR Compliance to schedule an interactive review (`Form HBEPA-202`).

### Template C: Non-Punitive Technical Session Mismatch Notice (`Form HBEPA-303` / `SEC-01`)
> **Subject:** Timekeeping Check-In: Shift Placed in Protective Administrative Hold  
> **Portal Message:** Our system detected an incomplete or disconnected VPN/MFA session on `[MM/DD/YYYY]`. **No adverse action has been taken, and your `HBEPA-PRES` compensation is protected.** If you experienced an internet outage, power interruption, or hardware issue, please confirm your shift start and end times via `Form HBEPA-303` so Corporate Payroll can reconcile your hours on schedule.
