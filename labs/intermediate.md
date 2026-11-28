# Intermediate OSINT Training Laboratories

Five intermediate laboratories focused on threat intelligence, infrastructure correlation, and link analysis.

---

## Lab 1: Domain & Infrastructure Intelligence Assessment
- **Objective**: Perform a complete passive infrastructure mapping for an authorized domain.
- **Scenario**: Assess the external perimeter of `target.com` (use your authorized domain or fictional dataset).
- **Tools**: `dig`, `whois`, `crt.sh`, BGPView API, Shodan / Censys.
- **Instructions**:
  1. Gather authoritative DNS records (`A`, `MX`, `TXT`, `SOA`, `NS`).
  2. Enumerate subdomains using Certificate Transparency:
     ```bash
     curl -s "https://crt.sh/?q=%25.target.com&output=json" | jq -r '.[].name_value' | sort -u
     ```
  3. Query BGP routing data for resolved IPs to identify hosting providers and ASNs.
  4. Evaluate SPF and DMARC enforcement strength to determine email spoofability.
- **Expected Findings**: Subdomain inventory (including staging or dev environments), mail routing security posture, and hosting infrastructure footprint.
- **Evaluation Criteria**: Structured infrastructure map separating cloud-managed services (Cloudflare, AWS) from origin servers.
- **Lessons Learned**: Certificate Transparency logs reliably expose internal staging hostnames without querying target DNS servers.

---

## Lab 2: Investigating a Fictional Phishing Campaign
- **Scenario**: A user reports receiving an email claiming to be from "Secure Bank" linking to `hxxps://secure-bank-login[.]online/auth/`.
- **Objective**: Deconstruct the campaign infrastructure, hosting provider, and lookalike domain tactics.
- **Tools**: `dnstwist`, WHOIS, VirusTotal API, URLhaus.
- **Instructions**:
  1. Safely defang all indicators in your notes (`secure-bank-login[.]online`).
  2. Query RDAP/WHOIS to determine domain creation date and registrar.
  3. Query VirusTotal for engine detections, passive DNS history, and associated IP addresses.
  4. Run `dnstwist` against the legitimate brand domain to identify other registered typosquats:
     ```bash
     dnstwist --registered legitimatebank.com
     ```
- **Expected Findings**: Newly registered domain (<7 days old), hosting on known bulletproof or cheap VPS provider, shared SSL certificates with other phishing nodes.
- **Evaluation Criteria**: Complete threat dossier including hosting IP, registrar abuse contact, and list of co-hosted lookalike domains.
- **Lessons Learned**: Phishing actors frequently reuse hosting subnets and registrar accounts across concurrent campaigns.

---

## Lab 3: Public Malware Indicator (IOC) Pivoting
- **Scenario**: A public security advisory releases an MD5 hash of an alleged backdoor: `44d88612fea8a8f36de82e1278abb02f`.
- **Objective**: Pivot from the file hash to identify associated C2 domains, compilation timestamps, and malware family attribution.
- **Tools**: VirusTotal, MalwareBazaar, AlienVault OTX.
- **Instructions**:
  1. Query the hash in MalwareBazaar and VirusTotal.
  2. Extract the file's SHA-256 hash, compile timestamp (PE header), and embedded network strings.
  3. Identify contacted IP addresses and DNS queries made during sandbox dynamic execution.
  4. Search AlienVault OTX for matching pulses to uncover malware family name and threat actor attribution.
- **Expected Findings**: Malware family identification (e.g., AgentTesla / AsyncRAT), C2 server IPs, and related campaign tags.
- **Evaluation Criteria**: IOC table mapping Hash -> C2 IPs -> Threat Actor / Malware Family with Admiralty confidence scores.
- **Lessons Learned**: A single static file hash can be expanded into an entire network campaign via behavioral sandbox reports.

---

## Lab 4: Multi-Source Source Triangulation
- **Scenario**: Three public blogs report conflicting claims regarding the physical location and corporate ownership of a cryptocurrency entity.
- **Objective**: Triangulate conflicting claims using primary regulatory records and official registries.
- **Tools**: OpenCorporates, SEC EDGAR, national company registries (e.g., UK Companies House), DNS/WHOIS.
- **Instructions**:
  1. Search OpenCorporates for exact legal entity names and jurisdiction filings.
  2. Extract registered corporate officer names, incorporation dates, and registered office addresses.
  3. Cross-reference corporate filing addresses with domain WHOIS registrant addresses and official website footer notices.
  4. Apply the NATO 6x6 evaluation matrix to grade each source.
- **Expected Findings**: Resolution of contradictions by prioritizing primary government filings over unverified secondary blog posts.
- **Evaluation Criteria**: Matrix contrasting the 3 blog claims against primary government registry documentation.
- **Lessons Learned**: Unverified news articles often repeat the same single uncorroborated blog post. Always demand primary records.

---

## Lab 5: Visual Relationship Graphing with Link Analysis
- **Scenario**: You have gathered 20 disparate artifacts (3 domains, 4 IP addresses, 2 email addresses, 5 usernames, and 2 SSL cert thumbprints) from a fraudulent online shopping ring.
- **Objective**: Synthesize the artifacts into a coherent, visual relationship diagram.
- **Tools**: Graphviz / Mermaid / Maltego / Draw.io.
- **Instructions**:
  1. Define entity types (Nodes: Domain, IP, Person, Email, Organization).
  2. Define relationship links (Edges: "resolves_to", "registered_by", "shares_cert", "co_hosted_with").
  3. Construct a Mermaid diagram visualizing the connections and shared cluster centers.
  4. Identify the "hub" entity that links the fraudulent infrastructure together.
- **Expected Findings**: Discovery that 3 different store domains share a single Google Analytics tracking ID and one registrant email.
- **Evaluation Criteria**: Clean, readable link diagram accurately representing verified connections without unverified assumptions.
- **Lessons Learned**: Visual graph models quickly expose single points of failure and shared identity hubs in adversarial operations.
