# Cyber Threat Intelligence (CTI) & Attack Infrastructure

## 1. Core Threat Intelligence Concepts
Cyber Threat Intelligence (CTI) is evidence-based knowledge about threat adversaries, their mechanisms, indicators, and implications.

### The Pyramid of Pain (David Bianco)
The difficulty of an adversary to alter indicators when detected:
- **Hash Values (Trivial)**: MD5, SHA-1, SHA-256. Easily altered by recompiling or padding 1 byte.
- **IP Addresses (Easy)**: Proxy hops, VPNs, fast flux.
- **Domain Names (Simple)**: DGA (Domain Generation Algorithms), cheap bulletproof registrars.
- **Network / Host Artifacts (Annoying)**: C2 protocol anomalies, URI patterns, user-agent strings.
- **Tools (Challenging)**: Specialized loaders, custom packers, Cobalt Strike profiles.
- **TTPs - Tactics, Techniques & Procedures (Tough)**: Adversary habits and behavior patterns (MITRE ATT&CK framework).

---

## 2. Phishing Infrastructure & Brand Impersonation

Adversaries establish infrastructure mimicking trusted organizations:

### A. Typosquatting & Homoglyph Attacks
- **Bitsquatting**: Exploiting single-bit flips in memory or transmission (e.g., `microslft.com`).
- **Homoglyphs / IDN Homograph**: Using Cyrillic or Unicode characters that look identical to ASCII characters (e.g., Cyrillic 'а' `U+0430` instead of Latin 'a' `U+0061`).
- **Tool**: `dnstwist`:
  ```bash
  dnstwist --registered target-brand.com
  ```
  Generates mutations, runs DNS lookups, checks MX records, and flags active clones.

### B. Phishing Kit Analysis
- Phishing kits are packaged web applications deployed on compromised servers.
- Common components:
  - Admin email / Telegram exfiltration webhook receiving stolen credentials.
  - Geo-blocking / user-agent filters preventing security scanners from viewing payload.
  - Credential harvest scripts (`login.php`, `process.php`).

---

## 3. Pivot Chains & Indicator Correlation

Pivoting is jumping from one known malicious artifact to uncover related adversarial assets:

```
[Known Malicious IP]
         │
         ├──> Passive DNS ──> [5 Malicious Domains hosted in same week]
         │                          │
         │                          └──> WHOIS Email ──> [20 other Domains registered]
         │
         └──> TLS Certificate ──> [Unique SHA-1 Thumbprint]
                                        │
                                        └──> Censys Query ──> [3 Other Hidden C2 Servers]
```

### Essential Threat Intelligence Feeds & Databases:
- **VirusTotal (`virustotal.com`)**: Multi-engine scanner, behavior sandboxes, graph visualization, community comments.
- **AlienVault OTX (`otx.alienvault.com`)**: Open threat exchange crowd-sourced pulses and IOC lists.
- **URLhaus (`urlhaus.abuse.ch`)**: Community database tracking malware distribution URLs and payloads.
- **MalwareBazaar (`bazaar.abuse.ch`)**: Open repository of verified malware samples and execution hashes.
- **AbuseIPDB (`abuseipdb.com`)**: Crowdsourced reporting on abusive IPs engaged in brute-force and port scanning.
