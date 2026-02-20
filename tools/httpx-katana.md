# httpx & Katana — HTTP Probing and Web Crawling

Probe live hosts and crawl web applications for endpoint discovery.

---

## httpx

Fast HTTP toolkit for probing alive hosts with detailed fingerprinting.

### Installation
```bash
go install -v github.com/projectdiscovery/httpx/cmd/httpx@latest
```

### Basic Usage
```bash
# Probe subdomain list
cat subs.txt | httpx -o live.txt

# Full fingerprinting
cat subs.txt | httpx -title -status-code -tech-detect -content-length -follow-redirects -o live.txt

# Single URL
echo "target.com" | httpx -title -status-code
```

### Key Flags
| Flag | Description |
|---|---|
| `-title` | Show page title |
| `-status-code` / `-sc` | Show HTTP status code |
| `-tech-detect` / `-td` | Detect technologies (Wappalyzer) |
| `-content-length` / `-cl` | Show response content length |
| `-follow-redirects` / `-fr` | Follow HTTP redirects |
| `-threads` / `-t` | Concurrency (default 50) |
| `-mc` | Match status codes (e.g., `-mc 200,301`) |
| `-fc` | Filter status codes (e.g., `-fc 404`) |
| `-match-string` / `-ms` | Match response body string |
| `-filter-string` / `-fs` | Filter response body string |
| `-json` / `-j` | JSON output |
| `-cdn` | Show CDN detection |
| `-web-server` / `-ws` | Show web server |
| `-ip` | Show IP address |
| `-cname` | Show CNAME records |

### Bug Bounty Patterns

```bash
# Find interesting status codes
cat subs.txt | httpx -sc -fc 404 | grep -E "403|401|500|503"

# Find specific technologies
cat subs.txt | httpx -td | grep -i "wordpress\|joomla\|drupal"

# Find login pages
cat subs.txt | httpx -title | grep -i "login\|sign in\|admin\|dashboard"

# Find large responses (potential data exposure)
cat subs.txt | httpx -cl | sort -t' ' -k2 -rn | head -20
```

---

## Katana

Next-generation web crawler with JavaScript rendering support.

### Installation
```bash
go install -v github.com/projectdiscovery/katana/cmd/katana@latest
```

### Basic Usage
```bash
# Crawl single URL
katana -u https://target.com -d 3 -o crawled.txt

# Crawl from list
cat live.txt | katana -d 3 -o crawled.txt

# With JS parsing and known file detection
cat live.txt | katana -d 3 -jc -kf -o crawled.txt
```

### Key Flags
| Flag | Description |
|---|---|
| `-u` | Target URL |
| `-d` | Crawl depth (default 3) |
| `-jc` | Enable JavaScript crawling |
| `-kf` | Detect known files (robots.txt, sitemap.xml, etc.) |
| `-ef` | Exclude extensions (`-ef css,png,jpg,gif,svg`) |
| `-f` | Field to output (url, path, fqdn, rdn, rurl) |
| `-hl` | Headless mode (full browser rendering) |
| `-ct` | Crawl timeout |
| `-c` | Concurrency |
| `-scope` | Crawl scope (dn, rdn, fqdn) |

### Bug Bounty Patterns

```bash
# Crawl excluding static assets
cat live.txt | katana -d 3 -jc -kf -ef css,png,jpg,gif,svg,woff,ttf,ico -o crawled.txt

# Extract only URLs with parameters
cat live.txt | katana -d 3 -jc | grep "?" | sort -u > parameterized.txt

# Extract API endpoints
cat live.txt | katana -d 3 -jc | grep -iE "/api/|/v[0-9]/" | sort -u > api.txt

# Headless crawl for JS-heavy SPAs
katana -u https://target.com -d 3 -hl -jc -o spa_crawled.txt
```

---

## Combined Pipeline

```bash
# Full pipeline: subs → probe → crawl → extract
cat subs.txt | httpx -silent -o live.txt && \
cat live.txt | katana -d 3 -jc -kf -ef css,png,jpg -o crawled.txt && \
cat crawled.txt | grep "?" | sort -u > params.txt && \
echo "[+] Found $(wc -l < params.txt) parameterized URLs"
```

---

## Tips

- httpx `-follow-redirects` is essential — many subdomains redirect to main app
- Use katana `-jc` always — JavaScript parsing reveals hidden endpoints
- Exclude static file extensions to reduce noise in katana output
- For SPAs (React/Angular/Vue), use katana headless mode (`-hl`)
- Pipe httpx output directly to katana for seamless pipeline
- Save intermediate results — recon data is valuable for future hunts
