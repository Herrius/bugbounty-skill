# Recon Pipeline — Automated Reconnaissance Workflow

Structured reconnaissance pipeline for bug bounty hunting. Automate the boring, focus manual effort where it matters.

---

## Pipeline Overview

```
Target Domain
    │
    ├── Phase 1: Subdomain Discovery
    │       subfinder + amass + crt.sh
    │       → subs.txt (unique subdomains)
    │
    ├── Phase 2: HTTP Probing
    │       httpx (alive hosts, status, tech)
    │       → live.txt (responsive hosts)
    │
    ├── Phase 3: URL Harvesting
    │       gau + waybackurls
    │       → urls.txt (historical endpoints)
    │
    ├── Phase 4: Web Crawling
    │       katana (depth 3, JS parsing)
    │       → crawled.txt (discovered URLs)
    │
    ├── Phase 5: Content Discovery
    │       ffuf + dirsearch
    │       → dirs.txt (hidden paths)
    │
    ├── Phase 6: Vulnerability Scanning
    │       nuclei (templates)
    │       → vulns.txt (potential findings)
    │
    └── Phase 7: Pattern Matching
            gf patterns
            → potential_xss.txt, potential_sqli.txt, etc.
```

---

## Phase 1: Subdomain Discovery

### Multiple sources for maximum coverage

```bash
# Subfinder — fast passive enumeration
subfinder -d target.com -all -recursive -o subfinder.txt

# Amass — deep DNS mapping
amass enum -passive -d target.com -o amass.txt

# Certificate Transparency
curl -s "https://crt.sh/?q=%.target.com&output=json" | jq -r '.[].name_value' | sed 's/\*\.//g' | sort -u > crt.txt

# Merge and deduplicate
cat subfinder.txt amass.txt crt.txt | sort -u > subs.txt
echo "[+] Found $(wc -l < subs.txt) unique subdomains"
```

### DNS resolution filter
```bash
# Resolve only valid subdomains
cat subs.txt | dnsx -silent -o resolved.txt
```

---

## Phase 2: HTTP Probing

```bash
# Probe with full details
cat resolved.txt | httpx \
    -title \
    -status-code \
    -tech-detect \
    -content-length \
    -follow-redirects \
    -threads 50 \
    -o live.txt

# Filter interesting status codes
cat live.txt | grep "403\|401\|500\|301" > interesting_codes.txt
```

### What to look for
- **403 Forbidden**: Potential bypass opportunities
- **401 Unauthorized**: Authentication required — test for misconfig
- **500 Internal Error**: Application errors revealing debug info
- **301/302 Redirects**: Potential open redirect chains

---

## Phase 3: URL Harvesting

```bash
# GetAllURLs — AlienVault, Wayback, Common Crawl
gau target.com --threads 5 --o gau.txt

# Wayback URLs
cat subs.txt | waybackurls > wayback.txt

# Merge
cat gau.txt wayback.txt | sort -u > urls.txt
echo "[+] Found $(wc -l < urls.txt) unique URLs"
```

### Filter valuable endpoints
```bash
# JavaScript files (may contain API keys, endpoints)
cat urls.txt | grep "\.js$" | sort -u > js_files.txt

# API endpoints
cat urls.txt | grep -iE "/api/|/v[0-9]/" | sort -u > api_endpoints.txt

# Files with parameters (testing targets)
cat urls.txt | grep "?" | sort -u > parameterized.txt

# Potentially sensitive files
cat urls.txt | grep -iE "\.env|\.config|\.yml|\.json|\.xml|\.bak|\.old|\.sql" > sensitive_files.txt
```

---

## Phase 4: Web Crawling

```bash
# Katana — next-gen crawler with JS rendering
cat live.txt | katana \
    -d 3 \
    -jc \
    -kf \
    -ef css,png,jpg,gif,svg,woff,ttf \
    -o crawled.txt

# Extract unique endpoints
cat crawled.txt | sort -u > unique_crawled.txt
```

### JavaScript analysis
```bash
# Download JS files
cat js_files.txt | xargs -I{} wget -q {} -P js_downloads/

# Search for secrets in JS
grep -rEi "(api_key|apikey|secret|token|password|aws_access)" js_downloads/

# Extract endpoints from JS
cat js_downloads/*.js | grep -oE '"\/[a-zA-Z0-9_/.-]+"' | sort -u > js_endpoints.txt
```

---

## Phase 5: Content Discovery

```bash
# ffuf — fast fuzzing
ffuf -u https://target.com/FUZZ \
    -w /usr/share/seclists/Discovery/Web-Content/common.txt \
    -mc 200,301,302,403 \
    -t 50 \
    -o ffuf_results.json \
    -of json

# Recursive discovery on interesting directories
ffuf -u https://target.com/api/FUZZ \
    -w /usr/share/seclists/Discovery/Web-Content/api/api-endpoints.txt \
    -mc 200,301,302 \
    -t 30

# Virtual host discovery
ffuf -u https://target.com \
    -H "Host: FUZZ.target.com" \
    -w /usr/share/seclists/Discovery/DNS/subdomains-top1million-5000.txt \
    -fs <default_response_size>
```

---

## Phase 6: Vulnerability Scanning

```bash
# Nuclei — comprehensive scan
cat live.txt | nuclei \
    -t cves/ \
    -t misconfiguration/ \
    -t exposures/ \
    -t technologies/ \
    -t default-logins/ \
    -severity critical,high,medium \
    -o nuclei_results.txt

# Targeted scans
cat live.txt | nuclei -t takeovers/ -o takeover_results.txt
cat live.txt | nuclei -tags cors -o cors_results.txt
```

---

## Phase 7: Pattern Matching

```bash
# XSS candidates
cat urls.txt | gf xss | sort -u > potential_xss.txt

# SQL Injection candidates
cat urls.txt | gf sqli | sort -u > potential_sqli.txt

# SSRF candidates
cat urls.txt | gf ssrf | sort -u > potential_ssrf.txt

# Open redirect candidates
cat urls.txt | gf redirect | sort -u > potential_redirects.txt

# LFI candidates
cat urls.txt | gf lfi | sort -u > potential_lfi.txt

# IDOR candidates (numeric IDs in URLs)
cat urls.txt | gf idor | sort -u > potential_idor.txt
```

---

## Full One-Liner Pipeline

```bash
# Complete pipeline in one shot
export TARGET="target.com"
mkdir -p recon/$TARGET && cd recon/$TARGET && \
subfinder -d $TARGET -o subs.txt && \
cat subs.txt | httpx -o live.txt && \
gau $TARGET > urls.txt && \
cat live.txt | katana -d 3 -o crawled.txt && \
cat live.txt | nuclei -severity critical,high -o vulns.txt && \
cat urls.txt | gf xss > xss.txt && \
cat urls.txt | gf sqli > sqli.txt && \
echo "[+] Recon complete for $TARGET"
```

---

## Output Organization

```
recon/
└── target.com/
    ├── subs.txt              # All discovered subdomains
    ├── live.txt              # Alive HTTP hosts
    ├── urls.txt              # Historical URLs
    ├── crawled.txt           # Crawled URLs
    ├── js_files.txt          # JavaScript files
    ├── api_endpoints.txt     # API endpoints
    ├── sensitive_files.txt   # Potentially sensitive files
    ├── nuclei_results.txt    # Vulnerability scan results
    ├── potential_xss.txt     # XSS candidates
    ├── potential_sqli.txt    # SQLi candidates
    ├── potential_ssrf.txt    # SSRF candidates
    └── potential_idor.txt    # IDOR candidates
```

---

## Continuous Monitoring

Set up a cron job to detect new subdomains:

```bash
# Run daily at 2 AM
0 2 * * * /path/to/scripts/subdomain_monitor.py target.com
```

New subdomains = new untested code = new bugs. Monitor your top targets weekly.
