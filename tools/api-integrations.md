# API Integrations & Threat Feeds

Automating OSINT collection via RESTful APIs enhances speed, reproducibility, and structured data handling.

---

## 1. Environment Variable Architecture
Store API keys in isolated `.env` files or system environment variables—never hardcoded into scripts:
```bash
export SHODAN_API_KEY="your_shodan_key_here"
export CENSYS_API_ID="your_censys_id"
export CENSYS_API_SECRET="your_censys_secret"
export VIRUSTOTAL_API_KEY="your_virustotal_key"
export SECURITYTRAILS_API_KEY="your_securitytrails_key"
```

---

## 2. Core API Integration Reference

### A. Shodan API
- **Endpoint**: `https://api.shodan.io/`
- **Rate Limit**: Varies by plan (Free accounts have 1 request/second limit on REST API).
- **Example Python Query**:
```python
import os
import requests

api_key = os.getenv("SHODAN_API_KEY")
ip = "198.51.100.25"
response = requests.get(f"https://api.shodan.io/shodan/host/{ip}?key={api_key}")
if response.status_code == 200:
    data = response.json()
    print(f"Host: {ip} | Org: {data.get('org')} | Ports: {data.get('ports')}")
```

### B. VirusTotal v3 API
- **Endpoint**: `https://www.virustotal.com/api/v3/`
- **Rate Limit**: Free Public API provides 4 requests/minute, 500 requests/day.
- **Query Domain Endpoint**:
```bash
curl -s --request GET \
  --url "https://www.virustotal.com/api/v3/domains/target.com" \
  --header "x-apikey: $VIRUSTOTAL_API_KEY" | jq '.data.attributes.last_analysis_stats'
```

### C. SecurityTrails API (Historical DNS & Subdomains)
- **Endpoint**: `https://api.securitytrails.com/v1/`
- **Subdomain Listing**:
```bash
curl -s --request GET \
  --url "https://api.securitytrails.com/v1/domain/target.com/subdomains" \
  --header "APIKEY: $SECURITYTRAILS_API_KEY" | jq '.subdomains[]'
```

### D. AlienVault OTX (Open Threat Exchange)
- **Endpoint**: `https://otx.alienvault.com/api/v1/`
- **Public Indicator Details**:
```bash
curl -s "https://otx.alienvault.com/api/v1/indicators/IPv4/198.51.100.25/general" \
  -H "X-OTX-API-KEY: $OTX_API_KEY" | jq '.pulse_info.count'
```

---

## 3. Free & Open Public Endpoints (No API Key Required)

| Provider | Endpoint | Intelligence Extracted |
| :--- | :--- | :--- |
| **crt.sh** | `https://crt.sh/?q=%25.domain.com&output=json` | Subdomains, SSL issuance history |
| **BGPView** | `https://api.bgpview.io/ip/198.51.100.25` | ASN, prefix, country, reverse DNS |
| **URLhaus** | `https://urlhaus-api.abuse.ch/v1/host/target.com/` | Active malware distribution URLs |
| **Wayback CDX** | `https://web.archive.org/cdx/search/cdx?url=*.target.com/*&output=json&fl=original&collapse=urlkey` | Historical URL paths and hidden endpoints |
