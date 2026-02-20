# ffuf & Dirsearch — Directory and Content Fuzzing

Discover hidden directories, files, parameters, and virtual hosts.

---

## ffuf

Fast web fuzzer with multiple modes.

### Installation
```bash
go install github.com/ffuf/ffuf/v2@latest
```

### Directory Fuzzing
```bash
# Basic directory discovery
ffuf -u https://target.com/FUZZ -w /usr/share/seclists/Discovery/Web-Content/common.txt

# With status code filter
ffuf -u https://target.com/FUZZ -w wordlist.txt -mc 200,301,302,403 -fc 404

# Recursive
ffuf -u https://target.com/FUZZ -w wordlist.txt -mc 200,301,302 -recursion -recursion-depth 2

# With extensions
ffuf -u https://target.com/FUZZ -w wordlist.txt -e .php,.html,.js,.json,.bak,.old,.txt
```

### Parameter Fuzzing
```bash
# GET parameter names
ffuf -u "https://target.com/endpoint?FUZZ=test" -w /usr/share/seclists/Discovery/Web-Content/burp-parameter-names.txt -mc 200 -fs 4242

# GET parameter values
ffuf -u "https://target.com/endpoint?id=FUZZ" -w /usr/share/seclists/Fuzzing/4-digits-0000-9999.txt

# POST parameter fuzzing
ffuf -u https://target.com/api/endpoint -X POST -d '{"FUZZ":"test"}' -H "Content-Type: application/json" -w wordlist.txt
```

### Virtual Host Discovery
```bash
ffuf -u https://target.com -H "Host: FUZZ.target.com" -w /usr/share/seclists/Discovery/DNS/subdomains-top1million-5000.txt -fs 4242
```

### Key Flags
| Flag | Description |
|---|---|
| `-u` | Target URL with FUZZ keyword |
| `-w` | Wordlist path |
| `-mc` | Match HTTP status codes |
| `-fc` | Filter HTTP status codes |
| `-ms` | Match response size |
| `-fs` | Filter response size |
| `-fw` | Filter word count |
| `-fl` | Filter line count |
| `-e` | Extensions to append |
| `-X` | HTTP method |
| `-H` | Header |
| `-d` | POST data |
| `-t` | Threads (default 40) |
| `-rate` | Requests per second |
| `-recursion` | Enable recursion |
| `-o` | Output file |
| `-of` | Output format (json, csv, html) |
| `-ac` | Auto-calibrate (auto-detect filter size) |

---

## Dirsearch

Python-based directory brute-forcer with smart features.

### Installation
```bash
pip3 install dirsearch
```

### Basic Usage
```bash
# Basic scan
dirsearch -u https://target.com

# With extensions
dirsearch -u https://target.com -e php,html,js,json,txt

# Custom wordlist
dirsearch -u https://target.com -w /path/to/wordlist.txt

# Recursive
dirsearch -u https://target.com -e php -r -R 3

# Multiple targets
dirsearch -l urls.txt -e php,html -t 50
```

---

## Best Wordlists (SecLists)

| Purpose | Path |
|---|---|
| General web | `Discovery/Web-Content/common.txt` |
| Comprehensive | `Discovery/Web-Content/directory-list-2.3-medium.txt` |
| API endpoints | `Discovery/Web-Content/api/api-endpoints.txt` |
| Backup files | `Discovery/Web-Content/common-and-backup.txt` |
| CGI scripts | `Discovery/Web-Content/CGIs.txt` |
| Parameters | `Discovery/Web-Content/burp-parameter-names.txt` |
| Subdomains | `Discovery/DNS/subdomains-top1million-5000.txt` |

---

## Bug Bounty Patterns

```bash
# Find admin panels
ffuf -u https://target.com/FUZZ -w /usr/share/seclists/Discovery/Web-Content/common.txt -mc 200,301,302,403 | grep -iE "admin|dashboard|panel|manage"

# Find backup files
ffuf -u https://target.com/FUZZ -w /usr/share/seclists/Discovery/Web-Content/common.txt -e .bak,.old,.sql,.zip,.tar.gz,.swp -mc 200

# Find API versions
ffuf -u https://target.com/api/FUZZ -w /usr/share/seclists/Discovery/Web-Content/api/api-endpoints.txt -mc 200,301

# Find hidden parameters on endpoint
ffuf -u "https://target.com/search?FUZZ=test" -w /usr/share/seclists/Discovery/Web-Content/burp-parameter-names.txt -fs 4242 -ac
```

---

## Tips

- Use `-ac` (auto-calibrate) in ffuf to automatically detect and filter default response sizes
- Always filter by size (`-fs`) or word count (`-fw`) to reduce false positives
- Start with `common.txt` for speed, escalate to `directory-list-2.3-medium.txt` for depth
- Use `-rate` to control request rate and avoid WAF bans
- ffuf is faster; dirsearch has better default behavior with extensions
- Always test with extensions relevant to the target's technology stack
- Check 403 responses — they confirm paths exist and may be bypassable
