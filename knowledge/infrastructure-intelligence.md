# Internet Infrastructure & Search Engine Reconnaissance

## 1. Network Topology: IP Space, ASNs & BGP
- **Autonomous System Numbers (ASNs)**: A connected group of one or more IP prefixes run by one or more network operators with a single, clearly defined routing policy (e.g., AS13335 Cloudflare, AS16509 Amazon AWS, AS15169 Google).
- **BGP (Border Gateway Protocol)**: Routing protocol governing traffic between ASNs. BGP routing tables (`bgpview.io`, `bgp.he.net`) reveal IP ownership, prefix announcements, and upstream transit providers.
- **WHOIS for IP Ranges**: Query Regional Internet Registries (RIRs: ARIN, RIPE NCC, APNIC, LACNIC, AFRINIC) to determine netblocks, organization contact info, and reallocation ranges.

---

## 2. Infrastructure Search Engines: Shodan & Censys

Internet scanners continuously port scan the entire IPv4/IPv6 address space, grabbing banners, TLS certificates, and service configurations.

### A. Shodan Query Syntax
Shodan catalogs devices and services based on banner analysis.

| Filter | Purpose | Example |
| :--- | :--- | :--- |
| `hostname:` | Filters by hostname | `hostname:target.com` |
| `net:` | Scans within a CIDR range | `net:198.51.100.0/24` |
| `org:` | Filters by owning organization | `org:"Target Corporation"` |
| `asn:` | Targets a specific ASN | `asn:AS16509` |
| `ssl:` | Matches certificate common names | `ssl:"target.com"` |
| `ssl.cert.subject.CN:` | Exact certificate Common Name | `ssl.cert.subject.CN:target.com` |
| `http.favicon.hash:` | Matches MurmurHash3 favicon value | `http.favicon.hash:815876271` |
| `http.title:` | Matches web page title | `http.title:"Dashboard Login"` |
| `product:` | Identifies software/hardware product | `product:"Apache httpd" port:8080` |

### Favicon MurmurHash3 Calculation (Python)
Websites use custom favicons. Even if the domain or IP changes, or a login portal is hidden on a random port, its favicon hash remains identical:
```python
import codecs
import mmh3
import requests

response = requests.get('https://target.com/favicon.ico')
favicon = codecs.encode(response.content, 'base64')
hash_value = mmh3.hash(favicon)
print(f'Shodan dork: http.favicon.hash:{hash_value}')
```

### B. Censys Search Syntax
Censys provides deep TLS/SSL handshake analysis and structured protocol metadata:
- Search certificates: `services.tls.certificates.leaf_data.names: target.com`
- Search hosts by software: `services.service_name: "SSH" and location.country: "DE"`
- Search virtual hosts: `services.http.response.headers.location: "target.com"`

---

## 3. Finding Origin IP Behind WAF / CDN (Cloudflare Bypass)

Attackers and legitimate administrators frequently place sites behind Cloudflare/Fastly to obscure origin servers. Passive techniques to locate the true origin IP:

1. **Certificate Transparency / SSL Certificates**:
   - Query Censys/Shodan for certificates issued to `target.com`. The IP serving that certificate directly on port 443 without Cloudflare nameservers is often the origin host.
2. **Historical DNS Records**:
   - Inspect pDNS logs (SecurityTrails, ViewDNS.info) for the IP address assigned before nameservers switched to Cloudflare.
3. **Outbound Mail Headers**:
   - Trigger a password reset or newsletter sign-up email from the target app.
   - Inspect `Received: from` and `X-Originating-IP` headers in the raw RFC 822 email source. Mail servers often send directly from origin hosting without routing through web proxies.
4. **Subdomain Leakage**:
   - Check subdomains like `direct.target.com`, `origin.target.com`, `cpanel.target.com`, `mail.target.com`, or `dev.target.com`. Developers often leave subdomains pointing directly to origin IPs.
5. **Favicon Hash Pivoting**:
   - Compute the favicon hash of the target and query Shodan: `http.favicon.hash:<hash> -org:"Cloudflare, Inc."`.
