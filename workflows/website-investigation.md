# Workflow: Website Investigation & Attack Surface Recon

A standard operating procedure for analyzing public website architecture, configurations, and historical artifacts.

---

## Phase 1: HTTP Response & Header Analysis
1. **Retrieve Raw Headers**:
   ```bash
   curl -s -I -L https://target.com
   ```
2. **Evaluate Defensive Headers**:
   - `Strict-Transport-Security`: Enforces HTTPS (HSTS).
   - `Content-Security-Policy (CSP)`: Discloses authorized script sources, endpoints, and third-party partners.
   - `X-Frame-Options`: Protection against clickjacking.
   - `Server` / `X-Powered-By`: Leaks server technology (e.g., `nginx/1.18.0`, `Express`, `PHP/8.1`).

---

## Phase 2: Technology Stack Fingerprinting
1. **Automated WhatWeb Scan**:
   ```bash
   whatweb -a 1 https://target.com
   ```
   - Extracts: CMS (WordPress, Drupal, Strapi), JavaScript frameworks (React, Vue, Next.js), analytics tokens (Google Tag Manager, Segment), fonts, and widgets.
2. **HTML Source Code Review**:
   - Inspect meta tags: `<meta name="generator" content="..."/>`.
   - Identify script build paths: `/static/js/main.chunk.js`, `/wp-content/themes/...`.

---

## Phase 3: Crawling Guidance & Public Manifests
1. **Robots.txt & Sitemap.xml**:
   ```bash
   curl -s https://target.com/robots.txt
   curl -s https://target.com/sitemap.xml
   ```
   - `robots.txt` explicitly lists directories the owner wished to hide from search engines (e.g., `/admin/`, `/staging/`, `/api/internal/`, `/backup/`).
2. **Security.txt (RFC 9116)**:
   ```bash
   curl -s https://target.com/.well-known/security.txt
   ```
   - Discloses official vulnerability disclosure policy, contact emails, encryption keys, and hiring pages.

---

## Phase 4: Historical Web Intelligence (Wayback Machine)
1. **Query Historical Snapshots**:
   - Use the CDX API to discover removed pages, legacy staff directories, or deprecated API endpoints:
     ```bash
     curl -s "https://web.archive.org/cdx/search/cdx?url=target.com/*&output=json&limit=1000" | jq '.[][2]' | sort -u
     ```
2. **Examine Old Contact & About Pages**:
   - Pinpoint organizational founder names, past physical office locations, and former phone numbers.

---

## Phase 5: Public File & Sensitive Document Discovery
1. **Targeted Google Dorking**:
   ```
   site:target.com (filetype:pdf | filetype:docx | filetype:xlsx | filetype:pptx)
   ```
2. **Metadata Extraction from Downloaded Documents**:
   - Run `exiftool` on public PDFs to discover author usernames, local printer names, internal file server paths, and editing software.
