# Linux Native Tools & CLI Commands for OSINT

Linux provides powerful native command-line utilities for conducting high-speed, scriptable, and non-intrusive OSINT research.

---

## 1. Core Networking & DNS Utilities

### A. `dig` (Domain Information Groper)
Installed via `dnsutils` or `bind9-dnsutils`:
```bash
# Query all records cleanly
dig target.com ANY +noall +answer

# Query specific authoritative server directly (bypassing local DNS cache)
dig @1.1.1.1 target.com TXT +short

# Reverse DNS lookup (PTR)
dig -x 198.51.100.25 +short

# Trace DNS delegation path from root servers down to target
dig target.com +trace
```

### B. `whois`
Installed via `whois`:
```bash
# Query domain registrar
whois target.com | grep -E "Creation Date|Registry Expiry|Registrar:|Name Server"

# Query IP block allocation directly from ARIN/RIPE
whois 198.51.100.25 | grep -E "NetRange|OrgName|City|Country|OriginAS"
```

### C. `curl` (Safe Header & Banner Inspection)
```bash
# Fetch HTTP response headers only without downloading body
curl -s -I -L https://target.com

# Inspect SSL certificate details directly from connection
curl -vI https://target.com 2>&1 | grep -E "Server certificate|subject:|issuer:|expire date:"

# Route request through SOCKS5 proxy (Tor)
curl --socks5-hostname 127.0.0.1:9050 -s -I https://target.com
```

---

## 2. OpenSSL CLI (Deep Certificate Analysis)

```bash
# Connect to port 443 and display certificate Subject Alternative Names (SANs)
echo | openssl s_client -connect target.com:443 -servername target.com 2>/dev/null | \
  openssl x509 -noout -text | grep -A1 "Subject Alternative Name"

# Extract SHA-256 fingerprint of the remote TLS certificate
echo | openssl s_client -connect target.com:443 -servername target.com 2>/dev/null | \
  openssl x509 -noout -fingerprint -sha256
```

---

## 3. High-Value Command-Line One-Liners

### A. Extract Subdomains from Certificate Transparency (crt.sh)
```bash
curl -s "https://crt.sh/?q=%25.target.com&output=json" | \
  jq -r '.[].name_value' | \
  sed 's/\*\.//g' | \
  sort -u
```

### B. Extract All Links, Scripts & Assets from a Web Page
```bash
curl -s https://target.com | grep -Eo '(http|https)://[^/"]+' | sort -u
```

### C. Detect Missing Security Headers
```bash
curl -s -I https://target.com | grep -iE "(Strict-Transport-Security|Content-Security-Policy|X-Frame-Options|X-Content-Type-Options|Referrer-Policy)"
```

### D. Bulk Hash Generation for Evidence Preservation
```bash
find ./evidence/ -type f -exec sha256sum {} + | tee evidence_hashes.txt
```

---

## 4. Environment & Tool Installation Script (Ubuntu/Debian)

```bash
#!/usr/bin/env bash
# Install essential OSINT command line packages
sudo apt update && sudo apt install -y \
  dnsutils \
  whois \
  curl \
  wget \
  jq \
  libimage-exiftool-perl \
  whatweb \
  git \
  python3-pip \
  python3-venv \
  p7zip-full
```
