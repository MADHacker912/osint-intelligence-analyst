# Comprehensive OSINT Tool Directory

A categorized, evaluated reference of verified, open-source and professional OSINT tools.

---

## 1. OSINT Discovery Frameworks & Catalogs

### A. OSINT Framework
- **Official Source**: `https://osintframework.com/` (GitHub: `https://github.com/lockfale/osint-framework`)
- **Purpose**: Web-based hierarchical mind-map categorizing thousands of free OSINT resources by data type.
- **Capabilities**: Rapid discovery of specialized tools for usernames, emails, domains, public records, and social media.
- **Limitations**: Aggregates links only; does not execute queries. Many third-party links decay over time.
- **Status / Cost**: 100% Free / Open Source. No API required.

### B. Bellingcat Online Investigation Toolkit
- **Official Source**: `https://www.bellingcat.com/resources/`
- **Purpose**: Field-tested investigative guide maintained by investigative journalists and researchers.
- **Capabilities**: High-signal workflows for satellite analysis, conflict verification, geolocation, and flight tracking.
- **Limitations**: Curated guidelines rather than automated tooling.
- **Status / Cost**: Free public resource.

### C. IntelTechniques Resources (Michael Bazzell)
- **Official Source**: `https://inteltechniques.com/`
- **Purpose**: Specialized search engines, custom browser search bookmarks, and privacy-focused investigative guides.
- **Capabilities**: Clean, direct search forms bypassing search personalization.
- **Limitations**: Dependent on live third-party web structure; forms require periodic updating.

---

## 2. Relationship Analysis & Graphing

### A. Maltego
- **Official Source**: `https://www.maltego.com/`
- **Purpose**: Visual link-analysis and graphical relationship mapping software.
- **Capabilities**: Connects disparate data entities (IPs, domains, organizations, emails, social accounts) using automated "Transforms".
- **Limitations**: Community edition limits transform outputs to 12 results per node. Commercial edition requires expensive licensing.
- **OS Compatibility**: Linux, macOS, Windows (Java runtime required).
- **Status / Cost**: Freemium (Community Edition free with registration; Enterprise paid).

### B. SpiderFoot
- **Official Source**: `https://github.com/smicallef/spiderfoot`
- **Purpose**: Automated OSINT reconnaissance framework for threat intelligence and attack-surface mapping.
- **Capabilities**: Modular querying across 200+ data sources for IPs, domain names, CIDRs, phone numbers, and bitcoin addresses.
- **Limitations**: High volume of output requires manual triage; risk of rate-limiting external targets.
- **OS Compatibility**: Linux, macOS, Windows (Python 3.8+).
- **Status / Cost**: Free, open-source (GPLv3). Integrates with free and paid API keys.

---

## 3. Domain & DNS Intelligence Tools

### A. Sublist3r & Subfinder
- **Official Sources**:
  - Subfinder: `https://github.com/projectdiscovery/subfinder`
  - Sublist3r: `https://github.com/aboul3la/Sublist3r`
- **Purpose**: Fast, passive subdomain discovery using Certificate Transparency logs, search engines, and passive DNS aggregators.
- **Capabilities**: Discovers thousands of subdomains without sending a single packet to the target host.
- **OS Compatibility**: Linux, macOS, Windows (Go binary / Python).
- **Status / Cost**: 100% Free / Open Source.

### B. dnstwist
- **Official Source**: `https://github.com/elceef/dnstwist`
- **Purpose**: Domain name permutation engine for detecting typosquatting, phishing domains, and corporate impersonation.
- **Capabilities**: Generates homoglyphs, bitsquats, transposition, and vowel-swap variants; checks active DNS resolution and MX records.
- **OS Compatibility**: Linux, macOS, Windows (Python / Docker).
- **Status / Cost**: Free, open source.

---

## 4. Internet Infrastructure & Search Engines

### A. Shodan
- **Official Source**: `https://www.shodan.io/` (CLI: `shodan` Python package)
- **Purpose**: Search engine for internet-connected devices, industrial control systems, servers, and open ports.
- **Capabilities**: Filter by banner text, ASN, organization, SSL certificate hashes, and HTTP headers.
- **Limitations**: Academic / free accounts have restricted query filter limits and API credit caps.
- **Status / Cost**: Freemium (Free account for basic queries, one-time paid membership for CLI filters, Enterprise plans).

### B. Censys Search
- **Official Source**: `https://search.censys.io/`
- **Purpose**: High-fidelity internet scanner focusing on complete TLS/SSL certificate landscapes and virtual host scanning.
- **Capabilities**: Unmasks hidden web services and origins by cross-referencing leaf certificates with host IPs.
- **Status / Cost**: Freemium (Free community tier provides 250 queries/month).

---

## 5. Website Architecture & Stack Analysis

### A. WhatWeb
- **Official Source**: `https://github.com/urbanadventurer/WhatWeb`
- **Purpose**: Next-generation web scanner identifying technologies, CMSs, blogging platforms, JavaScript libraries, and server versions.
- **Capabilities**: 1800+ plugins, aggressive vs. passive scan levels, HTTP header extraction.
- **Installation**: `sudo apt install whatweb`
- **Status / Cost**: 100% Free, open source (GPLv2).

### B. Wappalyzer
- **Official Source**: `https://www.wappalyzer.com/` (CLI / Extension)
- **Purpose**: Identifies software components running on web applications through client-side DOM and header analysis.
- **Status / Cost**: Free browser extension; paid API for batch lookups.

---

## 6. Username & Identity Research

### A. Sherlock
- **Official Source**: `https://github.com/sherlock-project/sherlock`
- **Purpose**: Hunt down social media accounts by username across 400+ social networks.
- **Capabilities**: High-speed asynchronous checks, Tor routing support, CSV/JSON output.
- **Limitations**: Rate-limiting by cloud providers; occasional false positives on common words.
- **Status / Cost**: 100% Free, open source (MIT).

### B. Maigret
- **Official Source**: `https://github.com/soxoj/maigret`
- **Purpose**: Advanced fork of Sherlock that extracts profile metadata, real names, avatars, and cross-links.
- **Status / Cost**: 100% Free, open source.

---

## 7. Media & Verification Tools

### A. ExifTool (Phil Harvey)
- **Official Source**: `https://exiftool.org/`
- **Purpose**: Read, write, and manipulate metadata in almost any file format.
- **Capabilities**: Extracts GPS, camera serial numbers, lens info, thumbnail previews, creation timestamps.
- **Installation**: `sudo apt install libimage-exiftool-perl`
- **Status / Cost**: 100% Free, open source.

### B. InVID-WeVerify
- **Official Source**: `https://www.invid-project.eu/tools-and-services/invid-verification-plugin/`
- **Purpose**: Verification plugin designed for journalists and fact-checkers.
- **Capabilities**: Video keyframe extraction, reverse-search on keyframes, micro-blog query generation, lens flare/shadow analysis.
- **Status / Cost**: Free open-source browser plugin.
