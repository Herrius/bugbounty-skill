#!/usr/bin/env python3
"""
HackerOne Scope Parser
Extracts in-scope domains from HackerOne program scope.
Usage: python3 scope_parser.py <scope_file.json>
       python3 scope_parser.py <program_handle>

Input: JSON file with HackerOne scope data or manual domain list.
Output: Clean domain list for recon tools.
"""

import json
import sys
import re
from pathlib import Path


def parse_scope_json(filepath):
    """Parse HackerOne scope JSON export."""
    with open(filepath) as f:
        data = json.load(f)

    domains = []
    if isinstance(data, list):
        for item in data:
            asset = item.get("attributes", {}).get("asset_identifier", "")
            asset_type = item.get("attributes", {}).get("asset_type", "")
            eligible = item.get("attributes", {}).get("eligible_for_bounty", False)

            if asset_type in ("URL", "DOMAIN") and eligible:
                domains.append(clean_domain(asset))
    elif isinstance(data, dict):
        for item in data.get("relationships", {}).get("structured_scopes", {}).get("data", []):
            asset = item.get("attributes", {}).get("asset_identifier", "")
            asset_type = item.get("attributes", {}).get("asset_type", "")
            eligible = item.get("attributes", {}).get("eligible_for_bounty", False)

            if asset_type in ("URL", "DOMAIN") and eligible:
                domains.append(clean_domain(asset))

    return sorted(set(d for d in domains if d))


def clean_domain(asset):
    """Extract clean domain from various formats."""
    # Remove protocol
    asset = re.sub(r'^https?://', '', asset)
    # Remove path
    asset = asset.split('/')[0]
    # Remove port
    asset = asset.split(':')[0]
    # Remove trailing dot
    asset = asset.rstrip('.')
    return asset.strip()


def parse_text_file(filepath):
    """Parse simple text file with domains/URLs."""
    domains = []
    with open(filepath) as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith('#'):
                domains.append(clean_domain(line))
    return sorted(set(d for d in domains if d))


def main():
    if len(sys.argv) < 2:
        print(f"Usage: {sys.argv[0]} <scope_file>")
        print(f"  Accepts: JSON (HackerOne export) or text file (one domain per line)")
        print(f"  Output: Clean domain list to stdout")
        print(f"\nExample:")
        print(f"  {sys.argv[0]} scope.json > domains.txt")
        print(f"  {sys.argv[0]} scope.json | subfinder -dL -")
        sys.exit(1)

    filepath = sys.argv[1]

    if not Path(filepath).exists():
        print(f"[!] File not found: {filepath}", file=sys.stderr)
        sys.exit(1)

    # Detect format
    if filepath.endswith('.json'):
        domains = parse_scope_json(filepath)
    else:
        domains = parse_text_file(filepath)

    if not domains:
        print("[!] No domains found in scope file", file=sys.stderr)
        sys.exit(1)

    # Output
    print(f"# Parsed {len(domains)} in-scope domains", file=sys.stderr)
    for domain in domains:
        print(domain)


if __name__ == "__main__":
    main()
