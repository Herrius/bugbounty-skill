# Program Selection — How to Pick HackerOne Programs

Strategic program selection is the most underrated skill in bug bounty. The right program can mean the difference between weeks of wasted effort and consistent bounties.

---

## Selection Criteria Matrix

| Factor | Weight | What to Look For |
|---|---|---|
| Scope size | High | Wildcard domains (`*.target.com`), multiple assets |
| Bounty table | High | Reasonable minimums, high maximums |
| Response time | High | <7 days first response, <30 days to bounty |
| Program age | Medium | New programs have less competition |
| Scope changes | Medium | Recent additions = untested code |
| Hacktivity | Medium | Active program with recent resolved reports |
| Technology stack | Medium | Match your expertise (PHP, Node, Java, etc.) |
| Competition | Low-Med | Private > public for less competition |

---

## Strategy by Experience Level

### Beginner (0-500 reputation)
- **Target**: Large public programs with broad scope
- **Examples**: DoD Vulnerability Disclosure Program, large tech companies
- **Focus**: Learn the process, build reputation, find easy wins
- **Vulnerability types**: Information disclosure, open redirects, reflected XSS
- **Goal**: Get first 10 valid reports, earn private invitations

### Intermediate (500-2000 reputation)
- **Target**: Newly launched programs, programs with recent scope expansions
- **Sort HackerOne directory by**: Launch date (newest first)
- **Focus**: Deep manual testing, IDOR, auth bypass, business logic
- **Goal**: Consistent monthly bounties, build Signal score

### Advanced (2000+ reputation)
- **Target**: Private programs, high-value targets
- **Focus**: Complex chains, RCE, SSRF with cloud impact, novel attack vectors
- **Goal**: Maximize per-report earnings, build public reputation

---

## How to Evaluate a Program

### Step 1: Read the policy page completely

Check:
- [ ] In-scope assets (domains, apps, APIs)
- [ ] Out-of-scope exclusions
- [ ] Allowed testing types (automated scanning OK?)
- [ ] Safe harbor language present?
- [ ] Bounty table with specific amounts
- [ ] Special requirements (VPN, test credentials, etc.)

### Step 2: Check response metrics

On the program page, look for:
- **Time to first response**: < 7 days is good
- **Time to triage**: < 14 days is acceptable
- **Time to bounty**: < 30 days means they pay quickly
- **Time to resolution**: Shows how fast they fix

### Step 3: Review Hacktivity

- What vulnerability types get resolved?
- What severity levels get bounties?
- Are there recent resolved reports? (active program)
- What's the average bounty amount?
- Are reports being closed as N/A frequently? (strict triage)

### Step 4: Quick recon check

Before committing, do a 15-minute recon:
```bash
subfinder -d target.com | wc -l  # How many subdomains?
```
- 50+ subdomains = large attack surface
- < 10 subdomains = small scope, limited opportunities

### Step 5: Technology assessment

```bash
# Quick tech detection
httpx -u https://target.com -tech-detect
```
- Match the tech stack to your expertise
- PHP/WordPress = common vulns, but high competition
- Custom frameworks = less competition, need deeper analysis
- API-heavy = great for IDOR, auth bypass

---

## Program Types

### Bounty Programs
- Pay cash for valid vulnerabilities
- Have bounty tables with min/max per severity
- Best for earning money

### Vulnerability Disclosure Programs (VDP)
- No cash bounty (or token amounts)
- Good for building reputation
- Lower competition
- Useful for beginners to practice

### Private Programs
- Invite only (based on reputation + signal)
- Less competition = higher chance of valid findings
- Often higher bounties
- Worth building reputation to access

---

## Red Flags — Programs to Avoid

- **No bounty table**: You won't know what you'll earn
- **"We reward at our discretion"**: Unpredictable payments
- **Zero resolved reports in 60+ days**: Program may be abandoned
- **High N/A rate on Hacktivity**: Strict triage, many rejections
- **Very narrow scope**: Single page or endpoint
- **No safe harbor**: Legal risk
- **Low bounties for critical**: $50 for RCE = not worth your time

---

## Rotation Strategy

Don't hunt on the same program forever. Rotate to stay fresh:

1. **Main targets (2-3)**: Programs you know deeply, monitor for new assets
2. **Exploration targets (1-2)**: New programs to try each week
3. **Opportunistic**: Jump on new program launches immediately

### Monitoring for new programs
- Check HackerOne directory weekly (sort by newest)
- Follow @Haborone on Twitter for program announcements
- Set up alerts for scope changes on your main targets

---

## Maximizing Earnings

1. **Private programs pay more**: Build reputation to get invited
2. **Report chains, not singles**: XSS + CSRF = higher severity than XSS alone
3. **Target high-value assets**: Payment flows, admin panels, user data
4. **Avoid common findings**: Skip basic XSS/CSRF, focus on logic and auth bugs
5. **Time your hunting**: Monday-Wednesday = fewer duplicate reports
6. **Quality over quantity**: One $5,000 report beats ten $100 reports
