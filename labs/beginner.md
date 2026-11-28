# Beginner OSINT Training Laboratories

Five foundational, hands-on laboratories focused on defensive auditing and ethical public reconnaissance.

---

## Lab 1: Personal Digital Footprint Self-Audit
- **Objective**: Audit and catalog your own public digital exposure across usernames, email domains, and public repositories.
- **Scenario**: You are conducting a personal privacy baseline audit to identify exposed credentials, leaked developer keys, or stale public accounts.
- **Tools**: Sherlock / Maigret, Google Dorking, `haveibeenpwned.com` (API or manual check).
- **Instructions**:
  1. Select your standard online username or handle.
  2. Execute a passive handle scan using Sherlock:
     ```bash
     sherlock <YOUR_HANDLE> --timeout 10 --folder-output ./audit_results/
     ```
  3. Formulate Google dorks to search for indexed documents containing your email:
     ```
     "your_email@example.com" (filetype:pdf | filetype:txt | filetype:csv)
     ```
  4. Review GitHub commit histories for inadvertently committed configuration files.
- **Expected Findings**: Identification of active accounts, forgotten profiles on obsolete platforms, and indexing status.
- **Evaluation Criteria**: Comprehensive spreadsheet listing discovered accounts, verification of active vs. stale status, and remediation checklist (deletion/hardening).
- **Lessons Learned**: Understanding how small pieces of exposed data across disparate platforms can be aggregated into a comprehensive profile.

---

## Lab 2: Public Website Architecture & Header Analysis
- **Objective**: Profile the publicly exposed configuration and security headers of a training or authorized domain.
- **Scenario**: A client requests an external posture assessment of their main public landing page (`example.com` or localhost test site).
- **Tools**: `curl`, `dig`, `whatweb`.
- **Instructions**:
  1. Retrieve raw HTTP response headers:
     ```bash
     curl -s -I -L https://example.com
     ```
  2. Check for presence of essential security headers: HSTS, CSP, X-Frame-Options, X-Content-Type-Options.
  3. Identify server software and technology stack using `whatweb`:
     ```bash
     whatweb -a 1 https://example.com
     ```
  4. Query authoritative nameservers and mail exchange records:
     ```bash
     dig example.com ANY +noall +answer
     ```
- **Expected Findings**: Identification of web server (e.g., Nginx/Apache), cloud proxies (Cloudflare), and presence/absence of defensive HTTP headers.
- **Evaluation Criteria**: Accurate inventory of server technologies, identification of information-leaking headers (e.g., `Server: Apache/2.4.41 (Ubuntu)`), and mitigation recommendations.
- **Lessons Learned**: Passive header inspection reveals significant operational security details without active scanning.

---

## Lab 3: Technology Stack Identification on a Training Web App
- **Objective**: Detect CMS platforms, front-end libraries, and analytics trackers from public HTML source.
- **Scenario**: An organization wants to inventory all third-party JavaScript dependencies running on their corporate blog.
- **Tools**: Browser DevTools, `curl`, grep, Wappalyzer.
- **Instructions**:
  1. Fetch homepage HTML:
     ```bash
     curl -s https://example.com > page.html
     ```
  2. Search for common script tags, meta generator tags, and asset paths:
     ```bash
     grep -iE "generator|wp-content|cdn|gtag|analytics" page.html
     ```
  3. Extract all third-party domains referenced in `<script src="...">` tags.
- **Expected Findings**: Accurate map of CDN endpoints, analytics trackers, and framework version numbers.
- **Evaluation Criteria**: Complete breakdown of first-party vs. third-party dependencies and evaluation of supply-chain exposure.
- **Lessons Learned**: Client-side web pages inherently disclose their third-party supply chain to all visitors.

---

## Lab 4: Historical Corporate Research via Wayback Machine
- **Objective**: Reconstruct the organizational evolution and historical staff changes of a fictional or authorized legacy company.
- **Scenario**: You are tasked with analyzing the historical development and public disclosures of an enterprise over a 5-year timeline.
- **Tools**: Internet Archive Wayback Machine (`web.archive.org`), Wayback CDX API.
- **Instructions**:
  1. Query the Wayback CDX API to retrieve snapshot timestamps:
     ```bash
     curl -s "https://web.archive.org/cdx/search/cdx?url=example.com/about*&output=json" | jq '.[][1,2]'
     ```
  2. Inspect snapshots from consecutive years (e.g., 2021, 2023, 2025).
  3. Document changes in company leadership, physical headquarters addresses, and contact emails.
- **Expected Findings**: Discovery of previous company locations, legacy executive names, and historical branding transitions.
- **Evaluation Criteria**: A structured chronological timeline documenting exact dates of website changes and verified historical points of contact.
- **Lessons Learned**: Deleting content from a live website does not remove it from public historical archives.

---

## Lab 5: Image Verification & Provenance Analysis
- **Objective**: Determine the earliest publication date, visual authenticity, and potential manipulation of a suspicious image.
- **Scenario**: A news photo has emerged on social media claiming to depict a recent event; you must verify whether it is recycled content.
- **Tools**: `exiftool`, Google Lens, TinEye, Yandex Images.
- **Instructions**:
  1. Compute the SHA-256 hash of the suspect image file.
  2. Run `exiftool` to check for embedded camera metadata, software signatures, or GPS tags.
  3. Upload the image to TinEye and sort results by "Oldest".
  4. Compare the earliest found index date with the claimed date of the recent event.
- **Expected Findings**: Identification of the original publisher, historical date of initial upload, or proof of image re-captioning.
- **Evaluation Criteria**: Clear verdict with primary source links demonstrating the original context of the photograph.
- **Lessons Learned**: TinEye and Yandex reverse search can rapidly debunk recycled imagery without complex forensic tooling.
