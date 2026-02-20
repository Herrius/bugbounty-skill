# gf Patterns — Grep-Friendly URL Pattern Matching

Filter URLs by vulnerability patterns to quickly identify testing targets.

---

## What is gf?

`gf` (by tomnomnom) matches URLs against predefined patterns to find potentially vulnerable parameters.

### Installation
```bash
go install github.com/tomnomnom/gf@latest
# Install patterns
git clone https://github.com/1ndianl33t/Gf-Patterns ~/.gf
```

---

## Built-in Patterns

```bash
# XSS candidates
cat urls.txt | gf xss

# SQL injection candidates
cat urls.txt | gf sqli

# SSRF candidates
cat urls.txt | gf ssrf

# Open redirect candidates
cat urls.txt | gf redirect

# Local file inclusion
cat urls.txt | gf lfi

# IDOR candidates (numeric IDs)
cat urls.txt | gf idor

# Debug/error parameters
cat urls.txt | gf debug_logic

# File upload endpoints
cat urls.txt | gf upload-fields
```

---

## Custom Pattern Creation

Patterns are JSON files stored in `~/.gf/`.

### Pattern format
```json
{
    "flags": "-iE",
    "patterns": [
        "pattern1",
        "pattern2"
    ]
}
```

### Custom: API Keys in URLs
File: `~/.gf/api-keys.json`
```json
{
    "flags": "-iE",
    "patterns": [
        "(api_key|apikey|api-key)=",
        "(access_token|accesstoken)=",
        "(secret|SECRET)=",
        "(token|TOKEN)=",
        "(key|KEY)=[a-zA-Z0-9]{16,}"
    ]
}
```

### Custom: JWT Tokens
File: `~/.gf/jwt.json`
```json
{
    "flags": "-E",
    "patterns": [
        "eyJ[a-zA-Z0-9_-]*\\.eyJ[a-zA-Z0-9_-]*\\.[a-zA-Z0-9_-]*"
    ]
}
```

### Custom: S3 Buckets
File: `~/.gf/s3-buckets.json`
```json
{
    "flags": "-iE",
    "patterns": [
        "[a-zA-Z0-9.-]+\\.s3\\.amazonaws\\.com",
        "s3://[a-zA-Z0-9.-]+",
        "s3\\.amazonaws\\.com/[a-zA-Z0-9.-]+"
    ]
}
```

### Custom: Sensitive Endpoints
File: `~/.gf/sensitive.json`
```json
{
    "flags": "-iE",
    "patterns": [
        "/admin",
        "/debug",
        "/internal",
        "/graphql",
        "/swagger",
        "/api-docs",
        "/.git/",
        "/.env",
        "/wp-admin",
        "/phpinfo"
    ]
}
```

---

## Pipeline Usage

```bash
# Full pattern matching pipeline
cat urls.txt | gf xss | sort -u > xss_targets.txt
cat urls.txt | gf sqli | sort -u > sqli_targets.txt
cat urls.txt | gf ssrf | sort -u > ssrf_targets.txt
cat urls.txt | gf redirect | sort -u > redirect_targets.txt

# Pipe to scanners
cat urls.txt | gf xss | dalfox pipe
cat urls.txt | gf sqli | sqlmap --batch -m -
```

---

## Tips

- Install community patterns from `1ndianl33t/Gf-Patterns` for broader coverage
- Create custom patterns for targets you hunt regularly
- Combine gf with `sort -u` to deduplicate before scanning
- gf works best on large URL datasets from gau/waybackurls
- Patterns match URL structure, not vulnerability — always verify manually
