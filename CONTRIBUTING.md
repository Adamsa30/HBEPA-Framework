# Contributing to the HBEPA Framework

Thank you for your interest in contributing to the **Home-Based Employment Preservation Accommodation (HBEPA)** Policy Framework & Technical Reference Architecture. This repository serves as an open-source reference library for academic law clinics, HR innovation labs, cybersecurity engineers, disability-rights researchers, and legislative drafters.

---

## 1. Core Architectural Guardrails (Mandatory)

All proposed edits, pull requests, technical prototypes, or statutory commentaries must strictly preserve HBEPA's four non-negotiable structural safeguards:

1. **Strict Medical Segregation (Gate 1):** Clinical records, diagnostic histories, and driver-education verification transcripts must remain isolated within Occupational Health environments. Contributions may never route raw medical data to HR managers, supervisors, or payroll engines—only binary status tags (`Eligible`, `Additional Information Required`, or `Not Eligible`).
2. **Absolute Reporting Integrity (Gate 3):** HBEPA strictly prohibits falsifying productivity metrics or claiming unearned work output. Presence-based shifts must always be logged transparently under *Approved Employment Preservation Accommodation Time* (`HBEPA-PRES`).
3. **Anti-Surveillance Limitation:** Session verification relies strictly on server-level cryptographic authentication (`IdP`, `MFA` / `FIDO2`, and `VPN` tunnel persistence). Contributions introducing continuous webcam capture, keystroke logging, or GPS geolocation tracking will not be accepted.
4. **Non-Termination Guardrail:** Expiration of a 30-, 60-, or 90-day block or a technical session mismatch may never trigger automatic employment termination without a documented, human-led interactive review.

---

## 2. Privacy & Personal Data Protection

* **Zero Real PII or PHI:** Never commit real personal names (outside public archival attribution), street addresses, government identification numbers, phone numbers, or live medical records to this public repository.
* **Anonymized Test Fixtures:** All code tests, form examples, and workflow simulations must use synthetic identifiers (e.g., `EMP-2026-0042` or `[Participant Full Name]`).

---

## 3. High-Value Contribution Areas

We welcome structured feedback and pull requests across the following domains:

* **Comparative Legal & Statutory Analysis:** Annotations evaluating ADA Title I, FLSA compensable-time safe harbors, state wage-and-hour preemption, UK Equality Act 2010, or European *maintien dans l'emploi* frameworks.
* **Cryptographic & IAM Reference Code:** Enhancements, unit tests, or OpenID Connect (`OIDC`) / `NIST SP 800-63` schema validations for `hbepa_gate_orchestrator.py` and `hbepa_validation_gate.py`.
* **Corporate Pilot & Fiscal Modeling:** Empirical evaluation templates, HR sandbox protocols, and payroll tax-credit modeling.
* **Bilingual Parity:** Ensuring terminology stays aligned between [`Adamsa30/HBEPA-Framework`](https://github.com) (English) and [`Adamsa30/HBEPA-Cadre-Francais`](https://github.com) (French).

---

## 4. How to Submit a Contribution

1. **Open an Issue First:** For substantial policy revisions, statutory riders, or architectural changes, open a GitHub Issue describing the legal, clinical, or technical rationale.
2. **Fork & Branch:** Fork the repository and create a descriptive branch (e.g., `docs/state-wage-rider` or `feat/orchestrator-unit-tests`).
3. **Verify Formatting & Tests:** Keep Markdown documentation scannable and verify that any Python changes run cleanly without external dependencies outside the Python standard library.
4. **Submit a Pull Request:** Reference the relevant specification or form ID (`HBEPA-101` through `HBEPA-606`, `GOV-01`, `TRN-01`, `SEC-01`, `EQP-01`, or `LEG-01`) and confirm compliance with the four Core Architectural Guardrails.

---

## 5. Attribution & Licensing

* **Principal Architect:** Anna Rashae Adamina
* **Zenodo Archival Series:** `10.5281/zenodo.24776986` (`v7.0`) | `10.5281/zenodo.24218019` (`v1.0.1`) | Concept: `24218017`
* **License:** Contributions are shared under the repository's open-access research terms (`CC-BY-4.0 International` for policy texts) to support transparent academic, legal, and legislative evaluation.
