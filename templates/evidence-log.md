# Chain of Custody & Evidence Log

**Case / Investigation Name**: [Case Identifier]  
**Lead Investigator**: [Analyst Name / ID]  
**Master Hash Algorithm**: SHA-256  
**Storage Directory**: `/home/obito/investigations/[CASE_ID]/evidence/`  

---

## Evidence Ledger

| Item # | Timestamp (UTC) | Original Source / URL | File Name | SHA-256 Checksum | Acquisition Method | Storage Path | Verification Status |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **EV-001** | 2026-11-28 07:30:15 | `https://target.com/index.html` | `target_home.html` | `a1b2c3d4...` | `curl -sSL` | `evidence/raw/` | Verified Intact |
| **EV-002** | 2026-11-28 07:32:00 | `https://target.com/favicon.ico` | `target_favicon.ico` | `b2c3d4e5...` | `wget -q` | `evidence/raw/` | Verified Intact |
| **EV-003** | 2026-11-28 07:35:42 | DNS SOA Record | `dns_soa_target.txt` | `c3d4e5f6...` | `dig target.com SOA` | `evidence/dns/` | Verified Intact |
| **EV-004** | 2026-11-28 07:40:11 | Wayback Machine Snapshot | `wayback_archive.png` | `d4e5f6a1...` | Full-page browser capture | `evidence/img/` | Verified Intact |

---

## Integrity Verification Protocol
1. Calculate hash immediately upon receipt:
   ```bash
   sha256sum <file> >> evidence_hashes.txt
   ```
2. Verify periodic integrity across storage:
   ```bash
   sha256sum -c evidence_hashes.txt
   ```
3. Set read-only permissions on master evidence directory:
   ```bash
   chmod -R 444 ./evidence/raw/
   ```
4. Analyst Note: Working files must be stored in `./evidence/working/` with separate derivative hashes.
