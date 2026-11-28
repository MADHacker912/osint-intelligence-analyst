# OSINT Fundamentals, Ethics & Operational Security

## 1. What is OSINT?
Open Source Intelligence (OSINT) is the disciplined process of collecting, evaluating, analyzing, and synthesizing publicly available information to answer specific Priority Intelligence Requirements (PIRs).

OSINT is defined by:
- **Legality**: Utilizing information accessible to the public without unauthorized access, credential exploitation, or wiretapping.
- **Methodology**: Systematic collection and validation rather than random web searching.
- **Purpose**: Producing actionable intelligence that informs decision-making, mitigates risk, or establishes ground truth.

---

## 2. Active vs. Passive Reconnaissance

Understanding this distinction is critical for legal compliance and investigative integrity:

### Passive Reconnaissance
- **Definition**: Gathering information without interacting directly with the target’s infrastructure or alerting target systems.
- **Examples**:
  - Querying third-party aggregators (Censys, Shodan, VirusTotal, SecurityTrails).
  - Examining historical DNS and WHOIS archives.
  - Reviewing public search engine cache and Wayback Machine captures.
  - Monitoring Certificate Transparency (CT) logs.
- **Risk Level**: Extremely low footprint. The target’s intrusion detection systems (IDS/IPS) or web server logs will not record queries because third-party servers act as intermediaries.

### Active Reconnaissance
- **Definition**: Directly sending packets or requests to target servers, hosts, or network boundaries.
- **Examples**:
  - Port scanning with `nmap` or `masscan`.
  - Directory fuzzing with `ffuf` or `gobuster`.
  - DNS zone transfer requests (`axfr`).
  - Web application vulnerability probing.
- **Risk Level**: High. Generates log events, triggers rate limits, alerts SOC/SIEM teams, and can expose the investigator's IP address.
- **Golden Rule**: **Always exhaust passive collection before considering active methods. Never engage in active reconnaissance without explicit, written authorization.**

---

## 3. Operational Security (OPSEC) for Researchers

When conducting sensitive OSINT (e.g., investigating phishing syndicates or fraudulent schemes), failure in OPSEC compromises both investigator safety and evidence integrity:

### A. Environment Isolation
- Never investigate threats using personal workstations, personal browser profiles, or corporate networks without segmentation.
- Use dedicated, disposable virtual machines (Whonix, Tails, or isolated Linux VMs) or containerized environments.
- Reset VM snapshots between investigations to eliminate persistent storage artifacts or cross-contamination.

### B. Network Traffic & IP Disassociation
- Multi-hop routing: Use trusted VPNs, commercial proxy chains, or Tor depending on target sensitivity.
- DNS Leak Protection: Ensure your DNS resolver matches your exit node to prevent ISP/DNS exposure.
- WebRTC & Canvas Fingerprinting: Disable WebRTC in investigation browsers (`media.peerconnection.enabled = false` in Firefox) to prevent leaking local private IP addresses.

### C. Investigator Identity & "Sock Puppets"
- If research requires creating research accounts to view public feeds:
  - Generate distinct, non-attributable pseudonyms.
  - Never link personal phone numbers, recovery emails, payment cards, or home addresses.
  - Utilize dedicated burner hardware or clean virtual numbers where permitted by platform TOS.
  - Maintain behavioral separation: never log into personal accounts from the research browser profile.

---

## 4. The Intelligence Cycle in OSINT

```
         ┌───────────────────────────────┐
         │  1. Planning & Direction     │
         │  (Define Scope & PIRs)       │
         └──────────────┬────────────────┘
                        │
         ┌──────────────▼────────────────┐
         │  2. Collection                │
         │  (Passive Data Aggregation)   │
         └──────────────┬────────────────┘
                        │
         ┌──────────────▼────────────────┐
         │  3. Processing                │
         │  (Parsing, Normalizing, OCR)  │
         └──────────────┬────────────────┘
                        │
         ┌──────────────▼────────────────┐
         │  4. Analysis & Production     │
         │  (ACH, Correlation, ICD 203) │
         └──────────────┬────────────────┘
                        │
         ┌──────────────▼────────────────┐
         │  5. Dissemination & Feedback  │
         │  (Actionable Reporting)       │
         └───────────────────────────────┘
```

1. **Planning & Direction**: Establish clear boundaries, hypotheses to test, and questions to answer.
2. **Collection**: Gather raw data from public databases, records, and repositories.
3. **Processing**: Convert raw data into usable formats (parsing JSON, extracting timestamps, cleaning tables).
4. **Analysis & Production**: Connect data points, resolve contradictions, assess reliability, and formulate conclusions.
5. **Dissemination**: Present findings clearly, highlighting certainty levels and evidentiary gaps.
