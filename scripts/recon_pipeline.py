#!/usr/bin/env python3
"""
Bug Bounty Recon Pipeline
Automated reconnaissance orchestrator for HackerOne hunting.
Usage: python3 recon_pipeline.py <domain>
"""

import subprocess
import sys
import os
from pathlib import Path
from shutil import which


REQUIRED_TOOLS = ["subfinder", "httpx", "gau", "katana", "nuclei"]
OPTIONAL_TOOLS = ["amass", "waybackurls"]


def color(text, code):
    return f"\033[{code}m{text}\033[0m"

def green(text): return color(text, "32")
def red(text): return color(text, "31")
def yellow(text): return color(text, "33")
def cyan(text): return color(text, "36")


def check_tools():
    """Verify required tools are installed."""
    missing = []
    for tool in REQUIRED_TOOLS:
        if not which(tool):
            missing.append(tool)

    if missing:
        print(red(f"[!] Missing required tools: {', '.join(missing)}"))
        print("Install with: go install github.com/projectdiscovery/<tool>/cmd/<tool>@latest")
        sys.exit(1)

    for tool in OPTIONAL_TOOLS:
        if not which(tool):
            print(yellow(f"[*] Optional tool not found: {tool} (skipping)"))


def run(cmd, description, output_file=None):
    """Run a shell command with status output."""
    print(cyan(f"\n[+] {description}"))
    print(f"    $ {cmd}")
    try:
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=600)
        if output_file and os.path.exists(output_file):
            lines = sum(1 for _ in open(output_file))
            print(green(f"    Found {lines} results → {output_file}"))
        return result.returncode == 0
    except subprocess.TimeoutExpired:
        print(yellow(f"    Timeout after 10 minutes"))
        return False


def main():
    if len(sys.argv) != 2:
        print(f"Usage: {sys.argv[0]} <domain>")
        print(f"Example: {sys.argv[0]} target.com")
        sys.exit(1)

    domain = sys.argv[1]
    outdir = Path(f"recon/{domain}")
    outdir.mkdir(parents=True, exist_ok=True)

    print(green(f"\n{'='*60}"))
    print(green(f"  Bug Bounty Recon Pipeline"))
    print(green(f"  Target: {domain}"))
    print(green(f"  Output: {outdir}"))
    print(green(f"{'='*60}"))

    check_tools()

    # Phase 1: Subdomain Discovery
    subs = outdir / "subs.txt"
    run(f"subfinder -d {domain} -all -o {outdir}/subfinder.txt",
        "Phase 1: Subdomain discovery (subfinder)", f"{outdir}/subfinder.txt")

    if which("amass"):
        run(f"amass enum -passive -d {domain} -o {outdir}/amass.txt",
            "Phase 1: Subdomain discovery (amass)", f"{outdir}/amass.txt")

    # Merge subdomains
    run(f"cat {outdir}/subfinder.txt {outdir}/amass.txt 2>/dev/null | sort -u > {subs}",
        "Merging and deduplicating subdomains", str(subs))

    # Phase 2: HTTP Probing
    live = outdir / "live.txt"
    run(f"cat {subs} | httpx -title -status-code -tech-detect -follow-redirects -o {live}",
        "Phase 2: HTTP probing (httpx)", str(live))

    # Phase 3: URL Harvesting
    urls = outdir / "urls.txt"
    run(f"gau {domain} --subs --blacklist png,jpg,gif,css,svg,woff,ttf > {outdir}/gau.txt",
        "Phase 3: URL harvesting (gau)", f"{outdir}/gau.txt")

    if which("waybackurls"):
        run(f"cat {subs} | waybackurls > {outdir}/wayback.txt",
            "Phase 3: URL harvesting (waybackurls)", f"{outdir}/wayback.txt")

    run(f"cat {outdir}/gau.txt {outdir}/wayback.txt 2>/dev/null | sort -u > {urls}",
        "Merging URLs", str(urls))

    # Phase 4: Web Crawling
    crawled = outdir / "crawled.txt"
    run(f"cat {live} | katana -d 3 -jc -kf -ef css,png,jpg,gif,svg -o {crawled}",
        "Phase 4: Web crawling (katana)", str(crawled))

    # Phase 5: Vulnerability Scanning
    vulns = outdir / "nuclei_results.txt"
    run(f"cat {live} | nuclei -severity critical,high,medium -o {vulns} -stats",
        "Phase 5: Vulnerability scanning (nuclei)", str(vulns))

    # Phase 6: Pattern Matching
    if which("gf"):
        for pattern in ["xss", "sqli", "ssrf", "redirect", "lfi", "idor"]:
            outfile = outdir / f"potential_{pattern}.txt"
            run(f"cat {urls} | gf {pattern} | sort -u > {outfile}",
                f"Phase 6: Pattern matching ({pattern})", str(outfile))

    # Summary
    print(green(f"\n{'='*60}"))
    print(green(f"  RECON COMPLETE: {domain}"))
    print(green(f"{'='*60}"))

    for f in sorted(outdir.glob("*.txt")):
        lines = sum(1 for _ in open(f))
        print(f"  {f.name}: {lines} entries")

    print(green(f"\n  Results saved to: {outdir}/"))


if __name__ == "__main__":
    main()
