# Legislative & Statutory Policy Brief: Fair Labor Standards Act (FLSA) Alignment

**Presence-Based Compensability, Payroll Segregation (`HBEPA-PRES`) & Anti-Fraud Wage Auditing**  
**Document ID:** `LEG-BRIEF-FLSA-v1.0` | **Principal Architect:** Anna Rashae Adamina  
**Zenodo DOI Series:** `10.5281/zenodo.24776986` (`v7.0`) | `10.5281/zenodo.24218019` (`v1.0.1`) | Concept: `24218017`

> **Legislative Scope Notice:** This policy brief analyzes how the proposed **Home-Based Employment Preservation Accommodation (HBEPA)** framework interfaces with federal wage-and-hour statutes (`29 U.S.C. § 201 et seq.`) and state wage-payment laws (`Ind. Code § 22-2-2`, `§ 22-2-5`, `§ 22-2-9`). It provides statutory drafting options for Congress and state legislatures; it does not assert that current federal law automatically requires employers to compensate non-productive presence absent voluntary adoption or statutory enactment.

---

## 1. Core Statutory Problem: The All-or-Nothing Production Trap

Under conventional employment models, an employee managing severe episodic chronic illness, neurodevelopmental task-execution barriers, or lifelong transportation exclusion faces a binary cliff:

* **Full Production Mandate:** Employers typically tie active payroll status to standard output quotas, leaving no structured mechanism to preserve active headcount and employer-sponsored healthcare during stabilization periods.
* **False Certification Risk:** Informal remote arrangements that log non-productive stabilization time on standard production timecards risk misrepresenting task output under federal/state payroll recordkeeping mandates (`29 C.F.R. Part 516`).

---

## 2. HBEPA's Four FLSA Compliance & Wage-Integrity Controls

| Statutory Dimension | Federal / State Reference | HBEPA Architectural Control |
| :--- | :--- | :--- |
| **1. "Suffer or Permit to Work" & Continuous Workday** | `29 U.S.C. § 203(g)` & `29 C.F.R. § 785.11` | Authenticated shift boundaries (`clock_in_utc` to `clock_out_utc`) over encrypted VPN + `NIST SP 800-63 AAL2` MFA define clear, auditable compensable presence intervals (`enterprise_technical_reference_suite.md`, Module 5). |
| **2. Transparent Payroll Classification (`HBEPA-PRES`)** | `29 C.F.R. Part 516` (Recordkeeping) | Every shift is tagged **`HBEPA-PRES`** (*Approved Employment Preservation Accommodation Time*) with `productive_work_certified = FALSE` (`database_schema.sql`), eliminating any false certification of productive work. |
| **3. Minimum Wage, Overtime & Written Terms** | `29 U.S.C. §§ 206–207` & `Ind. Code § 22-2-2` | `Form HBEPA-101` and `Form HBEPA-505` establish written hourly/salaried rates at or above statutory minimums, require written pre-authorization for overtime, and trigger automated `> 40.0 hr/week` audit flags (`weekly_reconciliation.py`). |
| **4. Immutable Audit Trail & Wage Dispute Resolution** | `Ind. Code § 22-2-5` & `§ 22-2-9` | All timestamps are sealed in `immutable_audit_log` (`SHA-256` hash chain + WORM triggers), while discrepancies are resolved transparently via **`Form HBEPA-303`** without punitive wage forfeiture. |

---

## 3. Recommended Legislative & Regulatory Clarifications (`HBEPA Act`, Sec. 6 & Sec. 9)

To eliminate regulatory ambiguity for voluntary employers and 12-month corporate pilot participants (`congressional_law_creation_form.md`), HBEPA proposes three targeted statutory safe harbors:

1. **Codified Presence-Based Accommodation Category:** Explicitly recognize *Approved Employment Preservation Accommodation Time* (`HBEPA-PRES`) as a lawful, voluntary wage-and-hour classification distinct from baseline production labor.
2. **Production Quota Waiver Safe Harbor:** Clarify that waiving metric-driven output quotas during fixed **30-, 60-, or 90-day** HBEPA blocks does not invalidate exempt/non-exempt classification rules (`29 C.F.R. § 541.201`) when documented in writing (`Form HBEPA-101`).
3. **180-Day DOL Study & Pilot Authorization:** Direct the U.S. Department of Labor to evaluate state wage-law preemption, payroll tax-credit offsets (`25%–50%`), and anti-fraud cryptographic audit standards across voluntary corporate pilots.
