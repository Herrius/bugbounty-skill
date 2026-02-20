# Bug Bounty Skill — Claude Code

Specialized skill for bug bounty hunting on the HackerOne platform. Covers the full lifecycle from program selection through reconnaissance, vulnerability discovery, exploitation, report writing, and payout.

## What is this?

A Claude Code skill that provides context-aware guidance for bug bounty hunters. When activated, Claude dynamically loads relevant methodology, tool guides, checklists, and report templates based on the current hunting phase.

## Structure

```
bugbounty/
├── SKILL.md                     # Main skill definition (auto-loaded)
├── README.md                    # This file
├── workflows/
│   ├── hunting-methodology.md   # End-to-end hunting methodology
│   ├── recon-pipeline.md        # Automated recon pipeline
│   ├── reporting.md             # Report writing and CVSS scoring
│   └── program-selection.md     # Program evaluation guide
├── tools/
│   ├── subfinder-amass.md       # Subdomain enumeration
│   ├── httpx-katana.md          # HTTP probing and crawling
│   ├── nuclei.md                # Template-based scanning
│   ├── ffuf-dirsearch.md        # Directory/content fuzzing
│   ├── burp-suite-bb.md         # Manual testing proxy
│   ├── sqlmap-bb.md             # SQL injection testing
│   ├── dalfox.md                # XSS scanning
│   ├── gau-waybackurls.md       # Historical URL harvesting
│   └── paramspider-arjun.md     # Parameter discovery
├── checklists/
│   ├── program-selection.md     # Program evaluation checklist
│   ├── recon.md                 # Recon phase checklist
│   ├── vulnerability-testing.md # Testing by vuln class
│   └── report-submission.md     # Pre-submission checklist
├── configs/
│   ├── nuclei-templates.md      # Custom nuclei templates
│   ├── gf-patterns.md           # Grep-friendly patterns
│   └── burp-config.md           # Burp Suite config
├── scripts/
│   ├── recon_pipeline.py        # Automated recon orchestrator
│   ├── subdomain_monitor.py     # Continuous monitoring
│   ├── report_template.py       # Report generator
│   └── scope_parser.py          # Scope parser
└── templates/
    ├── report-xss.md            # XSS report template
    ├── report-idor.md           # IDOR report template
    ├── report-ssrf.md           # SSRF report template
    ├── report-sqli.md           # SQLi report template
    └── report-generic.md        # Generic report template
```

## Key Features

- **Phase-based context loading**: Claude reads relevant files based on your current hunting phase
- **HackerOne-specific**: Reputation system, report lifecycle, severity scoring, program mechanics
- **Full recon pipeline**: From subdomain discovery to vulnerability pattern matching
- **Report templates**: Pre-built templates for XSS, IDOR, SSRF, SQLi with HackerOne format
- **Tool deep-dives**: Comprehensive guides for subfinder, amass, httpx, nuclei, ffuf, burp, and more
- **Automation scripts**: Python scripts for recon, monitoring, and report generation
- **Checklists**: Systematic approach to prevent missing steps

## Usage

### With Claude Code
Place this directory in `~/.claude/skills/bugbounty/` and invoke with:
```
/bugbounty
```

### Standalone Reference
Each file is self-contained markdown — usable as a standalone reference outside Claude.

## Authorization Context

This skill is designed exclusively for:
- Authorized bug bounty programs on HackerOne
- CTF competitions
- Security research in controlled environments
- Educational purposes

## License

MIT
