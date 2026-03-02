<div align="center">

```
███████╗██████╗ ███████╗ ██████╗████████╗███████╗██████╗ 
██╔════╝██╔══██╗██╔════╝██╔════╝╚══██╔══╝██╔════╝██╔══██╗
███████╗██████╔╝█████╗  ██║        ██║   █████╗  ██████╔╝
╚════██║██╔═══╝ ██╔══╝  ██║        ██║   ██╔══╝  ██╔══██╗
███████║██║     ███████╗╚██████╗   ██║   ███████╗██║  ██║
╚══════╝╚═╝     ╚══════╝ ╚═════╝   ╚═╝   ╚══════╝╚═╝  ╚═╝
```

### Offensive Surface Intelligence Platform

![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Nmap](https://img.shields.io/badge/Nmap-Integrated-0E83CD?style=for-the-badge&logo=nmap&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Active-brightgreen?style=for-the-badge)
![Type](https://img.shields.io/badge/Type-Offensive%20Security-red?style=for-the-badge)

> *Map the surface. Model the threat. Prioritize the risk.*

</div>


---

## 🎬 Live Demo

[![asciicast](https://asciinema.org/a/XDO43jWsG9KcgAbQ.svg)](https://asciinema.org/a/XDO43jWsG9KcgAbQ)
---

## 📖 Overview

**SPECTER** is a modular offensive security CLI framework built for automated attack surface mapping, exposure analysis, and risk-based prioritization. It chains passive reconnaissance, DNS intelligence, active service discovery, and web-layer misconfiguration detection into a single unified workflow — producing structured, actionable intelligence for security professionals.

Whether you're conducting external assessments, red team preparation, or exposure research, SPECTER gives you a complete picture of what an attacker sees from the outside.

---

## ⚡ Features

| Category | Capability |
|---|---|
| 🔍 **Passive Recon** | Certificate Transparency (crt.sh) subdomain enumeration |
| 🌐 **DNS Intelligence** | A, AAAA, MX, NS, TXT record extraction |
| 🔭 **Active Discovery** | Nmap-based port and service scanning with XML parsing |
| 🛡 **Web Analysis** | Security header misconfiguration detection (CSP, X-Frame-Options, X-Content-Type-Options) |
| 🕸 **Correlation Engine** | Attack path modeling from discovered exposures |
| ⚖️ **Risk Scoring** | Weighted severity framework for finding prioritization |
| ⚡ **Performance** | Multithreaded parallel scanning for multi-target analysis |
| 🚦 **Rate Control** | Controlled outbound request pacing for stable operations |
| 📊 **Reporting** | Aggregate surface summaries with structured JSON export |
| 💻 **CLI Interface** | Professional installable CLI with spinner UX |

---

## 🧠 Architecture

SPECTER is built around a clean modular core — each module owns a single responsibility in the intelligence pipeline.

```
specter/
│
├── main.py                  # CLI entry point
│
└── core/
    ├── passive.py           # Certificate Transparency recon
    ├── dns_enum.py          # DNS intelligence gathering
    ├── recon.py             # Nmap active scanning
    ├── webscan.py           # Web misconfiguration detection
    ├── correlate.py         # Attack path correlation engine
    ├── risk.py              # Weighted risk scoring
    ├── summary.py           # Aggregate surface analytics
    ├── ratelimiter.py       # Outbound request rate control
    ├── spinner.py           # CLI UX enhancements
    └── banner.py            # Platform identity
```

**Intelligence Pipeline:**
```
Target Input
    │
    ├──▶ Passive Recon (crt.sh)
    ├──▶ DNS Intelligence
    ├──▶ Active Scanning (Nmap)
    ├──▶ Web Misconfiguration Analysis
    │
    ▼
Correlation Engine ──▶ Risk Scoring ──▶ Surface Summary ──▶ JSON Export
```

---

## 📦 Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/specter.git
cd specter

# Create and activate virtual environment (recommended)
python3 -m venv venv
source venv/bin/activate       # Linux/macOS
venv\Scripts\activate          # Windows

# Install dependencies
pip install -r requirements.txt
```

---

## 🛠 Usage

```bash
# Basic scan
python main.py --target example.com

# Limit subdomain expansion
python main.py --target example.com --subdomain-limit 5

# Enable rate limiting (1 second between requests)
python main.py --target example.com --rate-limit 1

# Export aggregate summary to JSON
python main.py --target example.com --export-json

# Full analysis with all options
python main.py --target example.com --subdomain-limit 10 --rate-limit 1 --export-json
```

---

## 📊 Output Overview

SPECTER produces a layered intelligence report covering:

```
[+] Passive Recon        →  Discovered subdomains via CT logs
[+] DNS Records          →  Infrastructure map (A, MX, NS, TXT)
[+] Port/Service Scan    →  Open ports, running services, versions
[+] Web Header Analysis  →  Missing/misconfigured security headers
[+] Attack Paths         →  Correlated exposure-to-impact paths
[+] Risk Classification  →  Severity-weighted finding prioritization
[+] Surface Summary      →  Aggregate JSON report
```

---

## 🎯 Use Cases

- 🔴 **Red Team** — Automated external recon and attack surface mapping
- 🔵 **Blue Team** — Understand attacker-visible exposure before they do
- 🔬 **Security Research** — Structured OSINT and service fingerprinting
- 📋 **Penetration Testing** — Reconnaissance phase automation
- 🏢 **External Assessments** — Exposure analysis for organizations

---

## ⚠️ Disclaimer

> This tool is intended **strictly for authorized security testing and research purposes only.**
> 
> The author assumes no liability for misuse or damage caused by this tool.
> **Do not scan systems without explicit written authorization.**
> Users are solely responsible for compliance with all applicable laws and regulations.

---

## 👤 Author

<div align="center">

**Ritesh Jogdand**  
*Offensive Security & Detection Engineering Enthusiast*  
CEH Certified | Penetration Tester | Security Researcher

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/ritesh-jogdand-549573367)
[![GitHub](https://img.shields.io/badge/GitHub-Follow-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/yourusername)

</div>

---

<div align="center">

*Built for the offensive security community. Use responsibly.*

⭐ **Star this repo if you find it useful**

</div>
