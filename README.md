# Website Security Checker

Lightweight checker for HTTPS, security headers, and exposed sensitive paths — a fast first pass I run when taking over or auditing a website.

## Features
- Checks the site responds over HTTPS and reports the HTTP status
- Verifies five key security headers: Strict-Transport-Security, X-Content-Type-Options, X-Frame-Options, Content-Security-Policy, Referrer-Policy
- Probes for commonly exposed sensitive files (`/.env`, `/.git/config`, `/wp-config.php.bak`, `/backup.zip`) and warns if any are publicly reachable
- **headers.py** — header definitions and present/missing analysis, reusable in other tools
- **report.py** — formats results as a clean console report with a summary score
- Zero external dependencies: Python standard library only

## Tech stack
- Python 3 (standard library: `urllib.request`, `urllib.error`)

## Run
```bash
python check_site.py https://example.com
```

## Sample output
Sample run against `https://github.com`:

```text
https://github.com -> HTTP 200
Strict-Transport-Security present
X-Content-Type-Options present
X-Frame-Options present
Content-Security-Policy present
Referrer-Policy present
```

All five security headers present, HTTP 200, and no exposed sensitive paths found — a clean result. Sites missing headers are reported line-by-line as `MISSING`, and any exposed file raises a `WARNING exposed: <path>` line.

## Project structure
```text
check_site.py   CLI entry point: fetch, check, report
headers.py      security-header definitions and analysis
report.py       console report formatting and scoring
```

## Roadmap
- [ ] Check TLS certificate expiry and protocol versions
- [ ] Cookie flags audit (Secure, HttpOnly, SameSite)
- [ ] Batch mode: scan a list of sites and export CSV/JSON
- [ ] Severity scoring with remediation hints per missing header

Author: Usman Saleem — Website & CMS Administrator, MSc Cyber Security
