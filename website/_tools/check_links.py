"""Check external links in the plan's HTML pages.
Usage (from the website folder): python3 _tools/check_links.py days/day-05.html [more files...]
Prints a status per unique URL. Exit code 1 if any link is BAD (404, DNS failure, etc.).
BLOCKED (401/403/429) means the site refuses scripts (e.g. LeetCode); the page usually exists.
"""
import re, subprocess, sys, concurrent.futures as cf

UA = "Mozilla/5.0 (Macintosh) link-checker"

def check(url):
    code = subprocess.run(["curl", "-sL", "-o", "/dev/null", "-m", "20", "-A", UA, "-w", "%{http_code}", url],
                          capture_output=True, text=True).stdout.strip()
    if code.startswith(("2", "3")): return url, f"OK {code}"
    if code in ("401", "403", "429"): return url, f"BLOCKED {code}"
    return url, f"BAD {code or 'no response'}"

urls = set()
for f in sys.argv[1:]:
    urls |= set(re.findall(r'href="(https?://[^"#]+)', open(f, encoding="utf-8").read()))
bad = 0
with cf.ThreadPoolExecutor(12) as ex:
    for url, status in sorted(ex.map(check, sorted(urls))):
        if status.startswith("BAD"): bad += 1
        print(f"{status:14} {url}")
print(f"\n{len(urls)} links, {bad} bad")
sys.exit(1 if bad else 0)
