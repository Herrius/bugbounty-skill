# Generic Vulnerability Report Template

## Title
`[Vulnerability Type] in [Asset/Endpoint] allows [Impact] via [Parameter/Vector]`

<!-- Keep under 140 characters. Be specific. -->

---

## Summary
<!-- 1-2 sentences: What is the vulnerability and where does it exist? -->
A [vulnerability type] vulnerability exists in [asset/endpoint] that allows an attacker to [impact description].

## Vulnerability Details
- **Type**: [CWE-XXX: Vulnerability Name]
- **URL/Asset**: [exact URL or asset identifier]
- **Parameter**: [affected parameter or input]
- **Severity**: [Critical/High/Medium/Low] (CVSS: X.X)

## Steps to Reproduce
<!-- Numbered steps. Be exact. Include URLs, payloads, accounts needed. -->
1. [Prerequisites: account type, authentication state]
2. Navigate to [exact URL]
3. [Action: modify parameter, enter payload, click button]
4. [Optional: intercept with Burp, modify request]
5. Observe: [What confirms the vulnerability?]

## HTTP Request
<!-- Paste the full HTTP request as copyable text -->
```
[METHOD] [PATH] HTTP/1.1
Host: [target]
Authorization: [auth header if needed]
Content-Type: [content type]

[body if applicable]
```

## HTTP Response
<!-- Paste the relevant parts of the response -->
```
HTTP/1.1 [STATUS]
Content-Type: [type]

[relevant response body]
```

## Proof of Concept
<!-- Include a curl command triagers can execute -->
```bash
curl -X [METHOD] https://target.com/endpoint \
  -H "Authorization: Bearer TOKEN" \
  -H "Content-Type: application/json" \
  -d '[payload]'
```

## Impact
<!-- Explain in business terms. What's the worst realistic scenario? -->
An attacker can [action] which allows them to [consequence].

This affects:
- [Who is affected and how many]
- [What data or functionality is at risk]
- [Business impact]

## Suggested Remediation
<!-- Actionable fix recommendations -->
- [Fix recommendation 1]
- [Fix recommendation 2]
- [Fix recommendation 3]

## Supporting Material
<!-- Upload directly to HackerOne -->
- [screenshot1.png] — [What it shows]
- [video_poc.mp4] — [What it demonstrates]

---

## CVSS Quick Reference

| Severity | Score | Common Examples |
|---|---|---|
| Critical | 9.0-10.0 | RCE, SSRF+metadata, full auth bypass |
| High | 7.0-8.9 | SQLi, stored XSS in admin, write IDOR |
| Medium | 4.0-6.9 | Reflected XSS, read IDOR, CSRF |
| Low | 0.1-3.9 | Open redirect, info disclosure, self-XSS |
