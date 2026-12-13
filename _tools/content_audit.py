#!/usr/bin/env python3
"""Report chapter depth (text word count) and 'verify latest' markers."""
import re
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
SKIP = {"index.html", "assets"}


def text_words(html: str) -> int:
    t = re.sub(r"<script[^>]*>[\s\S]*?</script>", " ", html, flags=re.I)
    t = re.sub(r"<style[^>]*>[\s\S]*?</style>", " ", t, flags=re.I)
    t = re.sub(r"<[^>]+>", " ", t)
    return len(t.split())


def main():
    thin_math = []
    verify = []
    for folder in sorted(ROOT.iterdir()):
        if not folder.is_dir() or folder.name.startswith("_"):
            continue
        for p in sorted(folder.glob("*.html")):
            if p.name == "index.html":
                continue
            raw = p.read_text(encoding="utf-8", errors="replace")
            w = text_words(raw)
            if folder.name == "01-Maths-Paper-I" and w < 2000:
                thin_math.append((w, p.relative_to(ROOT)))
            if re.search(r"verify latest|verify\)", raw, re.I):
                verify.append(p.relative_to(ROOT))
    print("=== Maths Paper I chapters under 2000 words (text) ===")
    for w, rel in sorted(thin_math):
        print(f"  {w:5d}  {rel}")
    print(f"\n=== Chapters with 'verify latest' (or similar): {len(verify)} ===")
    for rel in verify[:20]:
        print(f"  {rel}")
    if len(verify) > 20:
        print(f"  ... and {len(verify) - 20} more")


if __name__ == "__main__":
    main()