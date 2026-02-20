#!/usr/bin/env python3
"""
HackerOne Report Template Generator
Generates structured markdown reports for bug bounty submissions.
Usage: python3 report_template.py <vuln_type> <asset> <parameter> <description>
"""

import sys
from datetime import datetime

TEMPLATES = {
    "xss": {
        "cwe": "CWE-79: Cross-site Scripting",
        "cvss_range": "5.0 - 9.0",
        "impact": "An attacker can execute arbitrary JavaScript in the context of the victim's browser session, potentially leading to session hijacking, credential theft, or account takeover.",
        "remediation": [
            "Sanitize all user input before rendering in HTML context",
            "Implement Content Security Policy (CSP) headers",
            "Use context-aware output encoding (HTML, attribute, JavaScript, URL)"
        ]
    },
    "idor": {
        "cwe": "CWE-639: Authorization Bypass Through User-Controlled Key",
        "cvss_range": "6.0 - 8.5",
        "impact": "An attacker can access, modify, or delete resources belonging to other users by manipulating object references, leading to unauthorized data access.",
        "remediation": [
            "Implement server-side authorization checks for every object access",
            "Use indirect references or UUIDs instead of sequential IDs",
            "Verify the requesting user has permission to access the referenced object"
        ]
    },
    "ssrf": {
        "cwe": "CWE-918: Server-Side Request Forgery",
        "cvss_range": "7.0 - 10.0",
        "impact": "An attacker can make the server send requests to internal resources, potentially accessing cloud metadata, internal services, or sensitive configuration data.",
        "remediation": [
            "Implement allowlist for permitted URLs/domains",
            "Block requests to internal IP ranges (127.0.0.0/8, 169.254.0.0/16, 10.0.0.0/8)",
            "Disable unnecessary URL schemes (file://, gopher://, dict://)"
        ]
    },
    "sqli": {
        "cwe": "CWE-89: SQL Injection",
        "cvss_range": "8.0 - 10.0",
        "impact": "An attacker can execute arbitrary SQL queries against the database, potentially extracting sensitive data, modifying records, or achieving remote code execution.",
        "remediation": [
            "Use parameterized queries / prepared statements for all database operations",
            "Implement input validation with strict allowlists",
            "Apply principle of least privilege to database accounts"
        ]
    },
    "auth": {
        "cwe": "CWE-287: Improper Authentication",
        "cvss_range": "7.0 - 9.5",
        "impact": "An attacker can bypass authentication mechanisms to gain unauthorized access to user accounts or administrative functionality.",
        "remediation": [
            "Implement proper session management with secure token generation",
            "Enforce multi-factor authentication for sensitive operations",
            "Apply rate limiting on authentication endpoints"
        ]
    }
}


def generate_report(vuln_type, asset, parameter, description):
    template = TEMPLATES.get(vuln_type, TEMPLATES["xss"])

    report = f"""## Summary
{description}

## Vulnerability Details
- **Type**: {template['cwe']}
- **URL/Asset**: {asset}
- **Parameter**: {parameter}
- **Severity**: [CALCULATE CVSS] (typical range: {template['cvss_range']})

## Steps to Reproduce
1. Navigate to {asset}
2. [Describe the action that triggers the vulnerability]
3. [Include the specific payload or manipulation]
4. [Describe the observable result]
5. Observe: [What confirms the vulnerability]

## HTTP Request
```
[PASTE HTTP REQUEST HERE]
```

## HTTP Response
```
[PASTE RELEVANT RESPONSE HERE]
```

## Impact
{template['impact']}

Worst case scenario:
- [Specific impact point 1]
- [Specific impact point 2]
- [Specific impact point 3]

## Suggested Remediation
"""
    for fix in template["remediation"]:
        report += f"- {fix}\n"

    report += """
## Supporting Material
- [screenshot1.png] — [Description]
- [video_poc.mp4] — [Description]
"""
    return report


def main():
    if len(sys.argv) < 5:
        print(f"Usage: {sys.argv[0]} <vuln_type> <asset> <parameter> <description>")
        print(f"Vuln types: {', '.join(TEMPLATES.keys())}")
        print(f'Example: {sys.argv[0]} xss "https://target.com/profile" "bio" "Stored XSS in profile bio field"')
        sys.exit(1)

    vuln_type = sys.argv[1].lower()
    asset = sys.argv[2]
    parameter = sys.argv[3]
    description = sys.argv[4]

    report = generate_report(vuln_type, asset, parameter, description)
    print(report)


if __name__ == "__main__":
    main()
