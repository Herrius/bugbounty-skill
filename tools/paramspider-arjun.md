# ParamSpider & Arjun — Parameter Discovery

Find hidden parameters that developers forgot to remove or document. Hidden parameters = hidden attack surface.

---

## ParamSpider

Mines parameters from web archives for a given domain.

### Installation
```bash
pip3 install paramspider
```

### Basic Usage
```bash
# Discover parameters for domain
paramspider -d target.com

# Exclude specific extensions
paramspider -d target.com -e jpg,png,gif,css,svg,js

# Output to file
paramspider -d target.com -o params.txt

# With specific placeholder
paramspider -d target.com -p "FUZZ"
```

### Key Flags
| Flag | Description |
|---|---|
| `-d` | Target domain |
| `-e` | Exclude extensions |
| `-o` | Output file |
| `-p` | Placeholder for parameter values (default: FUZZ) |
| `-s` | Include subdomains |

---

## Arjun

Active parameter discovery by fuzzing endpoints.

### Installation
```bash
pip3 install arjun
```

### Basic Usage
```bash
# Discover GET parameters
arjun -u https://target.com/endpoint

# Discover POST parameters
arjun -u https://target.com/endpoint -m POST

# JSON body parameters
arjun -u https://target.com/api/endpoint -m JSON

# Custom wordlist
arjun -u https://target.com/endpoint -w /path/to/params.txt

# Multiple URLs
arjun -i urls.txt
```

### Key Flags
| Flag | Description |
|---|---|
| `-u` | Target URL |
| `-m` | Method: GET, POST, JSON, XML |
| `-w` | Custom wordlist |
| `-i` | Input file with URLs |
| `-t` | Threads (default 2) |
| `-d` | Delay between requests |
| `--headers` | Custom headers (JSON format) |
| `-o` | Output file (JSON) |
| `--stable` | Stable mode (slower, more accurate) |

---

## Bug Bounty Patterns

```bash
# Discover hidden params on interesting endpoints
arjun -u https://target.com/api/users -m JSON -t 5

# Fuzz all endpoints from crawl
cat crawled.txt | grep -v "?" | sort -u | head -50 > endpoints.txt
arjun -i endpoints.txt -m GET -o arjun_results.json

# ParamSpider → inject test payloads
paramspider -d target.com -p "FUZZ" | sed 's/FUZZ/<script>alert(1)<\/script>/g' > xss_test.txt

# Discover params → test with gf patterns
paramspider -d target.com | gf xss > xss_params.txt
paramspider -d target.com | gf sqli > sqli_params.txt
```

---

## Pipeline Integration

```bash
# Full parameter discovery pipeline
# Step 1: Archive mining
paramspider -d target.com -o archive_params.txt

# Step 2: Active discovery on key endpoints
arjun -u https://target.com/api/search -m GET -m POST -m JSON

# Step 3: Combine with gf patterns
cat archive_params.txt | gf xss | sort -u | dalfox pipe
cat archive_params.txt | gf sqli | sort -u > sqli_targets.txt
```

---

## Tips

- ParamSpider is passive (archives), Arjun is active (fuzzing) — use both
- Hidden parameters often bypass authorization checks (e.g., `?admin=true`, `?debug=1`)
- Test discovered parameters with different values: `true/false`, `1/0`, `../`, `' OR 1=1--`
- JSON API endpoints often have undocumented parameters — Arjun with `-m JSON` finds them
- Use Arjun's `--stable` mode on production targets to avoid detection
- ParamSpider output can be directly piped to dalfox or used with gf patterns
- Common hidden params to test manually: `debug`, `test`, `admin`, `role`, `internal`, `verbose`
