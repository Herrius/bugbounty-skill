# Report Submission Checklist

Review before clicking Submit on HackerOne.

---

## Title Quality

- [ ] Follows formula: `[Vuln Type] in [Asset] allows [Impact] via [Vector]`
- [ ] Under 140 characters
- [ ] Specific enough to understand without reading the body
- [ ] No generic titles ("XSS found", "Bug in website")

## Reproduction Steps

- [ ] Numbered steps, clear and sequential
- [ ] Exact URLs included (not "go to the profile page")
- [ ] Exact payloads included (copyable)
- [ ] Specify account requirements (unauthenticated, regular user, etc.)
- [ ] Steps are reproducible by someone with no context

## Proof of Concept

- [ ] HTTP requests included as copyable text (not just screenshots)
- [ ] curl command included that triager can execute
- [ ] Screenshots attached for visual evidence
- [ ] Video uploaded directly to HackerOne (if complex)
- [ ] For XSS: uses `alert(document.domain)` not `alert(1)`
- [ ] For IDOR: shows two different accounts
- [ ] For SSRF: shows internal access (not just DNS resolution)

## Impact Statement

- [ ] Explains worst-case realistic scenario
- [ ] Uses business terms (not just technical)
- [ ] Quantifies scope (how many users affected)
- [ ] Mentions data types at risk

## CVSS Score

- [ ] Calculated honestly (not inflated)
- [ ] Attack vector is accurate
- [ ] Privileges required is correct
- [ ] User interaction noted if required
- [ ] Scope change assessed properly

## Scope Verification

- [ ] Asset is in-scope for the program
- [ ] Vulnerability type is not excluded
- [ ] Testing method is allowed by program policy
- [ ] No real user data was accessed or exfiltrated

## Common Mistakes to Avoid

- [ ] Not a duplicate of your own previous report
- [ ] Not a self-XSS (only affects yourself)
- [ ] Not a theoretical vulnerability without PoC
- [ ] Not a best-practice recommendation without security impact
- [ ] Not a scanner output without manual verification
- [ ] Not multiple vulnerabilities in one report (submit separately)

---

**Ready to submit: YES / NO**

If NO, what needs fixing: _______________
