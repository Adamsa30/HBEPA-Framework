# Working Paper & Technical Policy Brief: Home-Based Employment Preservation Accommodation (HBEPA)

**A Proposed Policy Framework and Technical Reference Architecture for Inclusive Workforce Retention**  
**Author:** Anna Rashae Adamina | **Version:** `1.0.1` (Clean Policy Edition)  
**Publication Date:** November 14, 2026 | **License:** CC-BY-4.0 International  
**Zenodo DOI:** [`10.5281/zenodo.24218019`](https://zenodo.org/records/24278485) | **Repository:** [https://github.com/Adamsa30/HBEPA-Framework](https://github.com/Adamsa30/HBEPA-Framework)

> **Scope & Legal Disclaimer:** This document presents an independent public policy proposal and open-source technical reference specification for academic, legal, HR innovation, and legislative evaluation. It does not constitute legal advice or assert an existing statutory entitlement under the Americans with Disabilities Act (ADA) or the Fair Labor Standards Act (FLSA).

---

## 1. Executive Summary & Policy Rationale

Traditional workplace accommodation frameworks generally require employees with disabilities to perform all essential production duties at standard output metrics. When individuals experience severe, fluctuating chronic health conditions, neurodevelopmental task-execution barriers, or systemic transportation obstacles (such as the inability to drive or lack of accessible transit), conventional employment structures frequently result in forced separation, loss of employer-sponsored healthcare, and long-term economic exclusion.

The **Home-Based Employment Preservation Accommodation (HBEPA)** proposes a voluntary, auditable workforce-retention model that decouples active employment continuity from immediate task production. Rather than defaulting to termination or prolonged detachment from the labor market, participating organizations maintain an eligible employee's active headcount status, professional identity, and benefit continuity through verified remote network presence during structured stabilization blocks.

---

## 2. Three-Gate Operational Control Architecture

To address employer compliance, wage-and-hour auditing, and employee medical privacy, the HBEPA reference architecture enforces three decoupled validation gates:

* **GATE 1 — Medical Validation & Operational Data Firewall:** Clinical documentation is reviewed exclusively by an independent **Occupational Health Liaison (OHL)** under a strict minimum-information standard. Sensitive diagnoses and medical records remain isolated behind a logical data firewall. Human Resources and Payroll systems receive only binary operational routing tags (`Eligible`, `Additional Information Required`, or `Not Eligible`), preventing unauthorized clinical disclosure.
* **GATE 2 — Cryptographic Network Security Gate:** Remote attendance integrity is verified through enterprise Virtual Private Network (VPN) tunnels and Multi-Factor Authentication (MFA) tokens configured to **NIST SP 800-63 (AAL2)** standards. Session start, heartbeat, and termination events generate immutable audit logs without relying on invasive continuous webcam monitoring, keystroke logging, or GPS location tracking.
* **GATE 3 — Transparent Wage-and-Hour Tracking Gate:** Authenticated remote shifts are recorded in enterprise timekeeping systems under a dedicated payroll classification: *Approved Employment Preservation Accommodation Time*. Separating presence-based shifts from standard production timecards ensures transparent Fair Labor Standards Act (FLSA) auditability and guarantees employees never falsely certify task completion.

---

## 3. Governance Lifecycle & RACI Accountability

HBEPA operates in structured **30-, 60-, or 90-day evaluation blocks**. Expiration of an accommodation block does not trigger automatic termination; instead, it initiates a mandatory interactive review to assess whether the employee can transition back to modified duties, extend the preservation block, or explore alternative accommodations.

| Lifecycle Phase | Employee | Occupational Health (OHL) | IT / Security | HR / Payroll |
| :--- | :--- | :--- | :--- | :--- |
| **1. Intake & Request** | **R** — Submits request & clinical records | **A / C** — Reviews eligibility criteria | **I** — Notified upon approval | **C** — Logs formal request |
| **2. Gate Validation** | **C** — Completes MFA enrollment | **R / A** — Issues binary status tag | **R** — Provisions VPN & AAL2 tokens | **I** — Receives binary status only |
| **3. Active Presence** | **R** — Authenticates scheduled shifts | **I** — Monitors block timeline | **R / A** — Maintains immutable logs | **R** — Processes dedicated timecards |
| **4. 30/60/90 Review** | **R** — Participates in interactive review | **C** — Updates clinical guidance | **C** — Provides session audit summary | **A / R** — Documents block outcome |

**Legend:** **R** = Responsible | **A** = Accountable | **C** = Consulted | **I** = Informed

---

## 4. Research & Legislative Evaluation Questions

To support interdisciplinary review by legal clinics, labor economists, and workforce policymakers, the HBEPA repository invites formal analysis across four open research domains:

* **Statutory Wage-and-Hour Alignment:** How state and federal labor agencies can codify presence-based accommodation shifts under FLSA compensable-time rules without creating regulatory ambiguity for voluntary employers.
* **Tax Credit & Pilot Incentive Modeling:** Evaluating targeted corporate tax offsets or workforce retention grants to underwrite 30- to 90-day HBEPA pilot blocks for small and mid-sized enterprises.
* **Transportation Barrier Metrics:** Assessing objective indicators of systemic commuting exclusion—including lack of driver licensure, absence of driver education history, and paratransit gaps—as supplementary eligibility factors.
* **Anti-Fraud & Audit Safeguards:** Balancing cryptographic session verification (MFA/VPN heartbeats) with strict employee dignity and privacy protections.

---

### Recommended Citation (APA 7th Edition)
> Adamina, A. R. (2026). *Home-Based Employment Preservation Accommodation (HBEPA): A Proposed Policy Framework and Technical Reference Architecture* (Version 1.0.1). Zenodo. https://doi.org

**Open-Source Technical Artifacts (Python Validation Daemons, Schematics & Manuals):**  
Available at [https://github.com/Adamsa30/HBEPA-Framework](https://github.com/Adamsa30/HBEPA-Framework)
