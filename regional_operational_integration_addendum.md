# HBEPA Reference Architecture: Regional Operational Integration Addendum

**Document Type:** Technical Reference / Portfolio Appendix  
**Principal Architect:** Anna Rashae Adamina  
**Target Deployment Region:** Avon and Brownsburg, Indiana  
**Status:** Proposed Policy Framework / Local Vendor Operational Mapping  
**Primary Archival DOIs:** `10.5281/zenodo.24777602` | `10.5281/zenodo.24278485`

---

## 1. Purpose & Local Scope

This addendum establishes the formal operational integration of regional managed service providers and payroll administrators within the Home-Based Employment Preservation Accommodation (HBEPA) validation gate lifecycles. By anchoring specific local partners in and around Avon and Brownsburg, Indiana, this document bridges conceptual architecture with concrete operational workflows, ensuring regional feasibility and localized regulatory compliance.

---

## 2. Local Vendor RACI Mapping

To preserve technical integrity and absolute operational data boundaries, regional third-party partners are formally integrated into the RACI matrix roles across designated implementation checkpoints:

| Lifecycle Phase & Task | Gate 2 Technical Reviewers (IT Support Vendor) | Gate 3 Payroll Processors (Operations Admin) | Internal HR Compliance Director | Internal Network Security Admin |
| :--- | :---: | :---: | :---: | :---: |
| **Execute External Endpoint & Firewall Audits**<br/>*Verification of remote employee VPN compliance.* | **R**<br/>(Net Help 24/7 / Preeminent Technologies) | — | **A** | **C** |
| **Run Weekly Payroll Reconciliation Script**<br/>*Matching automated session logs against FLSA compliance accounts.* | — | **R**<br/>(Reliable Number Management / Certified Payroll Associates) | **A** | **I** |

**RACI Legend:** **R** = Responsible | **A** = Accountable | **C** = Consulted | **I** = Informed

---

## 3. Segmented Operational Mandates

* **Gate 2 Endpoint Verification:** Local managed service providers (such as Net Help 24/7 or Preeminent Technologies) are authorized strictly to perform hardware, operating system security updates, and secure enterprise VPN tunnel persistence audits. They do not possess access to internal identity provider tokens or medical verification metrics.
* **Gate 3 Payroll Integration:** Specialized local payroll administrators (such as Reliable Number Management or Certified Payroll Associates) are bound exclusively to executing the standardized tracking script. Compensation processing is tied strictly to the transparent labor classification code: *Approved Employment Preservation Accommodation Time* to maintain standard FLSA alignment.
