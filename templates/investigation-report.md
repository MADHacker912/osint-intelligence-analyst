# OSINT Intelligence Investigation Report Template

---

**Report Title**: [DESCRIPTIVE INVESTIGATION TITLE]  
**Report ID**: OSINT-IR-[YYYYMMDD]-[001]  
**Date of Release**: [YYYY-MM-DD] (UTC)  
**Lead Analyst / Team**: [Analyst Call-sign / Identifier]  
**Classification / Sensitivity**: TLP:CLEAR / TLP:AMBER (Select Appropriate Traffic Light Protocol)  
**Overall Analytic Confidence**: HIGH / MODERATE / LOW  

---

## 1. Executive Summary
*A concise, 1-2 paragraph briefing designed for executive or leadership decision-makers. State what was investigated, the core verified finding, the attribution/risk level, and the immediate recommended action.*

---

## 2. Research Objective & Priority Intelligence Requirements (PIRs)
- **Primary Research Question**: [State the exact investigative question clearly]
- **Specific PIRs**:
  1. *PIR 1*: [e.g., Identify registrar and hosting origin of target infrastructure]
  2. *PIR 2*: [e.g., Determine whether phishing infrastructure targets corporate credentials]
  3. *PIR 3*: [e.g., Map associated email infrastructure and lookalike domains]

---

## 3. Scope & Investigative Boundaries
- **In-Scope Targets**: [List domains, IP ranges, public handles, or hashes explicitly authorized]
- **Out-of-Scope Elements**: [Active exploitation, credential harvesting, intrusive port scans]
- **Timeframe Analyzed**: [e.g., 2026-01-01 to 2026-11-28]

---

## 4. Methodology & Operational Security
- **Data Collection Mode**: 100% Passive Reconnaissance / Public Source Triangulation.
- **OPSEC Measures Applied**: Dedicated isolated research VM, DNS leak prevention, SOCKS5 proxy routing.
- **Verification Framework**: NATO/Admiralty 6x6 Source Evaluation Code; Analysis of Competing Hypotheses (ACH).

---

## 5. Sources & Admiralty Evaluation Matrix

| Source ID | Source Description | Category | Reliability (A-F) | Credibility (1-6) | Combined Grade |
| :--- | :--- | :--- | :---: | :---: | :---: |
| **SRC-01** | Authoritative DNS Zone Records | Primary Technical | A | 1 | **A1** |
| **SRC-02** | Certificate Transparency Merkle Log | Primary Technical | A | 1 | **A1** |
| **SRC-03** | Wayback Machine Snapshot (2025-04) | Third-Party Archive | B | 2 | **B2** |
| **SRC-04** | Commercial Threat Intelligence Feed | Aggregated Telemetry| B | 2 | **B2** |
| **SRC-05** | Public Social Media Post | Unverified User Claim | D | 3 | **D3** |

---

## 6. Key Verified Findings
*Present objective, corroborated facts established during the research. Do not mix speculation here.*
1. **Finding 1**: [Description with supporting data point]
2. **Finding 2**: [Description with supporting data point]
3. **Finding 3**: [Description with supporting data point]

---

## 7. Evidentiary Proofs & Artifacts
*Provide exact command outputs, hashes, and archived links.*

### Artifact A: DNS & Certificate Record
- **Host**: `target.example.com`
- **Resolved IP**: `198.51.100.25` (AS12345 Example ISP)
- **SHA-256 Fingerprint**: `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`
- **Archived Proof**: `https://web.archive.org/web/YYYYMMDDhhmmss/https://target.example.com`

---

## 8. Intelligence Analysis & Correlation
*Synthesize findings. Explain what the data means, identify relationships, and discuss evaluated hypotheses.*

- **Hypothesis Evaluation (ACH)**:
  - *H1 (Adversarial Phishing Campaign)*: Strongly supported by lookalike domain registration, recent Let's Encrypt certificate issuance, and identical favicon hash.
  - *H2 (Legitimate Brand Migration)*: Inconsistent with absence of corporate DNS records and lack of legitimate registrar linkage.
- **Correlation Chain**: [Explain how IP -> Cert -> Subdomains -> Mail server connect together].

---

## 9. Analytic Confidence Assessment (ICD 203)
- **Assigned Confidence Level**: **HIGH / MODERATE / LOW**
- **Justification**:
  - *Corroboration*: [Multiple independent sources confirmed host behavior]
  - *Source Quality*: [Primary cryptographic and DNS records utilized]
  - *Gaps & Vulnerabilities*: [Identify remaining uncertainties or unverified assumptions]

---

## 10. Limitations & Alternative Explanations
- **Information Gaps**: [What data could not be retrieved and why? E.g., WHOIS privacy redaction]
- **Alternative Explanations**: [Could an unmanaged legacy server explain the findings?]
- **Anti-False Positive Check**: [Confirmed IP is not a multi-tenant shared CDN]

---

## 11. Conclusion
*Directly answer the Priority Intelligence Requirements established in Section 2.*

---

## 12. Actionable Recommendations
- **Defensive Mitigation**: [e.g., Block IP/domain on corporate perimeter firewalls]
- **Takedown & Abuse Reporting**: [Submit abuse notification to registrar and hosting provider]
- **Continuous Monitoring**: [Set alert rule on crt.sh and dnstwist for newly issued certificates]
