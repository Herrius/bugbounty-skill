# Hunting Methodology — End-to-End Bug Bounty Workflow

Complete methodology from program selection to payout on HackerOne.

---

## The 7 Hunting Mindset Rules

1. **Depth over breadth** — One deep finding beats ten surface-level reports
2. **Automate the boring** — Recon is automated; exploitation is manual
3. **Think like a developer** — Understand how features are built to find how they break
4. **Hunt where others don't** — Older features, mobile APIs, lesser-tested assets
5. **Chain vulnerabilities** — Low-severity bugs chained together = high-severity report
6. **Document everything** — If you can't reproduce it, you can't report it
7. **Move fast, verify slow** — Quick recon, thorough validation before submitting

---

## Phase 1: Program Selection (30 min)

### Evaluation criteria
- Scope size: Prefer wildcard domains (`*.target.com`)
- Bounty table: Check min/max for each severity level
- Response metrics: Average time to first response, time to bounty
- Program age: New programs = less competition, more low-hanging fruit
- Recent scope changes: New assets = untested code
- Hacktivity: Check disclosed reports to understand what gets rewarded

### Red flags to avoid
- Programs with no resolved reports in 60+ days
- Bounty tables with very low maximums ($50 for critical)
- Extremely narrow scope (single endpoint)
- No safe harbor language

---

## Phase 2: Passive Reconnaissance (1-2 hours)

### Subdomain discovery
```bash
subfinder -d target.com -o subs.txt
amass enum -passive -d target.com >> subs.txt
# Certificate transparency
curl -s "https://crt.sh/?q=%.target.com&output=json" | jq -r '.[].name_value' >> subs.txt
sort -u subs.txt -o subs.txt
```

### Historical URL harvesting
```bash
gau target.com > urls.txt
cat subs.txt | waybackurls >> urls.txt
sort -u urls.txt -o urls.txt
```

### GitHub dorking
Search for: `"target.com" password`, `"target.com" api_key`, `"target.com" secret`

### Google dorking
```
site:target.com filetype:pdf
site:target.com inurl:admin
site:target.com intitle:"index of"
site:target.com ext:env | ext:yml | ext:config
```

---

## Phase 3: Active Reconnaissance (1-2 hours)

### Probe live hosts
```bash
cat subs.txt | httpx -title -status-code -tech-detect -follow-redirects -o live.txt
```

### Crawl application
```bash
cat live.txt | katana -d 3 -jc -kf -o crawled.txt
```

### Directory discovery
```bash
ffuf -u https://target.com/FUZZ -w /usr/share/seclists/Discovery/Web-Content/common.txt -mc 200,301,302,403
```

### Port scanning (if in scope)
```bash
nmap -sV -p 80,443,8080,8443,3000,5000,9090 target.com
```

---

## Phase 4: Automated Scanning (30 min - 1 hour)

### Vulnerability scanning
```bash
cat live.txt | nuclei -t cves/ -t misconfiguration/ -t exposures/ -t technologies/ -o nuclei_results.txt
```

### Pattern matching
```bash
cat urls.txt | gf xss > potential_xss.txt
cat urls.txt | gf sqli > potential_sqli.txt
cat urls.txt | gf ssrf > potential_ssrf.txt
cat urls.txt | gf redirect > potential_redirects.txt
cat urls.txt | gf idor > potential_idor.txt
```

### Parameter discovery
```bash
paramspider -d target.com -o params.txt
```

---

## Phase 5: Manual Testing (2-8+ hours)

This is where high-value bugs are found. Automated tools find ~20% of bugs; manual testing finds the rest.

### Setup
1. Open Burp Suite, configure browser proxy
2. Create **two test accounts** (for authorization testing)
3. Browse the entire application, let Burp build the sitemap
4. Identify all input points, API endpoints, file uploads

### Priority testing order

**1. Authentication & Session Management**
- Password reset flow: Can you reset another user's password?
- Session handling: Are tokens predictable? Do they expire?
- OAuth/SSO: Are redirect URIs validated?
- MFA: Can it be bypassed?

**2. Authorization (IDOR)**
- Swap user IDs in every request between Account A and Account B
- Test across HTTP methods: GET, POST, PUT, DELETE, PATCH
- Check both numeric IDs and UUIDs
- Test API v1 vs v2 (older versions may lack auth checks)

**3. Injection Points**
- XSS: Test every input field rendered in HTML
- SQLi: Test search, filter, sort parameters
- SSTI: Test fields rendered by server-side templates
- Command injection: Test file processing, URL fetching features

**4. SSRF**
- Test any URL-accepting parameter: webhooks, image URLs, imports
- Try: `http://169.254.169.254/latest/meta-data/` (AWS metadata)
- Alternative representations: `http://127.1`, `http://0x7f000001`
- DNS rebinding for bypass

**5. Business Logic**
- Price manipulation: Change quantities, apply negative values
- Race conditions: Send concurrent requests for limited resources
- Workflow bypass: Skip steps in multi-step processes
- Feature abuse: Use features in unintended ways

**6. File Upload**
- Upload SVG with XSS payload
- Upload polyglot files (image that's also HTML)
- Path traversal in filename
- Content-type bypass

---

## Phase 6: Verify and Document (30 min - 1 hour)

1. **Reproduce at least twice** — If it's not consistent, note the conditions
2. **Capture evidence**:
   - HTTP request/response as text (from Burp)
   - Screenshots of each step
   - Screen recording for complex chains
3. **Assess impact**: What's the worst realistic scenario?
4. **Calculate CVSS**: Be honest, don't inflate
5. **Check for chains**: Can this bug combine with others for higher impact?

---

## Phase 7: Report (30 min - 1 hour)

1. Write using the report template for the vulnerability type
2. Title formula: `[Vuln Type] in [Asset] allows [Impact] via [Vector]`
3. Include all reproduction steps with exact values
4. Attach PoC as copyable text + screenshots
5. Submit and **immediately move on to next target**

---

## Phase 8: Post-Submission

- Respond to "Needs More Info" within 48 hours
- Never argue aggressively with triagers
- If severity disputed, present evidence calmly
- Wait for resolution and payout
- Request disclosure after resolution (builds your public profile)

---

## Time Management

| Phase | Time | Focus |
|---|---|---|
| Program selection | 30 min | Pick the right target |
| Passive recon | 1-2 hours | Discover everything without touching target |
| Active recon | 1-2 hours | Probe, crawl, enumerate |
| Automated scanning | 30-60 min | Let tools find quick wins |
| Manual testing | 2-8+ hours | Deep testing — where the money is |
| Verification | 30-60 min | Reproduce and document |
| Reporting | 30-60 min | Write professional report |

**Total per program**: 6-14 hours for a thorough assessment.

---

## Tips for Consistency

- **Hunt on a schedule**: 2-4 focused hours beats 8 distracted hours
- **Rotate programs**: Fresh eyes find new bugs
- **Track your findings**: Keep a spreadsheet of tested endpoints and results
- **Study Hacktivity daily**: Learn from others' disclosed reports
- **Specialize**: Pick 2-3 vulnerability classes and master them
- **Set up continuous recon**: Monitor for new subdomains with cron jobs
