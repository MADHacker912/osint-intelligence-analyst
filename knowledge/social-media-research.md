# Public Social Media & Digital Footprint Research

## 1. Ethical & Legal Boundaries
Social media intelligence (SOCMINT) involves researching publicly posted information.
- **Authorized Scope**: Auditing an organization's public exposure, verifying official spokespeople, discovering exposed company assets, investigating public fraud rings, or assessing one's own digital footprint.
- **Strict Prohibition**: Stalking, harassment, doxxing private citizens, automated scraping of private personal data, or bypassing social platform privacy controls.

---

## 2. Username Enumeration & Behavioral Profiling

Users frequently reuse unique handles across multiple web services.

### A. Enumeration Logic & Tools
- **Sherlock / Maigret / WhatsMyName**: Check for HTTP status codes (200 OK vs 404 Not Found), custom error messages, and profile page headers across 500+ platforms.
- **Handling False Positives**:
  - Common dictionary names (e.g., `alex`, `shadow`, `john`) will exist on almost every platform belonging to completely different individuals.
  - Only high-entropy, unique usernames (e.g., `ob1t0_k4z3m0n_99`) yield high-confidence correlation.
  - Corroborate by comparing profile photos, bio text, writing style, account registration dates, and linked social links.

### B. Account ID & Timestamp Analysis
- **Twitter/X**: Snowflakes IDs encode the exact millisecond of account creation.
- **Reddit**: Inspect JSON metadata by appending `.json` to public URLs (e.g., `reddit.com/user/target/about.json`) to extract exact `created_utc` timestamps and public comment histories.
- **Telegram**: Telegram IDs can be converted into approximate creation dates via public ID history databases.

---

## 3. Developer & Technical Footprints

Technical contributors inadvertently leave valuable passive traces:

### A. GitHub / GitLab OSINT
- **Commit Emails**: Look at public commit logs with `.patch`:
  `https://github.com/<user>/<repo>/commit/<commit_id>.patch`
  The header often reveals the developer's real local Git configuration email and name.
- **Gists**: Review public Gists for internal documentation, test tokens, or code snippets.
- **SSH Keys**: Download public keys via `https://github.com/<username>.keys` and search for matching comments (e.g., `user@macbook-pro.local`).

### B. PGP / GPG Key Servers
- Query public PGP keyservers (keys.openpgp.org, pgp.mit.edu):
  ```bash
  gpg --keyserver keys.openpgp.org --search-keys "target@example.com"
  ```
- Uncovers alternate aliases, secondary email addresses, and key generation dates.

---

## 4. Corporate & Organizational SOCMINT
- **LinkedIn Public Profiles**: Map organizational hierarchy, employee titles, and tech stack disclosures (e.g., job postings seeking "Senior Engineer experienced with Snowflake, Palo Alto Networks, and Okta" disclose internal security architecture).
- **Company Registry Databases**:
  - OpenCorporates (`opencorporates.com`): Global directory of incorporation records, active status, and corporate officers.
  - SEC EDGAR (`sec.gov/edgar`): Public filings (Form 10-K, 8-K) disclosing corporate subsidiaries, major acquisitions, and official physical operations.
