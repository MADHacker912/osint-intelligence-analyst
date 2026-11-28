# Workflow: Threat Infrastructure & Phishing Investigation

A standard operating procedure for investigating malicious domains, phishing infrastructure, and brand impersonation campaigns.

---

## Phase 1: Target Ingestion & Safe Triage
1. **Defang Indicators**:
   - Never click or paste raw malicious URLs directly. Defang immediately:
     - `http://evil-phish.com/login` -> `hxxp://evil-phish[.]com/login`
     - `198.51.100.25` -> `198.51.100[.]25`
2. **Preserve Domain Record**:
   - Record submission timestamp, originating alert/source, and target brand.

---

## Phase 2: Passive Reputation & Multi-Engine Scanning
1. **VirusTotal & AlienVault Triage**:
   ```bash
   curl -s "https://www.virustotal.com/api/v3/domains/evil-phish.com" \
     --header "x-apikey: $VIRUSTOTAL_API_KEY" | jq '.data.attributes.last_analysis_stats'
   ```
2. **Check Blacklists & Feeds**:
   - Query URLhaus, OpenPhish, and PhishTank for active campaign reports.
   - Query AbuseIPDB for host IP abuse score and incident categories (Port Scan, Web Spam, Hacking).

---

## Phase 3: Permutation & Brand Impersonation Scanning
1. **Run dnstwist on Defended Brand**:
   ```bash
   dnstwist --registered targetbrand.com --format json -o typosquats.json
   ```
2. **Filter Active Threats**:
   - Extract domains registered within the last 30 days that possess active MX records (prepared for credential phishing emails).

---

## Phase 4: Pivot & Campaign Infrastructure Mapping
1. **Extract Remote Certificate Thumbprint**:
   ```bash
   echo | openssl s_client -connect evil-phish.com:443 -servername evil-phish.com 2>/dev/null | \
     openssl x509 -noout -fingerprint -sha256
   ```
2. **Query Censys for Co-located C2 Nodes**:
   - Query Censys with the certificate SHA-256 fingerprint to uncover other servers running the same malicious certificate.
3. **Passive DNS Historical Pivot**:
   - Identify all domains that resolved to the suspect IP address over the previous 14 days.

---

## Phase 5: Mitigation & Abuse Reporting
1. **Document Evidence**:
   - Take full-page archive snapshots via `archive.today` or Wayback Machine.
   - Record raw HTTP response headers showing server software and kit redirection.
2. **File Abuse Notifications**:
   - Identify hosting provider via `whois <SUSPECT_IP>` abuse email.
   - Identify registrar via WHOIS `Registrar Abuse Contact Email`.
   - Submit structured abuse notice containing timestamped evidence, defanged URLs, and hosting details.
