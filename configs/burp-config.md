# Burp Suite Configuration — Bug Bounty Setup

Optimize Burp Suite for efficient bug bounty hunting.

---

## Browser Proxy Setup

### Firefox (Recommended)
1. Install FoxyProxy extension
2. Add proxy: `127.0.0.1:8080` (HTTP)
3. Toggle proxy on/off with FoxyProxy icon

### Import CA Certificate
1. Browse to `http://burp` with proxy enabled
2. Download CA certificate
3. Firefox: Settings → Privacy → Certificates → Import
4. Check "Trust this CA to identify websites"

---

## Scope Configuration

### Target Scope
1. Target → Scope settings
2. Add target: `.*\.target\.com$`
3. Check: "Use advanced scope control"

### Reduce Noise
- Proxy → HTTP history → Filter: "Show only in-scope items"
- Dashboard → Disable "Audit items from proxy"
- Logger → Filter by scope

---

## Match & Replace Rules

Proxy → Options → Match and Replace:

| Type | Match | Replace | Use Case |
|---|---|---|---|
| Request header | ` ` | `X-Forwarded-For: 127.0.0.1` | IP-based bypass |
| Request header | ` ` | `X-Original-URL: /admin` | URL-based bypass |
| Request header | ` ` | `X-Custom-IP-Authorization: 127.0.0.1` | Custom header bypass |

---

## Essential Extensions

### Must-Have
| Extension | Purpose | Install From |
|---|---|---|
| **Autorize** | Automated authorization testing | BApp Store |
| **Logger++** | Advanced logging with regex filters | BApp Store |
| **Param Miner** | Hidden parameter discovery | BApp Store |

### Recommended
| Extension | Purpose |
|---|---|
| **Active Scan++** | Extended active scanning checks |
| **Hackvertor** | Encoding/decoding in requests |
| **JSON Beautifier** | Format JSON responses |
| **Turbo Intruder** | High-speed fuzzing (race conditions) |
| **HTTP Request Smuggler** | Request smuggling detection |
| **JWT Editor** | JWT manipulation and testing |
| **InQL** | GraphQL introspection and testing |

---

## Autorize Setup (IDOR/Access Control)

1. Install Autorize from BApp Store
2. Login as User A (low-privilege) in main browser
3. Copy User A's session cookie/token
4. Paste into Autorize's "Cookie" field
5. Browse application as User B (or admin)
6. Autorize automatically replays requests with User A's session
7. Green = authorized (potential IDOR), Red = blocked (correct), Yellow = different response

---

## Intruder Payloads

### IDOR Testing
- Payload type: Numbers
- From: 1, To: 1000, Step: 1

### Password Spray
- Payload type: Simple list
- Load from: `/usr/share/seclists/Passwords/Common-Credentials/top-100.txt`

### Directory Brute Force
- Payload type: Simple list
- Load from: `/usr/share/seclists/Discovery/Web-Content/common.txt`

---

## Session Handling Rules

For testing authenticated endpoints:

1. Project options → Sessions → Session handling rules
2. Add rule: "Check session is valid"
3. Add rule: "Use cookies from Burp's cookie jar"
4. Set scope to target domain

---

## Tips

- Save project files regularly: File → Save project
- Use Repeater tabs for organized testing (rename tabs by endpoint)
- Right-click → "Copy as curl command" for report PoC
- Use Comparer to diff authorized vs unauthorized responses
- Enable passive scanner for background vulnerability detection
- Use Search (Ctrl+F) in HTTP history to find specific patterns
- Export findings as HTML report for your records
