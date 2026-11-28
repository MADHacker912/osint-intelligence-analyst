# Domain Intelligence, DNS & Certificate Transparency

## 1. Domain Registration & RDAP / WHOIS
- **WHOIS Protocol**: Traditional text-based protocol (RFC 3912, Port 43) queryable via CLI `whois target.com`.
- **RDAP (Registration Data Access Protocol)**: The modern RESTful replacement (RFC 7480-7484) returning structured JSON. Contains registrar info, abuse contact, status codes (e.g., `clientTransferProhibited`), and authoritative registry URLs.
- **GDPR & Privacy Redaction**: Since 2018, WHOIS records are heavily redacted ("Data Protected", "Withheld for Privacy").
- **Historical WHOIS**: Tools like SecurityTrails, DomainTools, and WhoisXML maintain snapshots from pre-GDPR eras. Analyzing historical records frequently unmasks original registrants, private emails, phone numbers, and physical addresses before privacy proxy services were enabled.

---

## 2. DNS Architecture & Record Analysis

Every DNS record type serves a specific architectural role that reveals intelligence:

| Record Type | Primary Architectural Purpose | Intelligence Value |
| :--- | :--- | :--- |
| **A / AAAA** | Maps hostname to IPv4 / IPv6 address | Reveals hosting provider, CDN usage, server geographic location |
| **CNAME** | Canonical name / alias | Identifies third-party SaaS dependencies (Shopify, Zendesk, AWS S3, Heroku) |
| **MX** | Mail exchange servers | Unmasks email security gateway (Proofpoint, Mimecast, Google Workspace, Microsoft 365) |
| **TXT** | Text strings (SPF, DKIM, domain verification) | Exposes third-party integrations (Stripe, Mailgun, Atlassian, Google, Hubspot verification tokens) |
| **SOA** | Start of Authority | Contains admin email, zone serial number (increments indicate recent DNS updates) |
| **NS** | Authoritative nameservers | Indicates DNS provider (Cloudflare, Route53, self-hosted BIND) |
| **CAA** | Certificate Authority Authorization | Restricts which CAs can issue SSL certificates for the domain |
| **PTR** | Pointer record (Reverse DNS) | Validates whether an IP resolves back to the expected hostname |

### DNS Inspection CLI Commands:
```bash
# Query all standard records
dig target.com ANY +noall +answer

# Query specific records directly from authoritative nameservers
dig @8.8.8.8 target.com TXT +short

# Reverse DNS lookup (IP to hostname)
dig -x 198.51.100.25 +short

# Check for DNS Zone Transfer (AXFR) misconfiguration
dig axfr @ns1.target.com target.com
```

---

## 3. Certificate Transparency (CT) Logs
Certificate Transparency (RFC 6962) requires Certificate Authorities (CAs) to publicly log every issued SSL/TLS certificate to append-only, tamper-evident Merkle trees.

### Why CT Logs are Essential for OSINT:
- **Immediate Subdomain Discovery**: Whenever a dev team provisions an SSL cert for `staging.internal.target.com` or `vpn-portal.target.com`, it is logged publicly within minutes—even if DNS is private!
- **Historical Timeline**: View certificate renewal cycles, CA migrations (e.g., DigiCert to Let's Encrypt), and SAN (Subject Alternative Names).

### Querying CT Logs:
- **crt.sh**: Web interface and PostgreSQL interface (`crt.sh/?q=%25.target.com`).
- **Command-line Query via Curl & JQ**:
```bash
curl -s "https://crt.sh/?q=%25.target.com&output=json" | \
  jq -r '.[].name_value' | \
  sed 's/\*\.//g' | \
  sort -u
```

---

## 4. Passive DNS (pDNS)
Passive DNS records the historical resolution of hostnames to IP addresses over time, captured by sensor networks without querying target nameservers.

### Key Use Cases:
- **Origin IP Unmasking**: Find the server's real IP prior to placing the domain behind Cloudflare or Akamai.
- **Co-hosted Infrastructure**: Uncover malicious domains hosted on the same IP address during the same timeframe.
- **Domain Flipping & Fast Flux**: Detect cybercriminal domains rapidly shifting IP resolutions across bulletproof hosts.
