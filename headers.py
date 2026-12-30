"""Security-header definitions and analysis."""

SECURITY_HEADERS = {
    "Strict-Transport-Security": "Forces HTTPS, preventing downgrade attacks",
    "X-Content-Type-Options": "Stops MIME-type sniffing",
    "X-Frame-Options": "Prevents clickjacking via iframes",
    "Content-Security-Policy": "Restricts where scripts/styles may load from",
    "Referrer-Policy": "Controls how much referrer data is leaked",
}

EXPOSED_PATHS = ["/.env", "/.git/config", "/wp-config.php.bak", "/backup.zip"]


def check_headers(headers):
    """Return a list of (header, present, purpose) for a header dict."""
    present = {name.lower() for name in headers}
    return [
        (name, name.lower() in present, purpose)
        for name, purpose in SECURITY_HEADERS.items()
    ]


def header_score(headers):
    """Fraction of recommended headers present, 0.0-1.0."""
    results = check_headers(headers)
    return sum(1 for _, ok, _ in results if ok) / len(results)
