# HBEPA Sandbox & Enterprise Pilot Deployment Guide

**Technical Runbook for Running the HBEPA Reference Prototypes and Configuring Isolated Pilot Environments**  
**Principal Architect:** Anna Rashae Adamina  
**Zenodo DOI Series:** `10.5281/zenodo.24776986` (`v7.0`) | `10.5281/zenodo.24218019` (`v1.0.1`) | Concept: `24218017`

> **Deployment Scope & Compliance Notice:** This guide documents how to run the open-source Python reference prototypes locally and how enterprise IT/HR laboratories should configure isolated sandbox infrastructure for a 12-month HBEPA pilot. It models a proposed voluntary workforce-retention framework and requires formal legal, wage-and-hour, and cybersecurity review prior to live organizational use.

---

## 1. Local Reference Prototype Execution (Zero External Dependencies)

Both reference Python implementations (`hbepa_gate_orchestrator.py` and `hbepa_validation_gate.py`) rely exclusively on the **Python 3.9+ standard library** (`dataclasses`, `datetime`, `enum`, `hashlib`, `json`, `typing`, `uuid`)—requiring zero third-party packages.

### Quick Start Commands
```bash
# 1. Clone the repository
git clone https://github.com
cd HBEPA-Framework

# 2. Run the lightweight Gate 2 / Gate 3 VPN & timecard prototype
python3 hbepa_validation_gate.py

# 3. Run the full 4-Gate Orchestrator with SHA-256 hash-chained audit verification
python3 hbepa_gate_orchestrator.py
```

### Expected Output (`hbepa_gate_orchestrator.py`)
* **`[Gate 1]`** Issues binary eligibility string (`Eligible`) while keeping `ClinicalSubmission` records isolated.
* **`[Gate 2]`** Activates a fixed 90-day accommodation block (`Authorized`) with ordinary production duties waived.
* **`[Gate 3]`** Establishes an MFA-verified VPN session token and logs an `8.0`-hour shift under *Approved Employment Preservation Accommodation Time*.
* **`[Gate 4]`** Outputs a medical-blind JSON payroll packet (`productive_work_certified: false`).
* **`[Audit]`** Confirms `Chain Integrity Verified: True` across all cryptographically linked audit events.

---

## 2. Enterprise Sandbox Infrastructure Prerequisites

When deploying an HBEPA pilot environment (`TOM-2026-v1.5`), infrastructure architects must enforce strict logical and network segmentation across four zones:

| Architectural Zone | Required Technical Controls | Prohibited Configurations |
| :--- | :--- | :--- |
| **Zone 1: Edge & Identity (`Gate 2 / Gate 3`)** | Enterprise VPN gateway (`AES-256-GCM`, `mTLS 1.3`) integrated with SAML 2.0 / OIDC Identity Provider (`NIST SP 800-63 AAL2` MFA / `FIDO2` hardware keys) | Continuous webcam capture, keystroke-quota loggers, or GPS/Wi-Fi geolocation tracking |
| **Zone 2: Central Telemetry & SIEM** | Immutable append-only logging (`WORM` storage) with `T-14 Days` cron recertification daemon (`Status Sync Daemon`) | Silent overwriting or deletion of historical clock-in/clock-out timestamps |
| **Zone 3: Core HRIS & Payroll** | Dedicated timecard pay code **`HBEPA-PRES`** (*Approved Employment Preservation Accommodation Time*) receiving verified hours only | Any database join or API endpoint exposing clinical diagnostics or `Form HBEPA-404` attachments |
| **Zone 4: Clinical Vault (`Gate 1`)** | Isolated Occupational Health datastore (`HIPAA` / `GDPR Art. 5(1)(c)` compliant) connected via a Deep Packet Inspection (`DPI`) **Binary String Broker** (`{"op_verified": 1}` or `{0}`) | Direct read access by line managers, HR generalists, or external IT MSPs |

---

## 3. Five-Phase Pilot Rollout Checklist

1. **Governance & RACI Sign-Off (`Form HBEPA-GOV-01`):** Designate leads across Occupational Health, IT Security, HR Compliance, and Corporate Payroll, and execute firewall boundary sign-offs.
2. **Jurisdictional Alignment (`Form HBEPA-505`):** Select **Track A (State of Indiana)** or configure **Track B (Multi-State Custom Rider)** for wage frequency, overtime rules, and remote worksite tax withholding.
3. **Zero Out-of-Pocket Provisioning (`Form HBEPA-EQP-01`):** Ship pre-configured endpoints and `FIDO2` hardware tokens with prepaid doorstep return kits; verify endpoint hardening and disabled camera/mic telemetry.
4. **Stakeholder Training (`Form HBEPA-TRN-01 v2`):** Complete participant 5-step VPN/MFA onboarding and brief managers on permitted vs. prohibited supervisory actions.
5. **Lifecycle & Due-Process Readiness (`Forms HBEPA-202`, `303`, `606`, `SEC-01`):** Configure automated 30-, 60-, and 90-day review alerts, non-punitive anomaly triage, and the mandatory human-led non-termination guardrail.
