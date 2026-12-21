"""Download every source in corpus/sources.csv into corpus/raw/ and write corpus/manifest.csv.

The raw files are not committed (vendor copyright). The manifest pins each one by URL, SHA256,
size and retrieval date so the corpus can be rebuilt and drift detected.
"""
import os, csv, datetime, hashlib, pathlib, sys, urllib.parse, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
RAW = ROOT / "corpus" / "raw"
EXT = {"pdf": ".pdf", "web": ".html", "render": ".html", "json": ".json", "csv": ".csv"}
# Some vendor CDNs drop connections from non-browser user agents (AMD did), so send a browser UA.
UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131.0 Safari/537.36")


def fetch(url: str) -> tuple[bytes, str]:
    parts = urllib.parse.urlsplit(url)
    safe = urllib.parse.urlunsplit(parts._replace(path=urllib.parse.quote(parts.path, safe="/%")))
    req = urllib.request.Request(safe, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read(), r.headers.get("Content-Type", "")


def render(url: str) -> tuple[bytes, str]:
    """For JavaScript-built pages whose specs are not in the raw HTML (e.g. Cerebras)."""
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=os.environ.get("CHROMIUM_PATH") or None)
        page = b.new_page(user_agent=UA)
        page.goto(url, wait_until="networkidle", timeout=60000)
        html = page.content()
        b.close()
    return html.encode(), "text/html; rendered"


def main() -> int:
    RAW.mkdir(parents=True, exist_ok=True)
    today = datetime.date.today().isoformat()
    rows, failures = [], 0
    for src in csv.DictReader(open(ROOT / "corpus" / "sources.csv")):
        ext = ".md" if src["url"].endswith(".md") else EXT[src["kind"]]
        path = RAW / f"{src['doc_id']}{ext}"
        try:
            body, ctype = render(src["url"]) if src["kind"] == "render" else fetch(src["url"])
            path.write_bytes(body)
            status = "ok"
        except Exception as e:  # record and continue; a missing doc is data, not a crash
            body, ctype, status = b"", "", f"error: {e}"
            failures += 1
        rows.append({**src, "file": path.name if body else "", "content_type": ctype, "bytes": len(body),
                     "sha256": hashlib.sha256(body).hexdigest() if body else "", "retrieved": today,
                     "status": status})
        print(f"{status[:60]:60} {src['doc_id']}")
    with open(ROOT / "corpus" / "manifest.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader(); w.writerows(rows)
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
