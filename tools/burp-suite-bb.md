# Burp Suite — Manual Testing for Bug Bounty

The core tool for manual web application testing. Intercept, modify, and replay HTTP requests.

---

## Setup for Bug Bounty

### Browser Proxy Configuration
1. Install FoxyProxy extension in Firefox/Chrome
2. Set proxy to `127.0.0.1:8080`
3. Import Burp CA certificate for HTTPS interception

### Scope Configuration
1. Target → Scope → Add target domains
2. Enable "Use advanced scope control"
3. Add: `.*\.target\.com$` for wildcard matching
4. Proxy → Options → Enable "Don't send to Proxy history items out of scope"

---

## Key Features for Bug Bounty

### Proxy (Intercept & Modify)
- Intercept requests to modify parameters before they reach the server
- Use for: Changing IDs (IDOR), modifying prices, bypassing client-side validation

### Repeater (Replay & Modify)
- Send interesting requests to Repeater for manual testing
- Modify parameters, headers, methods and resend
- Use for: Testing different payloads, verifying vulnerabilities
- **Shortcut**: Ctrl+R from Proxy/Logger

### Intruder (Automated Fuzzing)
- Attack types: Sniper (single position), Battering Ram (same payload all positions), Pitchfork (parallel lists), Cluster Bomb (all combinations)
- Use for: ID enumeration, password spraying, parameter fuzzing
- **Shortcut**: Ctrl+I from Proxy/Logger

### Collaborator (Out-of-Band Detection)
- Generate unique URLs to detect blind vulnerabilities
- Use for: Blind XSS, Blind SSRF, DNS exfiltration, blind RCE
- Insert Collaborator URLs as payloads, check for callbacks

### Scanner (Automated)
- Right-click → "Do active scan" on specific endpoints
- Use for: Confirming suspected injection points
- Review results manually — scanners have false positives

---

## Bug Bounty Workflows

### IDOR Testing
1. Login as User A, browse the application
2. Send requests with object IDs to Repeater
3. Login as User B in a different browser
4. In Repeater, replace User A's token with User B's
5. Change object IDs and observe if User B can access User A's data
6. Test across all HTTP methods (GET, POST, PUT, DELETE)

### Authentication Testing
1. Capture login request in Proxy
2. Send to Repeater
3. Test: empty password, SQL injection in username, wrong case email
4. Capture password reset flow — test token predictability
5. Test JWT: change algorithm to "none", modify claims, use expired tokens

### Parameter Tampering
1. Intercept request with Proxy
2. Modify: prices, quantities, user roles, feature flags
3. Add hidden parameters discovered from JS analysis
4. Test: negative values, zero values, extremely large numbers, special characters

---

## Essential Extensions

| Extension | Purpose |
|---|---|
| **Autorize** | Automated authorization testing (detects IDOR/access control) |
| **Logger++** | Enhanced request/response logging with filtering |
| **Param Miner** | Discover hidden parameters and headers |
| **Active Scan++** | Extended scanner checks |
| **Hackvertor** | Encoding/decoding for payload crafting |
| **JSON Beautifier** | Format JSON responses for readability |
| **Turbo Intruder** | High-speed request sending (race conditions) |
| **HTTP Request Smuggler** | Detect HTTP request smuggling |

### Installing Extensions
1. Extender → BApp Store
2. Search for extension name
3. Click Install
4. Configure in extension's tab

---

## Match & Replace Rules

Useful for persistent header modifications:

| Rule | Use Case |
|---|---|
| Replace `X-Forwarded-For` header | IP-based access control bypass |
| Add `X-Original-URL` header | URL-based access control bypass |
| Replace `Referer` header | Referer-based auth bypass |
| Replace `Content-Type` | Content-type based filter bypass |

Setup: Proxy → Options → Match and Replace → Add

---

## Tips

- Use **Repeater** tabs liberally — keep original request in tab 1, modifications in tab 2+
- Name your Repeater tabs for organization during long hunts
- Use **Comparer** to diff responses between authorized and unauthorized requests
- Save your project file frequently (File → Save project)
- Use scope filters aggressively to reduce noise
- Autorize is the single most valuable bug bounty extension — set it up first
- For race conditions, use Turbo Intruder with the `race-single-packet-attack.py` template
- Export interesting requests as curl commands for your report PoC
