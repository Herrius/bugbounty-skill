# Nuclei Templates — Custom Template Guide

Write custom nuclei templates for recurring patterns in bug bounty.

---

## Template Structure

```yaml
id: template-id
info:
  name: Template Name
  author: your_name
  severity: high
  description: What this template detects
  tags: tag1,tag2

http:
  - method: GET
    path:
      - "{{BaseURL}}/path"
    matchers:
      - type: word
        words:
          - "match_string"
```

---

## Example: Exposed .env File

```yaml
id: exposed-env-file
info:
  name: Exposed Environment File
  author: hunter
  severity: high
  description: Detects publicly accessible .env files containing secrets
  tags: exposure,config,bugbounty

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
          - "SECRET_KEY"
          - "AWS_ACCESS"
        condition: or
    extractors:
      - type: regex
        regex:
          - '(?i)(password|secret|key|token)\s*=\s*\S+'
```

---

## Example: Open Redirect

```yaml
id: open-redirect-params
info:
  name: Open Redirect via Common Parameters
  author: hunter
  severity: medium
  tags: redirect,bugbounty

http:
  - method: GET
    path:
      - "{{BaseURL}}/?redirect=https://evil.com"
      - "{{BaseURL}}/?url=https://evil.com"
      - "{{BaseURL}}/?next=https://evil.com"
      - "{{BaseURL}}/?return=https://evil.com"
      - "{{BaseURL}}/?goto=https://evil.com"
    matchers:
      - type: regex
        part: header
        regex:
          - '(?i)location:\s*https?://evil\.com'
```

---

## Example: CORS Misconfiguration

```yaml
id: cors-misconfiguration
info:
  name: CORS Misconfiguration
  author: hunter
  severity: medium
  tags: cors,misconfiguration,bugbounty

http:
  - method: GET
    path:
      - "{{BaseURL}}"
    headers:
      Origin: "https://evil.com"
    matchers-condition: and
    matchers:
      - type: word
        part: header
        words:
          - "Access-Control-Allow-Origin: https://evil.com"
      - type: word
        part: header
        words:
          - "Access-Control-Allow-Credentials: true"
```

---

## Matcher Types

| Type | Usage |
|---|---|
| `status` | Match HTTP status codes |
| `word` | Match exact strings in response |
| `regex` | Match regex patterns |
| `size` | Match response size |
| `binary` | Match binary patterns |
| `dsl` | Custom DSL expressions |

## Extractor Types

| Type | Usage |
|---|---|
| `regex` | Extract with regex groups |
| `kval` | Extract key-value pairs from headers |
| `json` | Extract from JSON responses |
| `xpath` | Extract from HTML/XML |

---

## Running Custom Templates

```bash
# Single template
nuclei -u https://target.com -t ~/templates/custom-env.yaml

# Template directory
nuclei -l live.txt -t ~/templates/ -severity high,critical

# Mix custom + built-in
nuclei -l live.txt -t ~/templates/ -t cves/ -severity high
```

---

## Tips

- Keep custom templates in `~/nuclei-templates-custom/`
- Test templates on known-vulnerable targets before using in production
- Use extractors to pull specific data (version numbers, keys)
- Combine `matchers-condition: and` for precision, `or` for breadth
- Share templates with the community via pull requests to nuclei-templates repo
