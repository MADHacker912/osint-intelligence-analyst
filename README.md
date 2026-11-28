# OSINT Intelligence Analyst Framework

<p align="center">
  <img src="assets/banner.svg" alt="Project Banner" width="100%">
</p>

A structured, doctrine-driven Open Source Intelligence (OSINT) and defensive cyber reconnaissance framework designed for intelligence analysts, threat researchers, and investigative engineers.

---

## Architecture & Contents

- **`SKILL.md`**: Specification and operational guidelines for agentic assistants and autonomous analysts.
- **`osint_toolkit.py`**: Zero-dependency Python CLI for passive DNS analysis, Certificate Transparency inspection, security header audits, and evidence hashing.
- **`knowledge/`**: Reference guides on DNS architecture, infrastructure reconnaissance, media verification, chronolocation, and source credibility.
- **`tools/`**: Documentation of native Linux utilities, open-source search tools, and REST API integrations.
- **`workflows/`**: Step-by-step Standard Operating Procedures for domain, username, website, media, and threat investigations.
- **`templates/`**: Operational reporting structures and chain-of-custody evidence logging forms.
- **`labs/`**: 15 practical training scenarios progressing from foundational auditing to advanced threat reconstruction.

---

## Quickstart CLI Utility

Run the bundled passive reconnaissance tool:

```bash
# Display help and available commands
python3 osint_toolkit.py --help

# Passive domain analysis (DNS records, CT subdomains, security headers, dorks)
python3 osint_toolkit.py domain example.com

# Inspect HTTP headers and defense policies
python3 osint_toolkit.py headers https://example.com

# Compute cryptographic hash for evidence chain of custody
python3 osint_toolkit.py hash /path/to/evidence.png
```

---

## Investigation Methodology

The framework organizes research into seven disciplined phases:

1. **Question Definition**: Establishing Priority Intelligence Requirements (PIRs) and explicit boundaries.
2. **Source Discovery**: Cataloging public repositories and evaluating reliability via the NATO/Admiralty 6x6 system.
3. **Passive Collection**: Preserving raw artifacts without sending intrusive traffic to targets.
4. **Independent Verification**: Triangulating assertions across independent primary sources.
5. **Entity Correlation**: Identifying shared relationships while filtering out multi-tenant false positives.
6. **Analytical Assessment**: Testing competing hypotheses (ACH) using standardized confidence standards (ICD 203).
7. **Structured Reporting**: Delivering actionable intelligence with transparent limitations and evidence logs.

---

## License

This project is licensed under the MIT License.
