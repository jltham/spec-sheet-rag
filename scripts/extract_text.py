"""Turn each raw corpus file into page-level text: corpus/text/<doc_id>.jsonl, one {"page": n, "text": ...} per line.

PDF pages keep their real page numbers (so citations can be checked). HTML and Markdown pages are a single "page".
This is the naive baseline extraction; tables come out as flattened text, which is part of what the eval measures.
"""
import json, pathlib, re, sys
from html.parser import HTMLParser

ROOT = pathlib.Path(__file__).resolve().parent.parent
RAW, OUT = ROOT / "corpus" / "raw", ROOT / "corpus" / "text"


class _Text(HTMLParser):
    SKIP = {"script", "style", "noscript", "svg", "nav", "footer", "header"}
    BLOCK = {"p", "div", "li", "tr", "h1", "h2", "h3", "h4", "h5", "h6", "br", "table", "section"}

    def __init__(self):
        super().__init__(); self.parts, self.skip = [], 0

    def handle_starttag(self, tag, attrs):
        if tag in self.SKIP: self.skip += 1
        elif tag in self.BLOCK: self.parts.append("\n")
        elif tag in ("td", "th"): self.parts.append(" | ")

    def handle_endtag(self, tag):
        if tag in self.SKIP and self.skip: self.skip -= 1

    def handle_data(self, data):
        if not self.skip: self.parts.append(data)


def html_text(s: str) -> str:
    p = _Text(); p.feed(s)
    t = "".join(p.parts)
    t = re.sub(r"[ \t\xa0]+", " ", t)
    return re.sub(r"\n\s*\n+", "\n", t).strip()


def pages(path: pathlib.Path):
    if path.suffix == ".pdf":
        from pypdf import PdfReader
        for i, pg in enumerate(PdfReader(path).pages, 1):
            yield i, (pg.extract_text() or "").strip()
    elif path.suffix == ".html":
        yield 1, html_text(path.read_text(errors="ignore"))
    elif path.suffix in (".md", ".csv"):
        yield 1, path.read_text(errors="ignore")
    elif path.suffix == ".json":
        return  # MLPerf summaries are structured data, handled separately


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    for f in sorted(RAW.iterdir()):
        rows = [{"page": n, "text": t} for n, t in pages(f)]
        if not rows: continue
        with open(OUT / f"{f.stem}.jsonl", "w") as o:
            for r in rows: o.write(json.dumps(r) + "\n")
        chars = sum(len(r["text"]) for r in rows)
        print(f"{f.stem:40} pages={len(rows):3} chars={chars}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
