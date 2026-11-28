# Workflow: Domain & Infrastructure Investigation

A repeatable, step-by-step standard operating procedure for conducting defensive domain intelligence.

---

## Phase 1: Registration & Ownership Baseline
1. **RDAP / WHOIS Query**:
   ```bash
   whois target.com
   ```
   - Record: Registrar, creation date, updated date, expiration date, name servers, registrant country/org (if not redacted).
2. **Historical WHOIS Lookup**:
   - Query SecurityTrails or DomainTools to discover unredacted ownership data prior to GDPR implementation or domain transfers.

---

## Phase 2: Authoritative DNS & Mail Architecture
1. **Enumerate Standard Records**:
   ```bash
   dig target.com ANY +noall +answer
   dig target.com MX +short
   dig target.com TXT +short
   ```
2. **Analyze Email Security Posture**:
   - **SPF Record**: Check `v=spf1 ...`. Does it allow excessive IP ranges? Does it include third-party sending services?
   - **DMARC Record**: Query `dig _dmarc.target.com TXT +short`. Verify policy (`p=none`, `p=quarantine`, or `p=reject`).
   - **DKIM Selectors**: Look for public selectors (e.g., `default._domainkey.target.com`, `google._domainkey.target.com`).

---

## Phase 3: Subdomain Enumeration (Passive Only)
1. **Certificate Transparency Logs**:
   ```bash
   curl -s "https://crt.sh/?q=%25.target.com&output=json" | \
     jq -r '.[].name_value' | sed 's/\*\.//g' | sort -u > subdomains_ct.txt
   ```
2. **Wayback Machine CDX Archive**:
   ```bash
   curl -s "https://web.archive.org/cdx/search/cdx?url=*.target.com/*&output=json&fl=original&collapse=urlkey" | \
     sed -e 's_https*://__' -e 's[/.*__' | sort -u >> subdomains_wayback.txt
   ```
3. **Merge and Deduplicate**:
   ```bash
   sort -u subdomains_ct.txt subdomains_wayback.txt > target_subdomains_unique.txt
   ```

---

## Phase 4: IP Allocation & Hosting Infrastructure
1. **Resolve Active Subdomains**:
   ```bash
   dig +short target.com
   ```
2. **Identify ASN & Netblock**:
   - Query BGPView API:
     ```bash
     curl -s "https://api.bgpview.io/ip/<TARGET_IP>" | jq '.data.rir_allocation'
     ```
   - Check if IP is fronted by Cloudflare, Akamai, or AWS CloudFront vs. dedicated hosting.

---

## Phase 5: Synthesis & Reporting
- Map the domain ecosystem: Parent domain -> Subdomains -> Mail providers -> Hosting ASNs.
- Highlight anomalies (e.g., dangling CNAME pointing to unclaimed AWS S3/Heroku service, missing DMARC policy, legacy staging portals exposed to the public internet).
