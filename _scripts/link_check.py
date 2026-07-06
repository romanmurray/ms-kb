"""One-shot link checker for the vault.

Walks every .md file under ms-kb-vault/ excluding _project/, _archive/, and .obsidian/.
Extracts external URLs, dedupes, then runs HEAD requests in parallel.
Reports broken (4xx/5xx), redirected (3xx to a different host or path), and connection failures.
"""

import re
import urllib.request
import urllib.error
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor, as_completed
from collections import defaultdict

VAULT = Path("ms-kb-vault")
EXCLUDE_DIRS = {"_project", "_archive", ".obsidian"}
URL_RE = re.compile(r'https?://[^\s)"<>\]\\]+')

def collect_urls():
    """Returns dict of url -> list of (file, line_no) where it appears."""
    urls = defaultdict(list)
    for md in VAULT.rglob("*.md"):
        if any(part in EXCLUDE_DIRS for part in md.parts):
            continue
        try:
            text = md.read_text(encoding="utf-8")
        except Exception:
            continue
        for i, line in enumerate(text.splitlines(), 1):
            for match in URL_RE.findall(line):
                # strip common trailing punctuation
                url = match.rstrip(".,;:")
                # strip trailing closing brackets that the regex might have caught
                while url.endswith((")", "]", "}")):
                    url = url[:-1]
                urls[url].append((str(md).replace("\\", "/"), i))
    return urls

import time

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36"

# Hosts that require auth and reliably return 5xx to anonymous HEAD/GET — skip
SKIP_HOSTS = {
    "admin.microsoft.com",
}

def _try(url, method, timeout):
    req = urllib.request.Request(url, method=method, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return (resp.status, resp.url)

def check(url):
    """Returns (url, status, final_url, error). Retries 429s with backoff; falls back to GET on HEAD-rejection."""
    from urllib.parse import urlparse
    host = urlparse(url).hostname or ""

    if host in SKIP_HOSTS:
        return (url, -1, None, "skipped (auth-required host)")

    # Microsoft Learn / docs pages are heavy and rate-limit aggressively — give them more room
    is_microsoft = host.endswith("microsoft.com") or host.endswith("learn.microsoft.com")
    timeout = 30 if is_microsoft else 15

    # Try HEAD, then GET, with up to 3 retries on 429
    for attempt in range(3):
        for method in ("HEAD", "GET"):
            try:
                status, final = _try(url, method, timeout)
                return (url, status, final, None)
            except urllib.error.HTTPError as e:
                if e.code == 429:
                    time.sleep(2 ** attempt + 1)  # 2s, 3s, 5s
                    break  # retry from HEAD
                if e.code in (405, 403, 501) and method == "HEAD":
                    continue  # try GET
                return (url, e.code, None, str(e))
            except Exception as e:
                if "timed out" in str(e).lower() and method == "HEAD":
                    continue  # try GET
                return (url, 0, None, str(e))
    return (url, 429, None, "rate-limited after retries")

def main():
    urls = collect_urls()
    print(f"Found {len(urls)} unique URLs across vault.")

    results = []
    # Lower concurrency — learn.microsoft.com 429s aggressively above ~6 parallel
    with ThreadPoolExecutor(max_workers=6) as pool:
        futures = {pool.submit(check, u): u for u in urls}
        for i, fut in enumerate(as_completed(futures), 1):
            results.append(fut.result())
            if i % 50 == 0:
                print(f"  checked {i}/{len(urls)}")

    broken = []
    redirected = []
    skipped = []
    ok = 0
    for url, status, final, err in results:
        if status == -1:
            skipped.append((url, err, urls[url]))
        elif 200 <= status < 300:
            ok += 1
        elif status in (301, 302, 303, 307, 308):
            if final and final != url:
                redirected.append((url, status, final, urls[url]))
            else:
                ok += 1
        elif 400 <= status < 600:
            broken.append((url, status, err, urls[url]))
        elif status == 0:
            broken.append((url, 0, err, urls[url]))
        else:
            ok += 1

    print(f"\nResults: {ok} ok, {len(redirected)} redirected, {len(broken)} broken/error, {len(skipped)} skipped")

    out = ["# Link check results", ""]
    out.append(f"- Total unique URLs: {len(urls)}")
    out.append(f"- OK: {ok}")
    out.append(f"- Redirected: {len(redirected)}")
    out.append(f"- Broken / error: {len(broken)}")
    out.append(f"- Skipped (auth-required): {len(skipped)}")
    out.append("")
    if skipped:
        out.append("## Skipped (require authentication; not validated)")
        out.append("")
        for url, reason, locs in sorted(skipped, key=lambda x: x[0]):
            out.append(f"- `{url}` — {reason} ({len(locs)} usage(s))")
        out.append("")

    if broken:
        out.append("## Broken or unreachable")
        out.append("")
        for url, status, err, locs in sorted(broken, key=lambda x: x[0]):
            label = f"HTTP {status}" if status else f"error: {err}"
            out.append(f"- **{label}** — {url}")
            for f, ln in locs[:5]:
                out.append(f"    - {f}:{ln}")
            if len(locs) > 5:
                out.append(f"    - ...and {len(locs) - 5} more")
        out.append("")

    if redirected:
        out.append("## Redirected (URL works but moved — update to canonical)")
        out.append("")
        for url, status, final, locs in sorted(redirected, key=lambda x: x[0]):
            out.append(f"- **{status}** `{url}`")
            out.append(f"    - → `{final}`")
            for f, ln in locs[:5]:
                out.append(f"    - {f}:{ln}")
            if len(locs) > 5:
                out.append(f"    - ...and {len(locs) - 5} more")
        out.append("")

    Path("findings-link-check.md").write_text(
        "\n".join(out), encoding="utf-8"
    )
    print("Wrote findings-link-check.md (repo root)")

if __name__ == "__main__":
    main()
