# Subfinder & Amass — Subdomain Enumeration

Passive and active subdomain discovery. The foundation of every bug bounty recon.

---

## Subfinder

Fast passive subdomain enumeration using multiple sources.

### Installation
```bash
go install -v github.com/projectdiscovery/subfinder/v2/cmd/subfinder@latest
```

### Basic Usage
```bash
# Single domain
subfinder -d target.com -o subs.txt

# All sources + recursive
subfinder -d target.com -all -recursive -o subs.txt

# Multiple domains
subfinder -dL domains.txt -o subs.txt

# Silent mode (clean output for piping)
subfinder -d target.com -silent | httpx
```

### Key Flags
| Flag | Description |
|---|---|
| `-d` | Target domain |
| `-dL` | File with list of domains |
| `-o` | Output file |
| `-all` | Use all sources (slower, more complete) |
| `-recursive` | Recursive enumeration on found subdomains |
| `-silent` | Clean output for piping |
| `-sources` | Comma-separated list of sources to use |
| `-t` | Number of threads (default 10) |
| `-timeout` | Timeout in seconds |
| `-nW` | Remove wildcard subdomains |

### Provider Configuration
Create `~/.config/subfinder/provider-config.yaml`:
```yaml
censys:
  - ac_key:as_secret
shodan:
  - api_key
securitytrails:
  - api_key
virustotal:
  - api_key
```

Free API keys significantly increase results.

---

## Amass

Deep DNS mapping and subdomain enumeration with multiple techniques.

### Installation
```bash
go install -v github.com/owasp-amass/amass/v4/...@master
```

### Basic Usage
```bash
# Passive enumeration (no direct contact with target)
amass enum -passive -d target.com -o amass.txt

# Active enumeration (includes DNS brute-forcing)
amass enum -active -d target.com -o amass.txt

# Intel mode — discover root domains from org name
amass intel -org "Target Corp" -o roots.txt

# With brute-forcing
amass enum -brute -d target.com -o amass.txt
```

### Key Flags
| Flag | Description |
|---|---|
| `-passive` | No direct DNS queries to target |
| `-active` | Includes DNS zone transfers and brute-force |
| `-brute` | Enable DNS brute-forcing |
| `-d` | Target domain |
| `-o` | Output file |
| `-rf` | Resolver file |
| `-timeout` | Minutes before timeout |

---

## Combined Pipeline

```bash
# Maximum coverage
subfinder -d target.com -all -o subfinder.txt
amass enum -passive -d target.com -o amass.txt
curl -s "https://crt.sh/?q=%.target.com&output=json" | jq -r '.[].name_value' | sed 's/\*\.//g' > crt.txt

# Merge and deduplicate
cat subfinder.txt amass.txt crt.txt | sort -u > subs.txt
echo "[+] Total unique subdomains: $(wc -l < subs.txt)"
```

---

## One-Liner Patterns

```bash
# Quick enum → probe → screenshot pipeline
subfinder -d target.com -silent | httpx -silent | gowitness file -f -

# Enum → probe with tech detection
subfinder -d target.com -silent | httpx -title -status-code -tech-detect

# Find subdomains with specific tech
subfinder -d target.com -silent | httpx -tech-detect | grep -i "wordpress\|php\|laravel"
```

---

## Tips

- Always run subfinder with `-all` for bug bounty — completeness matters
- Use amass in passive mode first; active mode may trigger WAF alerts
- Free API keys for censys, shodan, and securitytrails boost results 3-5x
- Run crt.sh separately — it often finds subdomains others miss
- Deduplicate before piping to httpx to avoid redundant probing
- Save raw output from each tool separately for debugging
