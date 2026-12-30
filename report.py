"""Console report formatting for website security checks."""
from headers import check_headers, header_score


def format_report(base, status, headers, exposed):
    """Build a plain-text report for one site."""
    lines = [f"{base} -> HTTP {status}"]
    for name, present, _purpose in check_headers(headers):
        lines.append(f"{name} {'present' if present else 'MISSING'}")
    for path in exposed:
        lines.append(f"WARNING exposed: {path}")
    score = round(header_score(headers) * 100)
    lines.append(f"Security headers score: {score}%")
    if score == 100 and not exposed:
        lines.append("Result: clean — all headers present, nothing exposed.")
    else:
        lines.append("Result: issues found — see MISSING/WARNING lines above.")
    return "\n".join(lines)


def print_report(base, status, headers, exposed):
    print(format_report(base, status, headers, exposed))
