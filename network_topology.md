# HBEPA Enterprise Network Architecture & Physical/Logical Topology

**High-Availability VPN Concentrators, Layer-3 VLAN Isolation (`VLAN-10`, `VLAN-20`, `VLAN-40`) & Hardware Air-Gap Controls**  
**Document ID:** `NET-TOPO-v1.0` | **Principal Architect:** Anna Rashae Adamina  
**Zenodo DOI Series:** `10.5281/zenodo.24776986` (`v7.0`) | `10.5281/zenodo.24218019` (`v1.0.1`) | Concept: `24218017`

> **Network Isolation & High-Availability Mandate:** HBEPA separates residential endpoints, identity gateways, core HRIS/payroll servers, and the Occupational Health clinical vault across distinct Layer-3 subnets (`VLAN-10`, `VLAN-20`, `VLAN-40`). Redundant VPN concentrators ensure `< 2 hour` recovery (`EMERGENCY_RECOVERY.md`), while hardware firewall policies enforce a strict **deny-all** boundary around the clinical vault.

---

## 1. High-Availability Network Infrastructure Diagram

```mermaid
flowchart TB
    subgraph EDGE["RESIDENTIAL & WAN EDGE"]
        HOME["Managed Home Workstation<br/>(10.240.0.0/16 VPN Pool)<br/>FIDO2 Key • Cam/Mic/GPS Locked"]
        ISP["Encrypted WAN Transit<br/>(IPsec IKEv2 / mTLS 1.3)"]
        HOME ==> ISP
    end

    subgraph DMZ["VLAN-10: IDENTITY & VPN DMZ (10.10.10.0/24)"]
        VPN1["Primary VPN Concentrator<br/>(10.10.10.10 — Active)"]
        VPN2["Secondary VPN Concentrator<br/>(10.10.10.11 — Standby)"]
        IDP["SAML 2.0 / OIDC IdP Cluster<br/>(10.10.10.20 — NIST AAL2/AAL3)"]
        ISP --> VPN1
        ISP -.->|"Failover (< 2h RTO)"| VPN2
        VPN1 <--> IDP
        VPN2 <--> IDP
    end

    subgraph CORE["VLAN-20: ENTERPRISE CORE & WORM SIEM (10.10.20.0/24)"]
        FW["Internal Next-Gen Firewall<br/>(Stateful L7 + DPI Enforcement)"]
        APP["Timekeeping & HRIS Cluster<br/>(10.10.20.30 — HBEPA-PRES)"]
        SIEM["Immutable WORM SIEM Vault<br/>(10.10.20.40 — SHA-256 Chain)"]
        VPN1 --> FW
        VPN2 --> FW
        FW --> APP
        APP --> SIEM
    end

    subgraph VAULT["VLAN-40: AIR-GAPPED CLINICAL VAULT (10.10.40.0/24)"]
        BROKER["DPI Binary String Broker<br/>(10.10.40.10 — Port 443 Only)"]
        HSM["Clinical DB + HSM Appliance<br/>(10.10.40.50 — AES-256)"]
        FW <-->|"Strict Binary Schema Only<br/>({"op_verified": 1/0})"| BROKER
        BROKER <--> HSM
    end
```

---

## 2. Subnet Allocation & Routing Controls

| Subnet / VLAN | CIDR Block | Hosted Services | Routing & Failover Policy |
| :--- | :---: | :--- | :--- |
| **Residential VPN Pool** | `10.240.0.0/16` | Provisioned participant laptops (`Form HBEPA-EQP-01`) | Full-tunnel routing enforced; split-tunneling disabled; zero peer-to-peer client communication (`client-isolation`). |
| **`VLAN-10` (Identity DMZ)** | `10.10.10.0/24` | Active/Standby VPN gateways & `NIST SP 800-63` IdP | Anycast/VRRP failover between primary (`10.10.10.10`) and secondary (`10.10.10.11`) concentrators; no direct route to `VLAN-40`. |
| **`VLAN-20` (Enterprise Core)** | `10.10.20.0/24` | Timekeeping middleware, Core HRIS, Payroll & WORM SIEM | Accessible only via authenticated `mTLS 1.3` sessions from `VLAN-10`; outbound internet restricted to signed OS/EDR patch repositories. |
| **`VLAN-40` (Clinical Vault)** | `10.10.40.0/24` | `DPI` Binary Broker (`10.10.40.10`) & Clinical HSM DB (`10.10.40.50`) | Non-routable from corporate user LANs; ingress permitted solely from `VLAN-20` HRIS service IP to Broker (`TCP 443`) with `DPI` payload inspection. |

---

## 3. Hardware & Out-of-Band Resilience Specifications

* **Zero Split-Tunneling Enforcement:** Residential endpoints route 100% of corporate portal traffic through `VLAN-10` (`AES-256-GCM`), preventing unauthenticated API calls to `HBEPA-PRES` timekeeping endpoints.
* **Hardware-Backed `DPI` Inspection:** The internal Layer-7 firewall inspects every packet crossing between `VLAN-40` and `VLAN-20`, dropping any payload exceeding the 5-key binary JSON contract (`mock_clinical_callback_server.py`).
* **Out-of-Band Continuity Path (`EMERGENCY_RECOVERY.md`):** During regional ISP or `VLAN-10` gateway maintenance, participants log shift windows via verified out-of-band Helpdesk channels and reconcile hours via `Form HBEPA-303` without attendance penalties.
