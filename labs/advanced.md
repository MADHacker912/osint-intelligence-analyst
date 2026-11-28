# Advanced OSINT & Incident Investigation Laboratories

Five advanced laboratories designed for simulated cyber incidents, complex attribution, chronolocation, and intelligence reporting.

---

## Lab 1: Cyber Incident Investigation & Threat Infrastructure Deconstruction
- **Scenario**: An organization discovers an unauthorized C2 beacon outbound from an internal server to `hxxps://telemetry-update-service[.]com/api/v2`.
- **Objective**: Conduct a comprehensive external OSINT investigation into the threat infrastructure to determine attribution, scope, and campaign TTPs.
- **Tools**: VirusTotal, Shodan, Censys, crt.sh, RiskIQ / PassiveTotal, AlienVault OTX.
- **Instructions**:
  1. Record and defang the suspect domain.
  2. Perform passive DNS analysis to determine when the domain was first pointed to the active IP.
  3. Extract the TLS certificate from the C2 server using Censys / Shodan.
  4. Search Censys for the certificate's SHA-256 fingerprint to uncover other listening nodes.
  5. Search GitHub, Pastebin, and dark web indexes for leaked source code or configuration files matching the URI pattern `/api/v2`.
- **Expected Findings**: Discovery of a multi-node C2 cluster hosted on a bulletproof hosting provider, active for under 14 days, matching known TTPs of an established threat group.
- **Evaluation Criteria**: Production of a formal Threat Intelligence Advisory containing an executive summary, MITRE ATT&CK mapping, IOC table, and firewall rule recommendations.
- **Lessons Learned**: Modern adversaries use short-lived domain fronting and shared TLS certificate templates across distributed C2 nodes.

---

## Lab 2: Multi-Year Incident Timeline Reconstruction
- **Scenario**: Reconstruct the complete public timeline of a publicly disclosed ransomware incident affecting a healthcare provider.
- **Objective**: Build an audit-ready, minute-by-minute timeline combining breach notifications, regulatory filings, press statements, and public social disclosures.
- **Tools**: SEC EDGAR (Form 8-K), Wayback Machine, local news archives, public leak site announcements.
- **Instructions**:
  1. Establish timeline boundaries: Date of initial compromise vs. Date of detection vs. Date of public disclosure.
  2. Query SEC 8-K filings to obtain legally binding statements of material impact.
  3. Use Wayback Machine snapshots to track when the organization posted emergency banners on their website.
  4. Correlate with public vulnerability disclosure timelines (CVEs) affecting the software versions used by the victim.
- **Expected Findings**: A disparity between the initial adversary compromise date and public customer notification date.
- **Evaluation Criteria**: Granular timeline chart detailing every event, source URL, NATO 6x6 reliability score, and confidence level.
- **Lessons Learned**: Organizations update press statements multiple times during an active crisis; historical archiving is essential to capture original statements.

---

## Lab 3: Chronolocation & Geolocation Triangulation
- **Scenario**: An authentic uncompressed video clip shows a meeting in an unidentified courtyard with distinct architectural columns, a visible clock tower, and cast shadows.
- **Objective**: Identify the exact physical geographic coordinates (within 10 meters) and time of recording (within 30 minutes).
- **Tools**: SunCalc, Google Earth Pro, OpenStreetMap, ShadowCalculator.
- **Instructions**:
  1. Catalog visible landmarks: Tower height relative to nearby walls, column style, vegetation species, and surrounding terrain.
  2. Identify the compass orientation of the cast shadows using known street grids or satellite views.
  3. Measure the ratio between an object's height and its shadow length in the image.
  4. Input candidate coordinates into SunCalc to calculate solar azimuth and elevation across candidate calendar days.
  5. Corroborate shadow alignment with satellite imagery in Google Earth Pro.
- **Expected Findings**: Pinpointed geographic coordinates and time window supported by solar angle calculations.
- **Evaluation Criteria**: Mathematical proof linking shadow angle, solar altitude, and geographic coordinates.
- **Lessons Learned**: Shadows provide mathematical timestamping that cannot be forged without deep physical inconsistencies.

---

## Lab 4: Defensive Attack-Surface Assessment of Authorized Infrastructure
- **Scenario**: You are authorized by a partner organization to conduct a purely passive attack-surface assessment of their external digital footprint.
- **Objective**: Identify exposed developer portals, dangling DNS records (subdomain takeover risks), and unmanaged cloud storage.
- **Tools**: `subfinder`, `curl`, `dig`, GrayhatWarfare, Shodan.
- **Instructions**:
  1. Enumerate all external subdomains using passive CT logs and pDNS.
  2. Check each resolved CNAME for dangling records (e.g., CNAME pointing to non-existent GitHub Pages, AWS S3 buckets, or Azure instances).
  3. Query Shodan for exposed remote management services (`port:22`, `port:3389`, `port:5900`, `port:8443`) belonging to the organization's ASN.
  4. Search GrayhatWarfare for publicly readable cloud storage buckets bearing the organization's name.
- **Expected Findings**: Identification of legacy testing servers, exposed staging environments, or dangling DNS records.
- **Evaluation Criteria**: Prioritized risk matrix categorizing vulnerabilities by severity, exploitability, and passive remediation steps.
- **Lessons Learned**: Organizations expand rapidly, leaving forgotten staging subdomains pointing to deprovisioned cloud services.

---

## Lab 5: Production of a Formal Intelligence Dossier
- **Scenario**: Synthesize findings from an extensive multi-vector investigation into a publication-grade intelligence dossier for senior legal and executive leadership.
- **Objective**: Produce an end-to-end report complying with ICD 203 analytical standards and the formal report template.
- **Tools**: Complete OSINT knowledge base, markdown editor, hash calculators.
- **Instructions**:
  1. Integrate all findings, evidentiary proofs, and source ratings from the previous exercises.
  2. Implement strict estimative language ("highly likely", "moderate confidence").
  3. Clearly state investigative limitations, missing data, and counter-hypotheses.
  4. Include full chain-of-custody evidence log with verified SHA-256 hashes.
- **Expected Findings**: A polished, executive-ready intelligence dossier that provides actionable decision support.
- **Evaluation Criteria**: Adherence to the 12-section template, defensibility of reasoning, elimination of cognitive bias, and clarity of recommendations.
- **Lessons Learned**: The highest-quality technical collection is useless if the final intelligence report fails to communicate risk clearly to decision-makers.
