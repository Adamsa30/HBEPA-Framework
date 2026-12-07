# HBEPA Emergency Recovery, Business Continuity & Non-Punitive Incident Playbook

**Technical Continuity Runbook for VPN/IdP Outages, Hardware Failures, Clinical Vault Isolation & Participant Protection**  
**Principal Architect:** Anna Rashae Adamina  
**Zenodo DOI Series:** `10.5281/zenodo.24776986` (`v7.0`) | `10.5281/zenodo.24218019` (`v1.0.1`) | Concept: `24218017`

> **Core Continuity & Non-Punitive Mandate:** System outages, residential power/ISP disruptions, lost MFA hardware tokens, or emergency medical hospitalizations **shall never trigger an automatic classification of fraud, wage forfeiture, or employment termination**. All recovery procedures preserve historical `HBEPA-PRES` payroll records intact and maintain strict Gate 1 clinical isolation.

---

## 1. Incident Severity & Continuity Response Matrix

| Incident Scenario | Target RTO | Immediate Containment & Participant Protection | Recovery & Audit Instrument |
| :--- | :---: | :--- | :--- |
| **Tier 1: Enterprise VPN Gateway or IdP / MFA Outage** | `< 2 Hours` | Switch participant workstations to secondary corporate VPN concentrator; place affected shift window in **Administrative Hold (`HBEPA-PRES` Preserved)** so participants are not penalized for infrastructure downtime. | Log outage window in **`Form HBEPA-SEC-01`**; reconcile affected punches via **`Form HBEPA-303`**. |
| **Tier 2: Residential ISP / Power Loss or Endpoint Failure** | `< 24 Hours` | Participant notifies HR Compliance / IT Helpdesk via verified out-of-band phone/SMS; ship pre-configured replacement laptop or `FIDO2` hardware key with prepaid doorstep courier pickup (zero travel required). | Issue replacement hardware via **`Form HBEPA-EQP-01`**; log missed punches via **`Form HBEPA-303`**. |
| **Tier 3: Suspected Credential Compromise or Session Anomaly** | `< 1 Hour` | Revoke active OIDC/VPN session tokens immediately while keeping underlying HBEPA accommodation status active; lock historical timecards in read-only WORM preservation mode. | Execute 6-step containment protocol on **`Form HBEPA-SEC-01`**; rotate `FIDO2` / MFA credentials. |
| **Tier 4: Acute Clinical Relapse or Hospitalization During Active Block** | Immediate | Pause daily clock-in expectations without adverse attendance points; route all clinical updates exclusively to the isolated **Occupational Health Liaison** vault. | Initiate supportive interactive review under **`Form HBEPA-202`** and minimum-necessary recertification via **`Form HBEPA-404`**. |
| **Tier 5: Suspected Data-Boundary or Privacy Breach** | `< 1 Hour` | Sever unauthorized API/database pipe immediately; quarantine affected logs; preserve forensic WORM audit trail and notify Occupational Health & Legal Compliance. | Trigger statutory breach response (`Ind. Code § 24-4.9` / `HIPAA` / `GDPR`) and participant grievance rights (**`Form HBEPA-606`**). |

---

## 2. Step-by-Step Continuity & Recovery Procedures

### A. Out-of-Band Attendance Verification During Infrastructure Outages
When the primary corporate VPN or timekeeping portal is unavailable due to enterprise maintenance or regional ISP outages:
1. **Do Not Alter Historical Logs:** Administrators are strictly prohibited from deleting or silently overwriting partial clock-in records.
2. **Out-of-Band Check-In:** Participant records shift start and end times via verified IT Helpdesk ticket, SMS/phone check-in, or offline timestamped log.
3. **Immutable Payroll Reconciliation:** Once connectivity is restored, HR Compliance and Network Security corroborate the outage window and append an auditable adjustment under **`Form HBEPA-303`** so `HBEPA-PRES` compensation disburses on schedule.

### B. Zero-Travel Hardware & MFA Token Replacement (`Form HBEPA-EQP-01`)
Because HBEPA participants may experience severe mobility or transportation barriers:
* **No In-Person Depot Visits:** Participants must never be required to drive or travel to an office or shipping drop-off location to swap broken hardware.
* **Doorstep Courier Exchange:** IT Asset Management dispatches a pre-imaged endpoint or replacement `FIDO2` security key directly to the participant's verified residence with a prepaid return shipping box and scheduled doorstep carrier pickup.

### C. Clinical Vault Isolation & Recertification Grace Period (`TOM-2026-v1.5`)
* **Air-Gapped Disaster Recovery:** Backup snapshots of the **Isolated Occupational Health Liaison Database** must remain encrypted at rest in a dedicated clinical vault—never co-mingled with general HRIS or IT infrastructure backups.
* **14-Day Administrative Grace Window:** If a `T-14 Days` automated recertification loop encounters a clinical scheduling delay or emergency hospitalization, the system maintains active network persistence and payroll continuity for a **14-day grace period** while awaiting updated minimum-information verification (`Form HBEPA-404`).

---

## 3. Mandatory Non-Termination & Due-Process Hold

During any active emergency recovery, technical investigation, or medical relapse review:
1. **Automatic Termination Blocked:** HRIS and Payroll systems enforce a hard programmatic lock preventing automated separation.
2. **Read-Only Audit Transparency:** Participants retain the right to inspect read-only copies of all timekeeping, VPN, and incident logs relied upon during review.
3. **Independent Appeal Guarantee (`Form HBEPA-606`):** Any disputed recovery determination may be appealed within **15 business days** to an independent review officer without retaliation.
