#!/usr/bin/env python3
"""
generate_stats.py — يولّد بطاقة إحصاءات GitHub داخل المستودع دون خدمات خارجية.

المبادئ:
  - المستودعات العامة الأصلية فقط: تُستبعد المستودعات المنسوخة (forks) والمؤرشفة والخاصة.
  - لا تضخيم: كل رقم يُقرأ مباشرة من GitHub REST API في لحظة التوليد.
  - لغات الترميز (HTML/CSS) تُستبعد من ترتيب لغات البرمجة ويُذكر ذلك في البطاقة.

يعتمد على GitHub CLI (`gh`) المتوفر في GitHub Actions مع GH_TOKEN.
التشغيل:
    python scripts/generate_stats.py
"""
from __future__ import annotations

import datetime as dt
import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONFIG = ROOT / "config" / "profile.json"
OUT_DIR = ROOT / "assets" / "stats"

SANS = "'Segoe UI', 'Helvetica Neue', Helvetica, Arial, sans-serif"
MONO = "'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace"
MARKUP = {"HTML", "CSS", "SCSS", "Less"}

THEMES = {
    "dark": {"surface": "#0B1630", "stroke": "#1A2B55", "text": "#F5F8FF", "muted": "#9FB2D6",
             "bar": "#3B8CFF", "track": "#16264A", "accent": "#22D3EE"},
    "light": {"surface": "#FFFFFF", "stroke": "#D5E1F7", "text": "#0A1A3F", "muted": "#3D5180",
              "bar": "#2563EB", "track": "#EAF1FF", "accent": "#0891B2"},
}


def gh(path: str):
    """يستدعي GitHub REST عبر gh ويعيد JSON، أو None عند الرفض."""
    res = subprocess.run(["gh", "api", path], capture_output=True, text=True)
    if res.returncode != 0:
        return None
    return json.loads(res.stdout)


def discover_repos(cfg: dict) -> list[dict]:
    """يجلب قائمة المستودعات العامة؛ وعند تعذر نقطة المستخدم يرجع إلى القائمة الاحتياطية في الإعداد."""
    user = cfg["github_user"]
    listing = gh(f"users/{user}/repos?per_page=100&type=owner")
    if listing is None:
        listing = [r for name in cfg["fallback_repos"] if (r := gh(f"repos/{user}/{name}"))]
    # مستودعات مستبعدة صراحةً (مثل مستودع فارغ لا يمثل مشروعاً)
    excluded = {n.lower() for n in cfg.get("exclude_repos", [])} | {user.lower()}
    return [r for r in listing
            if not r.get("fork") and not r.get("private") and not r.get("archived")
            and r["name"].lower() not in excluded]


def collect(cfg: dict) -> dict:
    repos = discover_repos(cfg)
    user = cfg["github_user"]
    langs: dict[str, int] = {}
    releases = 0
    for r in repos:
        for lang, n in (gh(f"repos/{user}/{r['name']}/languages") or {}).items():
            langs[lang] = langs.get(lang, 0) + n
        releases += len(gh(f"repos/{user}/{r['name']}/releases?per_page=100") or [])
    code = {k: v for k, v in langs.items() if k not in MARKUP}
    total = sum(code.values()) or 1
    ranked = sorted(code.items(), key=lambda kv: kv[1], reverse=True)
    top = [(k, 100 * v / total) for k, v in ranked[:6]]
    other = 100 - sum(p for _, p in top)
    if other >= 0.5:
        top.append(("Other", other))
    return {
        "repos": len(repos),
        # أسماء المستودعات المحتسبة (كلها عامة) لشفافية الأرقام
        "repo_names": sorted(r["name"] for r in repos),
        "stars": sum(r.get("stargazers_count", 0) for r in repos),
        "releases": releases,
        "languages": len(code),
        "top": top,
        "date": dt.date.today().isoformat(),
    }


def card(mode: str, s: dict) -> str:
    t = THEMES[mode]
    W, H = 1000, 300
    tiles = [("Public original repositories", s["repos"]), ("Stars", s["stars"]),
             ("Published releases", s["releases"]), ("Programming languages", s["languages"])]
    parts = []
    # أربع بطاقات رقمية (شبكة 2×2) على اليسار
    for i, (label, value) in enumerate(tiles):
        x = 32 + (i % 2) * 200
        y = 36 + (i // 2) * 112
        parts.append(f'<rect x="{x}" y="{y}" width="184" height="96" rx="10" fill="{t["track"]}"/>')
        parts.append(f'<text x="{x+18}" y="{y+52}" font-size="34" font-weight="700" fill="{t["text"]}">{value}</text>')
        parts.append(f'<text x="{x+18}" y="{y+78}" font-size="13" fill="{t["muted"]}">{label}</text>')
    # ترتيب اللغات: أعمدة أفقية بلون واحد مع النسبة مكتوبة مباشرة
    bx, bw, y0, row = 600, 270, 52, 30
    parts.append(f'<text x="464" y="40" font-size="15" font-weight="600" fill="{t["text"]}">Languages by code volume</text>')
    for i, (lang, pct) in enumerate(s["top"]):
        y = y0 + i * row
        parts.append(f'<text x="{bx-14}" y="{y+16}" text-anchor="end" font-size="14" fill="{t["text"]}">{lang}</text>')
        parts.append(f'<rect x="{bx}" y="{y+4}" width="{bw}" height="14" rx="4" fill="{t["track"]}"/>')
        w = max(bw * pct / 100, 3)
        parts.append(f'<rect x="{bx}" y="{y+4}" width="{w:.1f}" height="14" rx="4" fill="{t["bar"]}"/>')
        parts.append(f'<text x="{bx+bw+12}" y="{y+16}" font-family="{MONO}" font-size="13" fill="{t["text"]}">{pct:.1f}%</text>')
    parts.append(f'<text x="32" y="{H-18}" font-size="12" fill="{t["muted"]}">Public, non-fork repositories only · markup (HTML/CSS) excluded from the language ranking · '
                 f'generated {s["date"]} from the GitHub API</text>')
    body = "\n  ".join(parts)
    desc = (f'{s["repos"]} public original repositories, {s["stars"]} stars, {s["releases"]} releases. Languages: '
            + ", ".join(f"{k} {p:.1f}%" for k, p in s["top"]))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t d">
  <title id="t">GitHub activity overview</title>
  <desc id="d">{desc}</desc>
  <rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="14" fill="{t["surface"]}" stroke="{t["stroke"]}"/>
  <g font-family="{SANS}">
  {body}
  </g>
</svg>
'''


def main() -> None:
    cfg = json.loads(CONFIG.read_text(encoding="utf-8"))
    stats = collect(cfg)
    if stats["repos"] == 0:
        raise SystemExit("No repositories visible: refusing to overwrite the cards with zeros.")
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for mode in THEMES:
        (OUT_DIR / f"overview-{mode}.svg").write_text(card(mode, stats), encoding="utf-8")
    (OUT_DIR / "stats.json").write_text(json.dumps(stats, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(stats, indent=2))


if __name__ == "__main__":
    main()
