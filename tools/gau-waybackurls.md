# gau & waybackurls — Historical URL Harvesting

Collect known URLs from public archives. Find forgotten endpoints, old parameters, and legacy features.

---

## gau (GetAllURLs)

Fetches URLs from multiple sources: Wayback Machine, Common Crawl, OTX, URLScan.

### Installation
```bash
go install github.com/lc/gau/v2/cmd/gau@latest
```

### Basic Usage
```bash
# Single domain
gau target.com > urls.txt

# With subdomains
gau --subs target.com > urls.txt

# Multiple domains
cat domains.txt | gau > urls.txt

# Specific providers only
gau --providers wayback,otx target.com > urls.txt

# Filter by extension
gau --blacklist png,jpg,gif,css,svg,woff target.com > urls.txt
```

### Key Flags
| Flag | Description |
|---|---|
| `--subs` | Include subdomains |
| `--providers` | Sources: wayback, commoncrawl, otx, urlscan |
| `--blacklist` | Exclude file extensions |
| `--threads` | Concurrency (default 1) |
| `--o` | Output file |
| `--from` | Fetch URLs from date (YYYYMM) |
| `--to` | Fetch URLs to date (YYYYMM) |

---

## waybackurls

Fetches URLs specifically from the Wayback Machine.

### Installation
```bash
go install github.com/tomnomnom/waybackurls@latest
```

### Basic Usage
```bash
# Single domain
echo "target.com" | waybackurls > wayback.txt

# Multiple domains
cat subs.txt | waybackurls > wayback.txt

# With timestamps
echo "target.com" | waybackurls -dates > wayback_dates.txt
```

---

## Filtering Valuable Results

```bash
# JavaScript files (API keys, endpoints)
cat urls.txt | grep "\.js$" | sort -u > js_files.txt

# API endpoints
cat urls.txt | grep -iE "/api/|/v[0-9]/|/graphql" | sort -u > api.txt

# URLs with parameters (injection targets)
cat urls.txt | grep "=" | sort -u > params.txt

# Sensitive files
cat urls.txt | grep -iE "\.env|\.config|\.yml|\.json|\.xml|\.sql|\.bak|\.old|\.log|\.zip" | sort -u > sensitive.txt

# Admin/internal paths
cat urls.txt | grep -iE "admin|internal|debug|test|staging|dev" | sort -u > internal.txt

# File upload endpoints
cat urls.txt | grep -iE "upload|import|file|attach" | sort -u > uploads.txt
```

---

## Pipeline Integration

```bash
# Full harvest pipeline
gau target.com --subs --blacklist png,jpg,gif,css,svg > gau.txt
cat subs.txt | waybackurls > wayback.txt
cat gau.txt wayback.txt | sort -u > all_urls.txt

# Harvest → pattern match → scan
cat all_urls.txt | gf xss | sort -u | dalfox pipe
cat all_urls.txt | gf sqli | sort -u | sqlmap --batch -m -

# Find live endpoints from historical data
cat all_urls.txt | grep "=" | sort -u | httpx -sc -mc 200 > live_params.txt
```

---

## Tips

- gau covers more sources than waybackurls alone — use both for completeness
- Use `--blacklist` to exclude static assets and reduce output noise
- Historical URLs often reveal endpoints that have been removed from the UI but still work on the server
- Old API versions (`/api/v1`) found in archives may lack security fixes present in current versions
- JavaScript files from archives may contain hardcoded API keys that are still valid
- Always verify historical URLs are still live before testing (pipe through httpx)
- Use `--from` and `--to` flags in gau to focus on specific time periods
