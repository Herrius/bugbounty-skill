#!/usr/bin/env python3
"""
Subdomain Monitor
Detects new subdomains by comparing with previous results.
Usage: python3 subdomain_monitor.py <domain> [previous_results.txt]

Designed for cron: 0 2 * * * python3 subdomain_monitor.py target.com
"""

import subprocess
import sys
import os
from datetime import datetime
from pathlib import Path
from shutil import which


def get_subdomains(domain):
    """Run subfinder and return set of subdomains."""
    result = subprocess.run(
        ["subfinder", "-d", domain, "-silent"],
        capture_output=True, text=True, timeout=300
    )
    return set(line.strip() for line in result.stdout.splitlines() if line.strip())


def load_previous(filepath):
    """Load previous subdomain list from file."""
    if not os.path.exists(filepath):
        return set()
    with open(filepath) as f:
        return set(line.strip() for line in f if line.strip())


def save_results(filepath, subdomains):
    """Save current subdomains to file."""
    with open(filepath, "w") as f:
        f.write("\n".join(sorted(subdomains)) + "\n")


def main():
    if len(sys.argv) < 2:
        print(f"Usage: {sys.argv[0]} <domain> [previous_results.txt]")
        sys.exit(1)

    if not which("subfinder"):
        print("[!] subfinder not installed")
        sys.exit(1)

    domain = sys.argv[1]
    monitor_dir = Path(f"monitor/{domain}")
    monitor_dir.mkdir(parents=True, exist_ok=True)

    previous_file = sys.argv[2] if len(sys.argv) > 2 else str(monitor_dir / "subdomains.txt")
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    print(f"[*] Monitoring subdomains for: {domain}")
    print(f"[*] Previous results: {previous_file}")

    # Load previous
    previous = load_previous(previous_file)
    print(f"[*] Previous subdomains: {len(previous)}")

    # Get current
    print(f"[*] Running subfinder...")
    current = get_subdomains(domain)
    print(f"[*] Current subdomains: {len(current)}")

    # Find new
    new_subs = current - previous
    removed_subs = previous - current

    if new_subs:
        print(f"\n[+] NEW SUBDOMAINS FOUND: {len(new_subs)}")
        for sub in sorted(new_subs):
            print(f"    + {sub}")

        # Save new subdomains to timestamped file
        new_file = monitor_dir / f"new_{timestamp}.txt"
        save_results(str(new_file), new_subs)
        print(f"\n[+] New subdomains saved to: {new_file}")
    else:
        print("\n[-] No new subdomains found")

    if removed_subs:
        print(f"\n[*] Removed subdomains: {len(removed_subs)}")
        for sub in sorted(removed_subs):
            print(f"    - {sub}")

    # Update baseline
    save_results(previous_file, current)
    print(f"\n[*] Baseline updated: {previous_file}")
    print(f"[*] Total subdomains tracked: {len(current)}")


if __name__ == "__main__":
    main()
