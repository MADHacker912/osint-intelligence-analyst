# Advanced Search Techniques & Dorking

## 1. Search Engine Architecture & Indexing Fundamentals
Search engines do not search the live web in real time; they search pre-computed, inverted indexes compiled by web crawlers.
- **Index Latency**: New pages or deleted pages take hours to months to update.
- **Personalization Bubble**: Search algorithms personalize results based on user IP, browser cookies, and search history. For research, use clean containers or neutral search engines (DuckDuckGo, Brave, Startpage).
- **Robots.txt Constraints**: Search engines respect `robots.txt`. Sensitive directories excluded from indexing might still exist on the live server.

---

## 2. Advanced Google Dorking Operators

| Operator | Function | Example Query | Practical OSINT Application |
| :--- | :--- | :--- | :--- |
| `site:` | Restricts results to a domain or TLD | `site:gov.* filetype:pdf` | Search across specific sectors or TLDs |
| `filetype:` / `ext:` | Matches specific file extensions | `site:target.com filetype:xlsx` | Locate leaked spreadsheets, configs, credentials |
| `intitle:` / `allintitle:` | Words in the HTML `<title>` tag | `intitle:"index of /" "backup"` | Discover directory listing vulnerabilities |
| `inurl:` / `allinurl:` | Terms appearing in the URL path | `inurl:/wp-content/uploads/` | Find direct media/document repositories |
| `intext:` / `allintext:` | Terms located in the body text | `site:pastebin.com "target.com" password` | Detect third-party credential leaks |
| `cache:` | Retrieves Google's cached snapshot | `cache:target.com/page` | View recently removed or modified content |
| `related:` | Finds semantically similar websites | `related:target.com` | Uncover competitors, partners, or affiliate rings |
| `AROUND(n)` | Proximity search (within *n* words) | `"target company" AROUND(4) "confidential"` | Pinpoint closely linked mentions |

---

## 3. High-Value Investigative Dork Patterns

### A. Exposed Sensitive Files & Backups
```
site:target.com (ext:sql | ext:env | ext:cfg | ext:conf | ext:bak | ext:log | ext:old)
site:target.com inurl:gitlab OR inurl:github OR inurl:bitbucket
site:target.com filetype:pdf "internal use only" OR "confidential" OR "not for distribution"
```

### B. Open Directory Listings
```
intitle:"index of /" "parent directory" (site:target.com | "target.com")
intitle:"index of /" (backup.zip | dump.sql | config.php.bak | id_rsa)
```

### C. Admin Portals & Unauthenticated Dashboards
```
site:target.com inurl:(login | admin | dashboard | portal | cpanel | webmail)
site:target.com intext:"powered by Grafana" OR intext:"powered by Kibana"
```

---

## 4. Multi-Engine Variations & Speciality Search

### A. Yandex
- Superior facial recognition and reverse-image algorithms across Eastern European, Central Asian, and Russian domains.
- Less aggressive filtering on historical and unindexed web content.

### B. Bing
- Supports `ip:` operator to discover other sites hosted on a shared IP address: `ip:198.51.100.25`.
- Supports `contains:` operator for targeting specific media types: `site:target.com contains:pdf`.

### C. DuckDuckGo / Brave Search
- Do not track search history or build algorithmic filter bubbles.
- High utility for clean baseline searches and verification.

---

## 5. Public Code & Document Repositories

### GitHub Search
- Query: `org:TargetOrg filename:.env OR filename:credentials`
- Query: `"target.com" AND ("apikey" OR "secret_key" OR "private_key" OR "Bearer")`
- Commit history review: Check commit diffs for keys removed in later commits (`git log -p`).

### Public S3 Buckets & Cloud Storage
- GrayhatWarfare (`grayhatwarfare.com`): Search indexed open Amazon S3 buckets, Azure Blobs, and Google Cloud Storage buckets.
- Google dork: `site:s3.amazonaws.com "target-brand"` or `site:storage.googleapis.com "target-brand"`.
