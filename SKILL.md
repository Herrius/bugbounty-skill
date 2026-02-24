---
name: bugbounty
description: Bug bounty hunting skill for HackerOne, Bugcrowd, Intigriti, and direct programs. USE WHEN user needs help with bug bounty methodology, vulnerability hunting on public programs, writing bug reports for platforms, recon pipelines for asset discovery, program selection, bounty optimization, CVSS scoring for reports, or communication with triage teams. This is for hunting on public platforms — for formal pentesting engagements, use the offsec skill instead.
---

# Bug Bounty Hunting Skill

Full lifecycle from program selection to payout on bug bounty platforms.

## What I Can and Cannot Do

- **I can:** Help select programs, plan recon pipelines, generate tool commands, analyze scan output, identify attack surface, suggest vulnerability classes to test, write professional reports, calculate CVSS scores, draft triage responses
- **I cannot:** Execute recon tools directly on targets, interact with live applications, validate vulnerabilities in real time, determine if a finding is a duplicate
- **Use me for:** Strategy, recon planning, report writing, CVSS scoring, technique research
- **Don't rely on me for:** Live testing, real-time exploitation, duplicate assessment

---

## Dynamic Context Loading

During any bug bounty session, load the relevant files based on the current phase. Read BEFORE you advise.

| Working on... | Read these files |
|---|---|
| Choosing a program | `workflows/program-selection.md` |
| Subdomain enumeration | `workflows/recon-pipeline.md`, `tools/subfinder-amass.md` |
| HTTP probing / crawling | `tools/httpx-katana.md` |
| URL harvesting | `tools/gau-waybackurls.md` |
| Directory fuzzing | `tools/ffuf-dirsearch.md` |
| Vulnerability scanning | `tools/nuclei.md`, `configs/nuclei-templates.md` |
| Parameter discovery | `tools/paramspider-arjun.md` |
| Manual proxy testing | `tools/burp-suite-bb.md` |
| XSS hunting | `checklists/vulnerability-testing.md`, `templates/report-xss.md` |
| IDOR testing | `checklists/vulnerability-testing.md`, `templates/report-idor.md` |
| SSRF testing | `checklists/vulnerability-testing.md`, `templates/report-ssrf.md` |
| SQL injection | `tools/sqlmap-bb.md`, `templates/report-sqli.md` |
| XSS scanning | `tools/dalfox.md` |
| API / GraphQL / modern attacks | `references/modern-web-attacks.md` |
| Writing a report | `workflows/reporting.md`, `templates/report-generic.md` |
| Full hunting session | `workflows/hunting-methodology.md` |
| Recon automation | `scripts/recon_pipeline.py`, `configs/gf-patterns.md` |
| Scope parsing | `scripts/scope_parser.py` |
| Asset monitoring | `scripts/subdomain_monitor.py` |

### Workflow Example: Full Hunt

1. "I want to hunt on program X" → Read `workflows/program-selection.md`
2. Program confirmed, start recon → Read `workflows/recon-pipeline.md` + tool files
3. Find interesting endpoints → Read `tools/ffuf-dirsearch.md` + `tools/paramspider-arjun.md`
4. Identify potential vulnerability → Read `checklists/vulnerability-testing.md`
5. Confirm vulnerability → Read `workflows/reporting.md` + relevant `templates/report-*.md`

---

## Platform Quick Reference

### HackerOne

**Reputation system:**

| Event | Points |
|---|---|
| Report Resolved | +7 |
| Duplicate (original resolved) | +2 |
| Informative | 0 |
| Not Applicable | -5 |
| Spam | -10 |
| Bounty (above mean+1std) | +50 |
| Bounty (above average) | +25 |
| Bounty (near average) | +15 |
| Bounty (below average) | +10 |

Starting reputation: **100**. Signal = average reputation per report.

**Report lifecycle:**
```
New → Triaged → Resolved (+bounty)
New → Needs More Info → (30 days) → Informative
New → Duplicate | Not Applicable | Spam
```

### Bugcrowd
- Uses Vulnerability Rating Taxonomy (VRT) instead of CVSS for classification
- Priority ratings: P1 (critical) through P5 (informational)
- Crowd-sourced triage model — different workflow from H1
- Points-based leaderboard system

### Intigriti
- European-focused platform
- Triage SLA is generally faster
- Uses CVSS for severity
- Unique "Smart Contract" bug bounty programs

### Direct Programs (Google VRP, Apple, Microsoft)
- Often have their own submission portals
- Bounty tables can be significantly higher
- Longer response times but larger payouts
- Read program-specific rules carefully — each has unique scope definitions

---

## Severity / CVSS Ranges

| Severity | CVSS Score | Typical Bounty |
|---|---|---|
| Critical | 9.0 - 10.0 | $5,000 - $25,000+ |
| High | 7.0 - 8.9 | $2,000 - $7,500 |
| Medium | 4.0 - 6.9 | $500 - $2,000 |
| Low | 0.1 - 3.9 | $50 - $500 |

## Top Vulnerability Classes (by reward)

1. **RCE / Code Injection** — Highest payouts
2. **SSRF** — Rising ~10% YoY in bounties
3. **SQL Injection** — $1,000-$50,000+
4. **IDOR** — $1,000-$5,000 typical
5. **Stored XSS** — ~35% of all reports by volume
6. **Authentication Bypass** — High impact, high reward
7. **Privilege Escalation** — Horizontal and vertical
8. **Business Logic** — Fewer duplicates, unique findings

---

## Essential Recon Pipeline

```bash
# Phase 1: Subdomain discovery
subfinder -d target.com -o subs.txt
amass enum -passive -d target.com >> subs.txt
sort -u subs.txt -o subs.txt

# Phase 2: Probe live hosts
cat subs.txt | httpx -title -status-code -tech-detect -o live.txt

# Phase 3: URL harvesting
gau target.com > urls.txt
cat subs.txt | waybackurls >> urls.txt
sort -u urls.txt -o urls.txt

# Phase 4: Crawl
cat live.txt | katana -d 3 -o crawled.txt

# Phase 5: Scan
cat live.txt | nuclei -t cves/ -t misconfiguration/ -t exposures/ -o vulns.txt

# Phase 6: Pattern matching
cat urls.txt | gf xss > potential_xss.txt
cat urls.txt | gf sqli > potential_sqli.txt
cat urls.txt | gf ssrf > potential_ssrf.txt
cat urls.txt | gf idor > potential_idor.txt
```

---

## Report Writing Quick Formula

**Title**: `[Vuln Type] in [Asset/Endpoint] allows [Impact] via [Vector]`

**Body structure**:
1. Summary (2 sentences max)
2. Vulnerability Details (type, asset, severity)
3. Steps to Reproduce (numbered, exact URLs/payloads)
4. HTTP Request/Response (as copyable text)
5. Impact (worst-case business scenario)
6. Suggested Remediation

**PoC rules**:
- HTTP requests as text, not just screenshots
- Use `alert(document.domain)` for XSS, not `alert(1)`
- Include `curl` commands triagers can execute
- Upload videos directly to the platform
- Use two test accounts for IDOR proof

---

## Skill Contents

### Workflows (`workflows/`)
- `hunting-methodology.md` — Full end-to-end methodology
- `recon-pipeline.md` — Automated recon pipeline
- `reporting.md` — Report writing, CVSS scoring, triage communication
- `program-selection.md` — Program evaluation and selection

### Tools (`tools/`)
- `subfinder-amass.md` — Subdomain enumeration
- `httpx-katana.md` — HTTP probing and web crawling
- `nuclei.md` — Template-based scanning
- `ffuf-dirsearch.md` — Content fuzzing
- `burp-suite-bb.md` — Manual proxy testing
- `sqlmap-bb.md` — SQL injection testing
- `dalfox.md` — XSS scanning
- `gau-waybackurls.md` — Historical URL harvesting
- `paramspider-arjun.md` — Parameter discovery

### References (`references/`)
- `modern-web-attacks.md` — API security, GraphQL, smuggling, cache poisoning, cloud bugs

### Checklists (`checklists/`)
- Program selection, recon, vulnerability testing, report submission

### Templates (`templates/`)
- XSS, IDOR, SSRF, SQLi, and generic report templates

### Scripts (`scripts/`)
- `recon_pipeline.py` — Automated recon orchestrator
- `subdomain_monitor.py` — Continuous monitoring
- `report_template.py` — Report generator
- `scope_parser.py` — Scope parser

---

## Legal & Ethics

### Rules
1. ALWAYS read the full program policy before testing
2. NEVER test outside defined scope
3. NEVER exfiltrate real user data — prove access, don't download
4. NEVER cause denial of service or system degradation
5. NEVER publicly disclose before program authorization
6. Use ONLY test accounts you control
7. Stop immediately if you access sensitive data accidentally
8. Report promptly — don't stockpile vulnerabilities
9. Bounty income is taxable — track earnings

---

## Sources

- [HackerOne Docs](https://docs.hackerone.com)
- [HackerOne Hacktivity](https://hackerone.com/hacktivity)
- [Hacker101](https://www.hacker101.com)
- [OWASP Testing Guide](https://owasp.org/www-project-web-security-testing-guide/)
- [ProjectDiscovery Tools](https://github.com/projectdiscovery)
