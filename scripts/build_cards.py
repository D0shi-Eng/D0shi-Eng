#!/usr/bin/env python3
"""
build_cards.py — يولّد بطاقات المشاريع وأزرار التواصل ولوحة التقنيات، ويحدّث قسم المشاريع في README.

لإضافة مشروع: أضف عنصراً إلى config/projects.json ثم شغّل السكربت.

التشغيل:
    python scripts/build_cards.py
"""
from __future__ import annotations

import json
import re
import textwrap
from html import escape

from build_assets import ASSETS, MONO, ROOT, SANS, THEMES, write

USER = "D0shi-Eng"
ICONS = json.loads((ROOT / "config" / "icons.json").read_text(encoding="utf-8"))
PROJECTS = json.loads((ROOT / "config" / "projects.json").read_text(encoding="utf-8"))

# ألوان اللغات كما يعرضها GitHub
LANG_COLORS = {"TypeScript": "#3178C6", "Rust": "#DEA584", "Python": "#3572A5", "JavaScript": "#F1E05A"}

SOCIAL = [("telegram", "Telegram"), ("x", "@Abdulr3hm33n"), ("orcid", "ORCID"), ("file-text", "Papers")]

STACK = [
    ("Languages", ["typescript", "rust", "python", "javascript"]),
    ("AI", ["pytorch", "huggingface", "ollama", "modelcontextprotocol"]),
    ("Apps", ["tauri", "electron", "react", "nextdotjs", "fastapi", "fastify"]),
    ("Infrastructure", ["docker", "postgresql", "sqlite", "redis", "githubactions"]),
]

START, END = "<!-- projects:start -->", "<!-- projects:end -->"


def chip_width(text: str, size: float = 11.5) -> float:
    """عرض تقريبي للنص بخط النظام (لا يمكن قياسه داخل SVG)."""
    return len(text) * size * 0.58 + 18


def project_card(mode: str, p: dict) -> str:
    t = THEMES[mode]
    accent = t[p["accent"]]
    W, H, GAP = 410, 176, 8  # هامش شفاف أسفل البطاقة كي لا تلتصق البطاقات على الجوال
    lines = textwrap.wrap(p["text"], 56)
    if len(lines) > 3:
        raise SystemExit(f"{p['repo']}: description needs {len(lines)} lines, the card fits 3")
    body = "".join(f'<text x="20" y="{88 + i * 19}" font-size="13.5" fill="{t["muted"]}">{escape(ln)}</text>'
                   for i, ln in enumerate(lines))
    chips, x = [], W - 20.0
    for c in reversed(p["chips"]):
        w = chip_width(c)
        x -= w
        chips.append(f'<rect x="{x:.1f}" y="142" width="{w:.1f}" height="21" rx="10.5" fill="{accent}" fill-opacity="0.12"/>'
                     f'<text x="{x + w / 2:.1f}" y="156.5" text-anchor="middle" font-size="11.5" fill="{accent}">{escape(c)}</text>')
        x -= 6
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H + GAP}" viewBox="0 0 {W} {H + GAP}" role="img" aria-labelledby="t d">
  <title id="t">{escape(p["name"])}</title>
  <desc id="d">{escape(p["text"])}</desc>
  <rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="12" fill="{t["surface"]}" stroke="{t["grid"]}"/>
  <g font-family="{SANS}">
  <rect x="20" y="20" width="40" height="40" rx="10" fill="{accent}" fill-opacity="0.14"/>
  <g transform="translate(29 29) scale(0.917)" fill="none" stroke="{accent}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{ICONS["line"][p["icon"]]}</g>
  <text x="74" y="37" font-size="18" font-weight="700" fill="{t["text"]}">{escape(p["name"])}</text>
  <text x="74" y="56" font-family="{MONO}" font-size="10.5" letter-spacing="1.2" fill="{accent}">{escape(p["tag"])}</text>
  {body}
  <circle cx="26" cy="152.5" r="5.5" fill="{LANG_COLORS[p["lang"]]}"/>
  <text x="38" y="157" font-size="12.5" fill="{t["muted"]}">{p["lang"]}</text>
  {"".join(chips)}
  </g>
</svg>
'''


def social_button(mode: str, icon: str, label: str) -> str:
    t = THEMES[mode]
    if icon in ICONS["brand"]:
        glyph = f'<path fill="{t["blue"]}" d="{ICONS["brand"][icon]["path"]}"/>'
    else:
        glyph = f'<g fill="none" stroke="{t["blue"]}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">{ICONS["line"][icon]}</g>'
    W, H = round(len(label) * 8.4 + 58), 36
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{escape(label)}">
  <rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="8" fill="{t["surface"]}" stroke="{t["grid"]}"/>
  <g transform="translate(14 10) scale(0.667)">{glyph}</g>
  <text x="38" y="23" font-family="{SANS}" font-size="14" font-weight="600" fill="{t["text"]}">{escape(label)}</text>
</svg>
'''


def stack_panel(mode: str) -> str:
    t = THEMES[mode]
    W, row = 840, 52
    H = len(STACK) * row + 20
    parts = []
    for i, (group, keys) in enumerate(STACK):
        y = 16 + i * row
        parts.append(f'<text x="24" y="{y + 23}" font-size="13" font-weight="600" fill="{t["muted"]}">{group}</text>')
        x = 142.0
        for k in keys:
            icon = ICONS["brand"][k]
            w = len(icon["label"]) * 7.4 + 52
            parts.append(f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="36" rx="8" fill="{t["blue"]}" fill-opacity="0.09"/>'
                         f'<path transform="translate({x + 12:.1f} {y + 10}) scale(0.667)" fill="{t["blue"]}" d="{icon["path"]}"/>'
                         f'<text x="{x + 35:.1f}" y="{y + 23}" font-size="13.5" fill="{t["text"]}">{icon["label"]}</text>')
            x += w + 8
        if x - 8 > W - 16:
            raise SystemExit(f"stack row '{group}' overflows the panel")
    body = "\n  ".join(parts)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t">
  <title id="t">Tech stack used in public projects</title>
  <rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="12" fill="{t["surface"]}" stroke="{t["grid"]}"/>
  <g font-family="{SANS}">
  {body}
  </g>
</svg>
'''


def readme_block() -> str:
    """بطاقتان في السطر على الشاشات الواسعة، وبطاقة واحدة على الجوال (العرض ثابت لا نسبة مئوية)."""
    cards = []
    for p in PROJECTS:
        base = f"assets/projects/{p['repo'].lower()}"
        alt = escape(f"{p['name']} — {p['text']}")
        cards.append(f'<a href="https://github.com/{USER}/{p["repo"]}"><picture>'
                     f'<source media="(prefers-color-scheme: dark)" srcset="{base}-dark.svg">'
                     f'<img src="{base}-light.svg" width="410" alt="{alt}"></picture></a>')
    return f'{START}\n<p align="center">\n' + "\n".join(cards) + f"\n</p>\n{END}"


def main() -> None:
    for mode in ("dark", "light"):
        for p in PROJECTS:
            write(ASSETS / "projects" / f"{p['repo'].lower()}-{mode}.svg", project_card(mode, p))
        for icon, label in SOCIAL:
            write(ASSETS / "social" / f"{icon}-{mode}.svg", social_button(mode, icon, label))
        write(ASSETS / "stack" / f"stack-{mode}.svg", stack_panel(mode))
    readme = ROOT / "README.md"
    text = readme.read_text(encoding="utf-8")
    new, n = re.subn(re.escape(START) + ".*?" + re.escape(END), lambda _: readme_block(), text, flags=re.S)
    if n != 1:
        raise SystemExit(f"README.md must contain exactly one {START} … {END} block")
    readme.write_text(new, encoding="utf-8")


if __name__ == "__main__":
    main()
