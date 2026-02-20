---
name: bugbounty
description: Bug bounty hunting skill specialized for HackerOne. USE WHEN user needs help with bug bounty methodology, vulnerability hunting, HackerOne reports, recon pipelines, program selection, or bounty optimization.
---

# Bug Bounty — HackerOne Hunting Skill

Specialized skill for bug bounty hunting on the HackerOne platform. Covers the full lifecycle from program selection to payout.

## Dynamic Context Loading (CRITICAL)

**This is NOT a passive reference.** During any bug bounty engagement, proactively load the relevant files based on what phase the user is working on.

### How It Works

When the user describes their current task, read the corresponding files BEFORE providing guidance. Never guess — load the context first.

### Trigger: Phase-Based Loading

| User is working on... | Read these files |
|---|---|
| Choosing a program / getting started | `workflows/program-selection.md` |
| Subdomain enum / asset discovery | `workflows/recon-pipeline.md`, `tools/subfinder-amass.md` |
| HTTP probing / crawling | `tools/httpx-katana.md` |
| URL harvesting / historical data | `tools/gau-waybackurls.md` |
| Directory fuzzing / content discovery | `tools/ffuf-dirsearch.md` |
| Vulnerability scanning / templates | `tools/nuclei.md`, `configs/nuclei-templates.md` |
| Parameter discovery | `tools/paramspider-arjun.md` |
| Manual testing with proxy | `tools/burp-suite-bb.md` |
| XSS hunting | `checklists/vulnerability-testing.md`, `templates/report-xss.md` |
| IDOR testing | `checklists/vulnerability-testing.md`, `templates/report-idor.md` |
| SSRF testing | `checklists/vulnerability-testing.md`, `templates/report-ssrf.md` |
| SQL injection | `tools/sqlmap-bb.md`, `templates/report-sqli.md` |
| XSS scanning automation | `tools/dalfox.md` |
| Writing a report | `workflows/reporting.md`, `templates/report-generic.md` |
| Full hunting session | `workflows/hunting-methodology.md` |
| Setting up recon automation | `scripts/recon_pipeline.py`, `configs/gf-patterns.md` |
| Scope parsing / program rules | `scripts/scope_parser.py` |
| Monitoring for new assets | `scripts/subdomain_monitor.py` |

### Workflow Example: Full Hunt

1. User says "I want to hunt on program X"
   - Read `workflows/program-selection.md` → guide program evaluation
2. User confirms program, starts recon
   - Read `workflows/recon-pipeline.md` → run full recon pipeline
   - Read `tools/subfinder-amass.md` → subdomain enumeration
   - Read `tools/httpx-katana.md` → probe and crawl live hosts
3. User finds interesting endpoints
   - Read `tools/ffuf-dirsearch.md` → content discovery
   - Read `tools/paramspider-arjun.md` → parameter hunting
4. User identifies potential vulnerability
   - Read `checklists/vulnerability-testing.md` → systematic testing
   - Read relevant tool file for exploitation
5. User confirms vulnerability, needs to report
   - Read `workflows/reporting.md` → report structure and CVSS
   - Read relevant `templates/report-*.md` → vulnerability-specific template

### Key Rule: Read BEFORE you advise.

---

## When to Use This Skill

- User asks about bug bounty hunting or HackerOne
- User needs help with recon, scanning, or vulnerability testing for bug bounty
- User wants to write or improve a HackerOne report
- User needs help selecting a program or understanding scope
- User asks about CVSS scoring or severity assessment
- User wants to set up automated recon pipelines
- User asks about HackerOne reputation, payments, or program mechanics

---

## HackerOne Platform Quick Reference

### Reputation System

| Event | Points |
|---|---|
| Report Resolved | +7 |
| Duplicate (original resolved) | +2 |
| Informative | 0 |
| Not Applicable | -5 |
| Spam | -10 |
| Bounty (severe, above mean+1std) | +50 |
| Bounty (high, above average) | +25 |
| Bounty (medium, near average) | +15 |
| Bounty (low, below average) | +10 |
| Retesting participation | +2 |

Starting reputation: **100**. Signal = average reputation per report (perfect = 7.00).

### Report Lifecycle

```
New → Triaged → Resolved (+bounty)
New → Needs More Info → (30 days) → Informative
New → Duplicate
New → Not Applicable
New → Spam
```

### Severity / CVSS Ranges

| Severity | CVSS Score | Typical Bounty |
|---|---|---|
| Critical | 9.0 - 10.0 | $5,000 - $25,000+ |
| High | 7.0 - 8.9 | $2,000 - $7,500 |
| Medium | 4.0 - 6.9 | $500 - $2,000 |
| Low | 0.1 - 3.9 | $50 - $500 |

### Top Vulnerability Classes (by reward)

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
- Upload videos directly to HackerOne
- Use two test accounts for IDOR proof

---

## Skill Contents

### Workflows (`workflows/`)
- `hunting-methodology.md` — Full end-to-end hunting methodology
- `recon-pipeline.md` — Automated reconnaissance pipeline
- `reporting.md` — Report writing, CVSS scoring, communication
- `program-selection.md` — How to evaluate and pick programs

### Tools (`tools/`)
- `subfinder-amass.md` — Subdomain enumeration
- `httpx-katana.md` — HTTP probing and web crawling
- `nuclei.md` — Template-based vulnerability scanning
- `ffuf-dirsearch.md` — Directory and content fuzzing
- `burp-suite-bb.md` — Proxy-based manual testing for bug bounty
- `sqlmap-bb.md` — SQL injection testing
- `dalfox.md` — XSS scanning and analysis
- `gau-waybackurls.md` — Historical URL harvesting
- `paramspider-arjun.md` — Parameter discovery

### Checklists (`checklists/`)
- `program-selection.md` — Program evaluation checklist
- `recon.md` — Reconnaissance phase checklist
- `vulnerability-testing.md` — Testing checklist by vulnerability class
- `report-submission.md` — Pre-submission quality checklist

### Configs (`configs/`)
- `nuclei-templates.md` — Custom nuclei template patterns
- `gf-patterns.md` — Grep-friendly patterns for vulnerability discovery
- `burp-config.md` — Burp Suite configuration for bug bounty

### Scripts (`scripts/`)
- `recon_pipeline.py` — Automated recon orchestrator
- `subdomain_monitor.py` — Continuous subdomain monitoring
- `report_template.py` — Report generator from findings
- `scope_parser.py` — HackerOne scope parser

### Templates (`templates/`)
- `report-xss.md` — XSS report template
- `report-idor.md` — IDOR report template
- `report-ssrf.md` — SSRF report template
- `report-sqli.md` — SQL Injection report template
- `report-generic.md` — Generic vulnerability report template

---

## Legal & Ethics

### Safe Harbor
HackerOne provides Gold Standard Safe Harbor (GSSH) for traditional systems and AI Research Safe Harbor (AI RSH) for AI systems. Good-faith research within scope is protected.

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

### Authorization Context
This skill is designed for:
- Authorized bug bounty hunting on HackerOne programs
- CTF competitions with web/application challenges
- Security research in lab environments
- Educational purposes and skill development

---

## Sources

- [HackerOne Docs](https://docs.hackerone.com)
- [HackerOne Hacktivity](https://hackerone.com/hacktivity)
- [Hacker101](https://www.hacker101.com)
- [OWASP Testing Guide](https://owasp.org/www-project-web-security-testing-guide/)
- [ProjectDiscovery Tools](https://github.com/projectdiscovery)
- [Bug Bounty Methodology 2025](https://github.com/amrelsagaei/Bug-Bounty-Hunting-Methodology-2025)

---

Generated: 2026-02-20 | v1.0 — Initial release
