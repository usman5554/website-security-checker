"""Basic website security checks: HTTPS, headers, exposed files."""
import sys,urllib.request,urllib.error
HEADERS=["Strict-Transport-Security","X-Content-Type-Options","X-Frame-Options","Content-Security-Policy","Referrer-Policy"]
EXPOSED=["/.env","/.git/config","/wp-config.php.bak","/backup.zip"]
def fetch(url):
    req=urllib.request.Request(url,headers={"User-Agent":"security-checker/1.0"})
    try:
        with urllib.request.urlopen(req,timeout=10) as r: return r.status,dict(r.headers)
    except urllib.error.HTTPError as e: return e.code,dict(e.headers or {})
def main(base):
    base=base.rstrip("/"); status,headers=fetch(base); print(f"{base} -> HTTP {status}")
    for h in HEADERS: print(h,"present" if h in headers else "MISSING")
    for path in EXPOSED:
        code,_=fetch(base+path)
        if code==200: print(f"WARNING exposed: {path}")
if __name__=="__main__": main(sys.argv[1])
