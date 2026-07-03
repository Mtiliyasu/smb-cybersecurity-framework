# 🛡️ Comprehensive Cybersecurity Plan for a Simulated Small Business

## 📋 Project Overview
This repository provides an end-to-end, technically actionable cybersecurity framework tailored for a simulated Small and Medium-sized Business (SMB). By aligning with the **NIST Cybersecurity Framework (CSF v2.0)**, this implementation moves beyond text-only concepts to provide concrete configuration models, automated network scanners, and rigorous incident runbooks to safeguard customer data, financial systems, and internal intellectual property.

---

## 📁 Project Architecture
```text
├── .gitignore               # Excludes environment clutter and system caches
├── LICENSE                  # MIT Standard Open Source License
├── README.md                # Comprehensive framework and usage documentation
├── configs/
│   ├── firewall_rules.fw    # Edge-perimeter network filtering blueprints
│   └── gpo_security_policies.inf # Group Policy Objects for host hardening
└── src/
    └── asset_scanner.py     # Automated python script for asset scanning
### Expected Tool Output Example
When executed, the utility provides an instant threat vector assessment of the local loopback interface:
```text
[*] Starting vulnerability sweep on target: 127.0.0.1
[*] Scan initiated at: 2026-07-03 05:35:00

[OK] Port 21: Closed.
[ALERT] Port 22: OPEN - Potential risk vector detected.
[OK] Port 23: Closed.
[ALERT] Port 80: OPEN - Potential risk vector detected.
[ALERT] Port 443: OPEN - Potential risk vector detected.
[OK] Port 445: Closed.
[OK] Port 3389: Closed.
