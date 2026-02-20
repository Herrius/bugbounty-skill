# Reconnaissance Checklist

Systematic recon to ensure complete coverage.

---

## Subdomain Discovery

- [ ] Run subfinder with `-all` flag
- [ ] Run amass in passive mode
- [ ] Query crt.sh for certificate transparency
- [ ] Merge and deduplicate results
- [ ] DNS resolve all subdomains

## HTTP Probing

- [ ] Probe all subdomains with httpx
- [ ] Record status codes, titles, technologies
- [ ] Note 403/401 responses (bypass candidates)
- [ ] Note 500 responses (debug info exposure)
- [ ] Identify interesting titles (admin, login, dashboard)

## URL Harvesting

- [ ] Run gau with `--subs` flag
- [ ] Run waybackurls on all subdomains
- [ ] Filter JavaScript files
- [ ] Filter API endpoints
- [ ] Filter parameterized URLs
- [ ] Filter sensitive file extensions

## Content Discovery

- [ ] Directory fuzz main application with ffuf
- [ ] Fuzz API paths (`/api/FUZZ`)
- [ ] Check for backup files (.bak, .old, .sql)
- [ ] Check for config files (.env, .config, .yml)
- [ ] Virtual host enumeration

## Technology Fingerprinting

- [ ] Identify web server (nginx, Apache, IIS)
- [ ] Identify application framework (PHP, Node, Java, Python)
- [ ] Identify CMS if applicable (WordPress, Drupal)
- [ ] Identify JavaScript frameworks (React, Angular, Vue)
- [ ] Check for WAF presence

## JavaScript Analysis

- [ ] Download all JS files from target
- [ ] Search for API keys and secrets
- [ ] Extract hidden API endpoints
- [ ] Identify authentication patterns
- [ ] Look for hardcoded credentials

## Google Dorking

- [ ] `site:target.com filetype:pdf`
- [ ] `site:target.com inurl:admin`
- [ ] `site:target.com intitle:"index of"`
- [ ] `site:target.com ext:env | ext:config`

---

**Recon complete: YES / NO**

Subdomains found: ___
Live hosts: ___
URLs harvested: ___
Potential vulnerabilities from nuclei: ___
