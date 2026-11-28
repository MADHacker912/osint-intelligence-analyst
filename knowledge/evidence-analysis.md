# Digital Evidence Handling & Epistemic Standards

## 1. Defensible Evidence Principles
For an OSINT investigation to be defensible in legal, corporate, or investigative settings, evidence must satisfy four criteria:
1. **Authenticity**: Proof that the evidence is what it purports to be and has not been fabricated.
2. **Integrity**: Proof that the evidence has not been altered or tampered with since acquisition.
3. **Reproducibility**: Any independent investigator following the documented methodology must be able to achieve the same result.
4. **Traceability**: A documented chain of custody from original public capture to final report presentation.

---

## 2. Chain of Custody & Hash Calculation

Whenever acquiring digital artifacts (web pages, files, images, PDFs, PCAPs):

### Step 1: Compute Cryptographic Hash
Immediately generate SHA-256 hash upon download:
```bash
sha256sum artifact_evidence.png
# Output: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```
Store this hash in your evidence log. If the hash ever changes, the file has been altered and is no longer defensible.

### Step 2: Write-Protect Original Artifacts
- Save original files with read-only permissions (`chmod 444 artifact_evidence.png`).
- Perform analysis and processing solely on working duplicates, never on the master copy.

---

## 3. Timestamping & Archival Preservation

Web pages are transient; targets delete accounts, modify posts, and scrub domains once alerted.

### A. Web Archiving Services
- **Internet Archive Wayback Machine (`web.archive.org/save/<URL>`)**: Captures HTML, CSS, images, and server headers. Generates timestamped snapshot URLs (`web.archive.org/web/YYYYMMDDhhmmss/<URL>`).
- **Archive.today (`archive.ph` / `archive.is`)**: Exceptional capture fidelity for JavaScript-heavy pages, paywalls, and dynamic social media content. Generates cryptographic shortlinks.

### B. Full-Page Contextual Capture
When taking screenshots:
- Include the browser address bar displaying the complete URL.
- Include the system operating system clock showing exact date, time, and timezone.
- Capture full-page scrolling captures rather than cropped snippets to preserve UI context.

---

## 4. Avoiding False Positives: Entity Resolution Rules

In digital investigations, identity overlap is the most frequent source of severe analytic errors:

1. **The Commonality Trap**:
   - A common handle or username (`tiger99`) does **not** belong to the same human across GitHub, Twitter, and Spotify unless corroborated by non-public matching attributes (e.g., PGP fingerprint, shared custom email domain, unique bio sentence).
2. **Multi-Tenant IP Space**:
   - An IP address hosted on DigitalOcean, AWS, or Cloudflare hosts thousands of unrelated websites simultaneously. Do **not** correlate two websites solely because they resolve to the same cloud IP.
3. **WHOIS Privacy Services**:
   - Seeing `Domains By Proxy, LLC` or `PrivacyProtect.org` on two domains means both domains utilize the same privacy registrar service—it does NOT mean the same individual owns them.
4. **Dynamic Resellers**:
   - An expired domain registered by an attacker today does not implicate the legitimate business that owned the domain 3 years ago. Always correlate registration dates with incident activity.
