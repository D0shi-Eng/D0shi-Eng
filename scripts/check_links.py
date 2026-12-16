#!/usr/bin/env python3
"""
check_links.py — يتحقق من جميع الروابط والأصول في README.md.

  - الأصول المحلية (src / srcset / href النسبية) يجب أن تكون موجودة في المستودع.
  - المراسي الداخلية (#about ...) يجب أن تطابق عنواناً أو id موجوداً.
  - الروابط الخارجية تُفحص عبر HTTP؛ ما يتعذر فحصه بسبب الشبكة يُبلَّغ عنه كـ UNREACHABLE لا كنجاح.

التشغيل:
    python scripts/check_links.py [--offline]
"""
from __future__ import annotations

import argparse
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
README = ROOT / "README.md"


def slug(heading: str) -> str:
    """يحاكي توليد GitHub للمراسي من العناوين."""
    s = re.sub(r"<[^>]+>", "", heading).strip().lower()
    s = re.sub(r"[^\w\- ]", "", s)
    return s.replace(" ", "-")


def collect(text: str) -> tuple[set[str], set[str], set[str]]:
    urls = set(re.findall(r'(?:href|src)="([^"]+)"', text))
    urls |= {u for u in re.findall(r'srcset="([^"]+)"', text)}
    urls |= set(re.findall(r"\]\(([^)\s]+)\)", text))
    anchors = {u for u in urls if u.startswith("#")}
    external = {u for u in urls if u.startswith("http")}
    local = urls - anchors - external
    return local, anchors, external


def check_external(url: str) -> str:
    req = urllib.request.Request(url, method="GET", headers={"User-Agent": "profile-link-check/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return f"OK {r.status}"
    except urllib.error.HTTPError as e:
        # بعض المواقع ترفض العملاء الآليين (403/429) رغم صحة الرابط
        return f"HTTP {e.code}"
    except Exception as e:  # noqa: BLE001 — أي خطأ شبكة يُبلّغ كما هو
        return f"UNREACHABLE ({type(e).__name__})"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--offline", action="store_true", help="skip external URLs")
    args = ap.parse_args()

    text = README.read_text(encoding="utf-8")
    local, anchors, external = collect(text)
    ids = {slug(h) for h in re.findall(r"^#{1,6}\s+(.+)$", text, re.M)}
    ids |= set(re.findall(r'id="([^"]+)"', text))

    failures = 0
    for path in sorted(local):
        ok = (ROOT / path).exists()
        failures += not ok
        print(f"{'OK  ' if ok else 'MISS'} local   {path}")
    for a in sorted(anchors):
        ok = a[1:] in ids
        failures += not ok
        print(f"{'OK  ' if ok else 'MISS'} anchor  {a}")
    if not args.offline:
        for url in sorted(external):
            res = check_external(url)
            bad = not res.startswith("OK")
            failures += bad
            print(f"{'OK  ' if not bad else 'WARN'} {res:<24} {url}")
    print(f"\n{failures} problem(s)")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
