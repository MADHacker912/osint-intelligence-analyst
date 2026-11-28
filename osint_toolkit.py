#!/usr/bin/env python3
"""
OSINT Intelligence Analyst - Passive Reconnaissance & Verification Toolkit
Author: Saksham Gupta (MADHacker912)
License: MIT
Standard library only: Zero third-party dependencies required.
"""

import argparse
import hashlib
import json
import socket
import ssl
import sys
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone

BANNER = r"""
   ___  ____ ___ _   _ _____     _             _           _   
  / _ \/ ___|_ _| \ | |_   _|   / \   _ __   __ _| |_   _ ___| |_ 
 | | | \___ \| ||  \| | | |    / _ \ | '_ \ / _` | | | | / __| __|
 | |_| |___) | || |\  | | |   / ___ \| | | | (_| | | |_| \__ \ |_ 
  \___/|____/___|_| \_| |_|  /_/   \_\_| |_|\__,_|_|\__, |___/\__|
                                                    |___/         
  [ Professional OSINT & Defensive Reconnaissance Toolkit v1.0 ]
"""

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}


def log_section(title: str):
    print(f"\n\033[1;36m[+] {title}\033[0m")
    print("\033[90m" + "-" * 60 + "\033[0m")


def log_sub(key: str, val: str):
    print(f"  \033[1;32m>\033[0m \033[1m{key:<22}\033[0m: {val}")


def calculate_hash(file_path: str):
    log_section(f"Evidence Hashing (Chain of Custody): {file_path}")
    try:
        sha256 = hashlib.sha256()
        with open(file_path, "rb") as f:
            for chunk in iter(lambda: f.read(65536), b""):
                sha256.update(chunk)
        digest = sha256.hexdigest()
        now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
        log_sub("Timestamp (UTC)", now)
        log_sub("Target File", file_path)
        log_sub("SHA-256 Checksum", f"\033[1;33m{digest}\033[0m")
        print(f"\n  [Evidence Log Entry]")
        print(f"  | Item | {now} | {file_path} | SHA-256:{digest} | Verified Intact |")
    except Exception as e:
        print(f"\033[1;31m[-] Error hashing file:\033[0m {e}")


def query_doh(domain: str, record_type: str = "A"):
    """Query Cloudflare DNS over HTTPS for passive DNS discovery."""
    url = f"https://cloudflare-dns.com/dns-query?name={urllib.parse.quote(domain)}&type={record_type}"
    req = urllib.request.Request(
        url, headers={**HEADERS, "Accept": "application/dns-json"}
    )
    try:
        with urllib.request.urlopen(req, timeout=5) as response:
            data = json.loads(response.read().decode())
            return data.get("Answer", [])
    except Exception:
        return []


def passive_dns_audit(domain: str):
    log_section(f"Authoritative & Passive DNS Records: {domain}")
    record_types = ["A", "AAAA", "MX", "TXT", "NS", "SOA"]
    found_any = False
    for rtype in record_types:
        answers = query_doh(domain, rtype)
        if answers:
            found_any = True
            for ans in answers:
                log_sub(f"{rtype} Record", ans.get("data", ""))

    # Direct resolution fallback
    if not found_any:
        try:
            ip = socket.gethostbyname(domain)
            log_sub("Resolved A (Socket)", ip)
        except Exception as e:
            print(f"  [-] Unable to resolve IP: {e}")


def crt_sh_subdomains(domain: str):
    log_section(f"Certificate Transparency Logs (crt.sh): {domain}")
    clean_domain = domain.lower().strip()
    url = f"https://crt.sh/?q=%25.{urllib.parse.quote(clean_domain)}&output=json"
    req = urllib.request.Request(url, headers=HEADERS)
    try:
        with urllib.request.urlopen(req, timeout=10) as response:
            data = json.loads(response.read().decode())
            subdomains = set()
            for entry in data:
                names = entry.get("name_value", "").split("\n")
                for n in names:
                    n = n.strip().lstrip("*.")
                    if n and n.endswith(clean_domain):
                        subdomains.add(n)
            sorted_subs = sorted(list(subdomains))
            log_sub("Unique Subdomains Found", str(len(sorted_subs)))
            for sub in sorted_subs[:25]:
                print(f"    • {sub}")
            if len(sorted_subs) > 25:
                print(f"    \033[90m... and {len(sorted_subs) - 25} more subdomains.\033[0m")
    except Exception as e:
        print(f"  [-] crt.sh query timed out or unavailable: {e}")


def http_headers_audit(target: str):
    if not target.startswith("http://") and not target.startswith("https://"):
        target = f"https://{target}"
    log_section(f"HTTP Response & Defensive Security Headers: {target}")

    req = urllib.request.Request(target, headers=HEADERS, method="HEAD")
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE

    try:
        with urllib.request.urlopen(req, context=ctx, timeout=8) as response:
            headers = dict(response.headers)
            log_sub("HTTP Status", f"{response.status} {response.reason}")
            log_sub("Server Signature", headers.get("Server", "Not Disclosed"))
            log_sub("Powered By", headers.get("X-Powered-By", "Not Disclosed"))

            defensive_headers = {
                "Strict-Transport-Security": "HSTS Enforced",
                "Content-Security-Policy": "CSP Defined",
                "X-Frame-Options": "Clickjacking Protection",
                "X-Content-Type-Options": "MIME Sniffing Protection",
                "Referrer-Policy": "Referrer Leaks Controlled",
            }
            print("\n  [Defensive Header Posture]")
            for header, label in defensive_headers.items():
                if header in headers:
                    print(f"    \033[1;32m[✓ PRESENT]\033[0m {header} ({label})")
                else:
                    print(f"    \033[1;31m[✗ MISSING]\033[0m {header} ({label})")
    except Exception as e:
        print(f"  [-] Failed to inspect HTTP headers: {e}")


def generate_dorks(domain: str):
    log_section(f"Targeted Google Dorks Generator: {domain}")
    dorks = [
        ("Exposed Backups & Configs", f'site:{domain} (ext:sql | ext:env | ext:cfg | ext:bak | ext:log)'),
        ("Directory Indexing", f'site:{domain} intitle:"index of /"'),
        ("Admin & Portal Logins", f'site:{domain} inurl:(login | admin | portal | dashboard)'),
        ("Public Sensitive Documents", f'site:{domain} filetype:pdf ("confidential" | "internal use only")'),
        ("Third-Party Code References", f'site:pastebin.com OR site:github.com "{domain}" (key | secret | token)'),
    ]
    for category, dork in dorks:
        print(f"\n  \033[1m[{category}]\033[0m")
        print(f"  \033[1;33m{dork}\033[0m")


def main():
    print(BANNER)
    parser = argparse.ArgumentParser(description="OSINT Intelligence Analyst CLI Toolkit")
    subparsers = parser.add_subparsers(dest="command", required=True)

    # Domain recon
    p_domain = subparsers.add_parser("domain", help="Comprehensive passive domain & DNS intelligence")
    p_domain.add_argument("target", help="Target domain (e.g., example.com)")

    # Headers
    p_headers = subparsers.add_parser("headers", help="Analyze web server and defensive security headers")
    p_headers.add_argument("url", help="Target URL or domain")

    # Dorks
    p_dorks = subparsers.add_parser("dorks", help="Generate precision Google dork queries for target")
    p_dorks.add_argument("target", help="Target domain")

    # Hash
    p_hash = subparsers.add_parser("hash", help="Compute SHA-256 evidence hash for chain of custody")
    p_hash.add_argument("file", help="Path to evidence file")

    args = parser.parse_args()

    if args.command == "domain":
        clean = args.target.replace("http://", "").replace("https://", "").split("/")[0]
        passive_dns_audit(clean)
        crt_sh_subdomains(clean)
        http_headers_audit(clean)
        generate_dorks(clean)
    elif args.command == "headers":
        http_headers_audit(args.url)
    elif args.command == "dorks":
        clean = args.target.replace("http://", "").replace("https://", "").split("/")[0]
        generate_dorks(clean)
    elif args.command == "hash":
        calculate_hash(args.file)


if __name__ == "__main__":
    main()
