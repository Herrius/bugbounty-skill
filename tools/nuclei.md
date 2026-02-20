# Nuclei — Template-Based Vulnerability Scanning

Fast, customizable vulnerability scanner using community-maintained templates.

---

## Installation
```bash
go install -v github.com/projectdiscovery/nuclei/v3/cmd/nuclei@latest
nuclei -update-templates  # Download latest templates
```

---

## Basic Usage

```bash
# Scan single URL
nuclei -u https://target.com -o results.txt

# Scan from list
cat live.txt | nuclei -o results.txt

# Specific template category
cat live.txt | nuclei -t cves/ -o cve_results.txt

# Multiple categories
cat live.txt | nuclei -t cves/ -t misconfiguration/ -t exposures/ -o results.txt

# Severity filter
cat live.txt | nuclei -severity critical,high -o critical_results.txt

# Tags filter
cat live.txt | nuclei -tags cors,xss,sqli -o tagged_results.txt
```

---

## Template Categories

| Category | What it Detects |
|---|---|
| `cves/` | Known CVEs with PoC |
| `misconfiguration/` | Server/app misconfigurations |
| `exposures/` | Sensitive file/data exposure |
| `technologies/` | Technology fingerprinting |
| `default-logins/` | Default credentials |
| `takeovers/` | Subdomain takeover conditions |
| `vulnerabilities/` | Generic vulnerability checks |
| `file/` | Local file analysis |

---

## Key Flags

| Flag | Description |
|---|---|
| `-t` | Template path or category |
| `-severity` | Filter by severity (info, low, medium, high, critical) |
| `-tags` | Filter by template tags |
| `-etags` | Exclude templates with these tags |
| `-rl` | Rate limit (requests per second) |
| `-c` | Concurrency (default 25) |
| `-timeout` | Request timeout |
| `-retries` | Number of retries |
| `-header` | Custom header (`-header "Authorization: Bearer TOKEN"`) |
| `-json` | JSON output |
| `-silent` | Minimal output |
| `-stats` | Show scan statistics |

---

## Bug Bounty Scan Profiles

```bash
# Quick scan — low-hanging fruit
cat live.txt | nuclei -severity critical,high -stats -o quick_results.txt

# Comprehensive scan
cat live.txt | nuclei \
    -t cves/ \
    -t misconfiguration/ \
    -t exposures/ \
    -t default-logins/ \
    -t takeovers/ \
    -severity medium,high,critical \
    -rl 50 \
    -o full_results.txt

# Takeover check
cat subs.txt | nuclei -t takeovers/ -o takeover.txt

# CORS misconfiguration
cat live.txt | nuclei -tags cors -o cors.txt

# Exposed panels and logins
cat live.txt | nuclei -tags panel,login -o panels.txt
```

---

## Writing Custom Templates

### Basic structure
```yaml
id: custom-env-exposure
info:
  name: Exposed .env File
  author: your_name
  severity: high
  description: Detects exposed .env configuration files
  tags: exposure,config

http:
  - method: GET
    path:
      - "{{BaseURL}}/.env"
    matchers-condition: and
    matchers:
      - type: status
        status:
          - 200
      - type: word
        words:
          - "DB_PASSWORD"
          - "APP_KEY"
          - "SECRET"
        condition: or
```

### Template with extractor
```yaml
id: custom-version-detect
info:
  name: Application Version Detection
  author: your_name
  severity: info
  tags: tech

http:
  - method: GET
    path:
      - "{{BaseURL}}"
    extractors:
      - type: regex
        regex:
          - 'version["\s:]+([0-9.]+)'
```

### Running custom templates
```bash
nuclei -u https://target.com -t /path/to/custom-template.yaml
nuclei -u https://target.com -t ~/custom-templates/ -severity high
```

---

## Pipeline Integration

```bash
# Recon → scan pipeline
subfinder -d target.com -silent | httpx -silent | nuclei -severity critical,high

# Scan only new subdomains
comm -23 <(sort new_subs.txt) <(sort old_subs.txt) | httpx -silent | nuclei

# Scan specific endpoints from crawl
cat crawled.txt | grep -iE "admin|login|dashboard" | nuclei -t default-logins/
```

---

## Tips

- Always use `-rl` (rate limit) to avoid triggering WAFs and bans
- Update templates weekly: `nuclei -update-templates`
- Start with `critical,high` severity — medium/low generate too much noise
- Use `-tags` for targeted scans (faster than full category scans)
- Custom templates for recurring patterns give you an edge
- Check nuclei output manually — not all findings are exploitable
- Combine with manual testing: nuclei finds leads, you verify and exploit
