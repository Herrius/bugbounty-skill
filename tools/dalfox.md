# Dalfox — XSS Scanner and Analysis

Automated XSS vulnerability scanner with parameter analysis and payload optimization.

---

## Installation
```bash
go install github.com/hahwul/dalfox/v2@latest
```

---

## Basic Usage

```bash
# Single URL
dalfox url "https://target.com/search?q=test"

# From file
dalfox file urls_with_params.txt

# Pipe mode
cat potential_xss.txt | dalfox pipe

# With blind XSS callback
dalfox url "https://target.com/search?q=test" --blind "https://your-callback.xss.ht"
```

---

## Key Flags

| Flag | Description |
|---|---|
| `--blind` | Blind XSS callback URL |
| `--custom-payload` | File with custom XSS payloads |
| `--follow-redirects` | Follow HTTP redirects |
| `--mining-dict` | Use dictionary-based parameter mining |
| `--mining-dom` | Mine DOM-based XSS patterns |
| `--cookie` | Set cookies for auth |
| `--header` | Custom headers |
| `--proxy` | Proxy URL (Burp integration) |
| `--timeout` | Request timeout |
| `--delay` | Delay between requests (ms) |
| `--output` / `-o` | Output file |
| `--format` | Output format (plain, json) |
| `--skip-bav` | Skip basic XSS validation |
| `--waf-evasion` | Enable WAF evasion techniques |

---

## Bug Bounty Patterns

```bash
# Scan with blind XSS + WAF evasion
dalfox url "https://target.com/search?q=test" \
    --blind "https://your.xss.ht" \
    --waf-evasion \
    --follow-redirects

# Authenticated scan
dalfox url "https://target.com/profile?name=test" \
    --cookie "session=abc123" \
    --blind "https://your.xss.ht"

# Scan parameterized URLs from gf
cat potential_xss.txt | dalfox pipe --blind "https://your.xss.ht" -o xss_results.txt

# Through Burp proxy
dalfox url "https://target.com/search?q=test" --proxy http://127.0.0.1:8080
```

---

## Pipeline Integration

```bash
# Full pipeline: harvest → filter → scan
gau target.com | gf xss | sort -u | dalfox pipe -o xss_found.txt

# From katana crawl
cat crawled.txt | grep "?" | sort -u | dalfox pipe --blind "https://your.xss.ht"

# With paramspider
paramspider -d target.com | dalfox pipe
```

---

## Tips

- Always use `--blind` with your XSS Hunter or Burp Collaborator URL
- Blind XSS in admin panels = higher severity (stored XSS + privilege context)
- Use `--waf-evasion` when target has WAF (Cloudflare, Akamai, etc.)
- Dalfox finds reflected XSS well; for stored XSS, manual testing is better
- Verify findings manually before reporting — dalfox can have false positives
- Use `--delay` to avoid rate limiting and bans
- Pipe output through Burp proxy to capture full request/response for reports
