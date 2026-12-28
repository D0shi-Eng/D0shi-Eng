#!/usr/bin/env python3
"""
build_assets.py — يولّد الأصول البصرية الثابتة لواجهة الحساب.

يُنتج هذا السكربت:
  - شعار الواجهة (Hero banner) بنسختين داكنة وفاتحة.
  - شكل نتائج ANA-ECC من ملفات النتائج الخام المنشورة.
  - رمز QR حقيقي لرابط مجتمع Electron AI مع التحقق من قراءته.
  - زر الانضمام إلى Telegram وفاصل الأقسام.

التشغيل:
    python scripts/build_assets.py [--ana-results PATH_TO_v04_llm.json]

المتطلبات: Python 3.10+ و segno (لرمز QR). مكتبة opencv اختيارية للتحقق من القراءة.
"""
from __future__ import annotations

import argparse
import json
import math
import random
import statistics
from pathlib import Path

# جذر المستودع ومجلدات الأصول
ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"

# رابط المجتمع الرسمي — المصدر الوحيد لرمز QR وزر الانضمام
TELEGRAM_URL = "https://t.me/Electron_AI1"

# خطوط النظام فقط: GitHub يعرض SVG داخل <img> دون تحميل خطوط خارجية
SANS = "'Segoe UI', 'Helvetica Neue', Helvetica, Arial, sans-serif"
MONO = "'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace"

# عبارات الشعار المتبدّلة
HERO_LINES = [
    "Building AI agents that ask before they act",
    "Separating what a model knows from how it reasons",
    "Local-first tools, open source, on your own machine",
    "Teaching AI from scratch, in Arabic and English",
]

# لوحة الألوان الموحّدة للهوية (داكن / فاتح)
THEMES = {
    "dark": {
        "bg0": "#050B1F", "bg1": "#0A1A3F", "surface": "#0B1630",
        "text": "#F5F8FF", "muted": "#9FB2D6", "faint": "#5E7299",
        "blue": "#3B8CFF", "cyan": "#22D3EE", "violet": "#7C5CFF",
        "edge": "#3B8CFF", "grid": "#1A2B55", "base": "#64748B",
    },
    "light": {
        "bg0": "#FFFFFF", "bg1": "#EAF1FF", "surface": "#FFFFFF",
        "text": "#0A1A3F", "muted": "#3D5180", "faint": "#7C8DB0",
        "blue": "#2563EB", "cyan": "#0891B2", "violet": "#6A4CE2",
        "edge": "#2563EB", "grid": "#D5E1F7", "base": "#7C8AA0",
    },
}


def write(path: Path, content: str) -> None:
    """يكتب الملف بترميز UTF-8 وينشئ المجلد عند الحاجة."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    print(f"wrote {path.relative_to(ROOT)} ({path.stat().st_size} B)")


# ---------------------------------------------------------------------------
# شعار الواجهة: نص هندسي على اليسار وشبكة عصبية مجرّدة على اليمين
# ---------------------------------------------------------------------------
def neural_lattice(t: dict, x0: int, y0: int, w: int, h: int, seed: int = 7) -> str:
    """يرسم شبكة طبقات عصبية حتمية (البذرة ثابتة كي يبقى الناتج مستقراً بين التشغيلات)."""
    rng = random.Random(seed)
    layers = [5, 7, 9, 7, 5, 3]
    cols = []
    for i, n in enumerate(layers):
        x = x0 + i * w / (len(layers) - 1)
        ys = [y0 + h / 2 + (j - (n - 1) / 2) * (h / 9.5) for j in range(n)]
        cols.append([(x, y) for y in ys])

    edges, nodes = [], []
    for a, b in zip(cols, cols[1:]):
        for (xa, ya) in a:
            for (xb, yb) in b:
                if rng.random() < 0.42:
                    op = 0.10 + rng.random() * 0.22
                    edges.append(
                        f'<line x1="{xa:.1f}" y1="{ya:.1f}" x2="{xb:.1f}" y2="{yb:.1f}" '
                        f'stroke="{t["edge"]}" stroke-opacity="{op:.2f}" stroke-width="1"/>'
                    )
    # مسار "نشط" واحد يُبرز كيف يجلب النظام الذرّة المطلوبة فقط
    path_pts = [rng.choice(c) for c in cols]
    d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in path_pts)
    active = (f'<path class="flow" d="{d}" fill="none" stroke="url(#activeGrad)" stroke-width="2.2" '
              f'stroke-linecap="round" stroke-linejoin="round" opacity="0.95"/>')
    hot = set(path_pts)
    for c in cols:
        for (x, y) in c:
            if (x, y) in hot:
                nodes.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="9" fill="{t["cyan"]}" opacity="0.18"/>')
                nodes.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.2" fill="{t["cyan"]}"/>')
            else:
                nodes.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.2" fill="{t["bg1"]}" '
                             f'stroke="{t["blue"]}" stroke-opacity="0.75" stroke-width="1.3"/>')
    return "\n    ".join(edges + [active] + nodes)


def banner(mode: str) -> str:
    t = THEMES[mode]
    W, H = 1280, 340
    # نقاط شبكية خافتة في الخلفية بأسلوب ورق المختبر
    dots_svg = f'<rect width="{W}" height="{H}" fill="url(#dots)"/>'
    lattice = neural_lattice(t, 760, 40, 440, 260)
    # مدار يستلهم شعار Electron AI دون نسخه
    orbit = (f'<ellipse cx="980" cy="170" rx="285" ry="86" fill="none" stroke="url(#orbitGrad)" '
             f'stroke-width="1.6" transform="rotate(-14 980 170)" opacity="0.85"/>'
             f'<circle cx="1238" cy="104" r="6" fill="{t["cyan"]}"/>'
             f'<circle cx="1238" cy="104" r="13" fill="{t["cyan"]}" opacity="0.2"/>')
    # عبارات متبدّلة في الشعار؛ تبقى الأولى ثابتة لمن يفضّل تقليل الحركة
    cycle = 4 * len(HERO_LINES)
    rotating = "\n    ".join(
        f'<text class="r" style="animation-delay:{i * 4 - cycle}s" x="72" y="264" font-size="19" fill="{t["muted"]}">{line}</text>'
        for i, line in enumerate(HERO_LINES))
    bg_fill = "url(#bgGrad)"
    border = (f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="18" fill="none" '
              f'stroke="{t["grid"]}"/>') if mode == "light" else ""
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="title desc">
  <title id="title">Abdulrahman AL-Doshi — AI Researcher &amp; Software Systems Architect</title>
  <desc id="desc">Knowledge-centric neural architectures, local-first AI infrastructure and secure agent tooling.</desc>
  <style>
    .r {{ opacity: 0; animation: swap {cycle}s infinite; }}
    .flow {{ stroke-dasharray: 10 8; animation: flow 1.6s linear infinite; }}
    @keyframes swap {{ 0% {{ opacity: 0; }} 3%, {100 / len(HERO_LINES) - 3:.0f}% {{ opacity: 1; }} {100 / len(HERO_LINES):.0f}%, 100% {{ opacity: 0; }} }}
    @keyframes flow {{ to {{ stroke-dashoffset: -18; }} }}
    @media (prefers-reduced-motion: reduce) {{
      .r, .flow {{ animation: none; }}
      .r:first-of-type {{ opacity: 1; }}
    }}
  </style>
  <defs>
    <linearGradient id="bgGrad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{t["bg0"]}"/>
      <stop offset="1" stop-color="{t["bg1"]}"/>
    </linearGradient>
    <linearGradient id="activeGrad" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{t["blue"]}"/>
      <stop offset="1" stop-color="{t["cyan"]}"/>
    </linearGradient>
    <linearGradient id="orbitGrad" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{t["blue"]}" stop-opacity="0"/>
      <stop offset="0.5" stop-color="{t["blue"]}"/>
      <stop offset="1" stop-color="{t["violet"]}"/>
    </linearGradient>
    <linearGradient id="ruleGrad" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{t["cyan"]}"/>
      <stop offset="1" stop-color="{t["blue"]}" stop-opacity="0"/>
    </linearGradient>
    <pattern id="dots" x="8" y="4" width="32" height="32" patternUnits="userSpaceOnUse">
      <circle cx="16" cy="16" r="1" fill="{t["grid"]}"/>
    </pattern>
    <clipPath id="frame"><rect width="{W}" height="{H}" rx="18"/></clipPath>
  </defs>
  <g clip-path="url(#frame)">
    <rect width="{W}" height="{H}" fill="{bg_fill}"/>
    <g opacity="0.55">{dots_svg}</g>
    {orbit}
    {lattice}
  </g>
  {border}
  <g font-family="{SANS}">
    <text x="72" y="92" font-family="{MONO}" font-size="14" letter-spacing="3" fill="{t["cyan"]}">AI RESEARCH · SYSTEMS ARCHITECTURE</text>
    <text x="70" y="160" font-size="56" font-weight="700" fill="{t["text"]}" letter-spacing="-0.5">Abdulrahman AL-Doshi</text>
    <rect x="72" y="182" width="120" height="3" rx="1.5" fill="url(#ruleGrad)"/>
    <text x="72" y="224" font-size="25" font-weight="600" fill="{t["blue"]}">AI Researcher &amp; Software Systems Architect</text>
    <g>{rotating}</g>
    <text x="72" y="300" font-family="{MONO}" font-size="13" fill="{t["faint"]}">Independent Researcher · Saudi Arabia · ORCID 0009-0005-2211-9517</text>
  </g>
</svg>
'''


# ---------------------------------------------------------------------------
# شكل نتائج ANA-ECC: أعمدة أفقية بلون واحد، الخطوط الأساسية رمادية، وقيم مكتوبة مباشرة
# ---------------------------------------------------------------------------
def load_ana_results(path: Path | None) -> dict:
    """يحسب المتوسطات من v04_llm.json إن توفر، وإلا يستخدم القيم المنشورة في الورقة."""
    published = {
        "E17": [("Closed-book", 0.0), ("Flat RAG", 31.9), ("ANA-ECC", 70.2),
                ("ANA-ECC + verification cell", 99.6)],
        "E20": [("Flat RAG", 1.7), ("ANA-ECC", 87.0), ("ANA-ECC + verification cell", 99.7)],
    }
    if not path or not path.exists():
        return published
    raw = json.loads(path.read_text(encoding="utf-8"))
    seeds = [k for k, v in raw.items() if isinstance(v, dict) and "E17" in v]

    def mean(exp: str, key: str) -> float:
        return round(statistics.mean(raw[s][exp][key]["acc"] for s in seeds) * 100, 1)

    out = {"E17": [("Closed-book", mean("E17", "1B_closed")), ("Flat RAG", mean("E17", "1B_flatRAG")),
                   ("ANA-ECC", mean("E17", "1B_ANA")),
                   ("ANA-ECC + verification cell", mean("E17", "1B_ANAverify"))]}
    # E20 قد لا يتبع البنية نفسها؛ عند غيابه نُبقي القيم المنشورة
    try:
        e20 = [("Flat RAG", mean("E20", "1B_flatRAG")), ("ANA-ECC", mean("E20", "1B_ANA")),
               ("ANA-ECC + verification cell", mean("E20", "1B_ANAverify"))]
        out["E20"] = e20
    except (KeyError, TypeError):
        out["E20"] = published["E20"]
    # تحقق ذاتي: الأرقام المحسوبة يجب أن تطابق المنشورة
    for exp in ("E17", "E20"):
        for (name, v), (_, p) in zip(out[exp], published[exp]):
            if abs(v - p) > 0.05:
                raise SystemExit(f"Mismatch {exp}/{name}: computed {v} vs published {p}")
    return out


def research_figure(mode: str, data: dict) -> str:
    t = THEMES[mode]
    W, H = 1000, 500
    label_w, x0, bar_w, bh, gap = 250, 280, 560, 26, 14

    def panel(y: int, title: str, sub: str, rows: list) -> str:
        parts = [f'<text x="40" y="{y}" font-size="17" font-weight="600" fill="{t["text"]}">{title}</text>',
                 f'<text x="40" y="{y+22}" font-size="13" fill="{t["muted"]}">{sub}</text>']
        top = y + 42
        # خطوط شبكة خافتة عند 0 و50 و100
        for pct in (0, 50, 100):
            gx = x0 + bar_w * pct / 100
            parts.append(f'<line x1="{gx}" y1="{top-6}" x2="{gx}" y2="{top + len(rows)*(bh+gap) - gap + 6}" '
                         f'stroke="{t["grid"]}" stroke-width="1"/>')
        for i, (name, v) in enumerate(rows):
            by = top + i * (bh + gap)
            is_ana = name.startswith("ANA")
            color = t["blue"] if is_ana else t["base"]
            weight = "600" if is_ana else "400"
            parts.append(f'<text x="{x0-16}" y="{by+bh/2+5}" text-anchor="end" font-size="14" '
                         f'font-weight="{weight}" fill="{t["text"]}">{name}</text>')
            w = max(bar_w * v / 100, 0)
            if w > 0:
                # طرف مستدير 4px عند نهاية العمود فقط، مثبت على خط الأساس
                r = min(4, w)
                parts.append(f'<path d="M{x0},{by} h{w-r:.1f} a{r},{r} 0 0 1 {r},{r} v{bh-2*r} '
                             f'a{r},{r} 0 0 1 -{r},{r} h-{w-r:.1f} z" fill="{color}"/>')
            else:
                parts.append(f'<line x1="{x0}" y1="{by}" x2="{x0}" y2="{by+bh}" stroke="{color}" stroke-width="2"/>')
            parts.append(f'<text x="{x0+w+10:.1f}" y="{by+bh/2+5}" font-size="14" font-family="{MONO}" '
                         f'font-weight="{weight}" fill="{t["text"]}">{v:.1f}%</text>')
        return "\n  ".join(parts)

    p1 = panel(56, "E17 · Acquiring new knowledge",
               "Frozen Llama-3.2-1B (Δθ = 0), 2,280 invented facts — single-hop accuracy", data["E17"])
    p2 = panel(286, "E20 · Two-hop questions", "Same frozen 1B reader — accuracy on two-hop questions", data["E20"])
    border = f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="14" fill="{t["surface"]}" stroke="{t["grid"]}"/>'
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t d">
  <title id="t">ANA-ECC v0.4 results on a frozen 1B model</title>
  <desc id="d">E17: closed-book {data["E17"][0][1]}%, flat RAG {data["E17"][1][1]}%, ANA-ECC {data["E17"][2][1]}%, ANA-ECC with verification cell {data["E17"][3][1]}%. E20 two-hop: flat RAG {data["E20"][0][1]}%, ANA-ECC {data["E20"][1][1]}%, with verification cell {data["E20"][2][1]}%.</desc>
  {border}
  <g font-family="{SANS}">
  {p1}
  {p2}
  <text x="40" y="{H-18}" font-size="12" fill="{t["muted"]}">Mean of 3 seeds · source: ANA-ECC/v0.4/results/v04_llm.json · the verification cell's gain belongs to the system, not the 1B reader alone</text>
  </g>
</svg>
'''


# ---------------------------------------------------------------------------
# رمز QR حقيقي + زر الانضمام
# ---------------------------------------------------------------------------
def build_qr() -> Path:
    import segno  # استيراد متأخر كي تعمل بقية الأصول دون المكتبة

    qr = segno.make(TELEGRAM_URL, error="q", micro=False)
    out = ASSETS / "social" / "electron-ai-telegram-qr.svg"
    # وحدات داكنة على خلفية بيضاء مع هامش هادئ (4 وحدات) لضمان القراءة في الوضعين
    qr.save(str(out), kind="svg", scale=8, border=4, dark="#0A1A3F", light="#FFFFFF",
            title="QR code: join Electron AI on Telegram (t.me/Electron_AI1)", xmldecl=False, svgclass=None, lineclass=None)
    png = ROOT / "scripts" / ".qr-check.png"
    qr.save(str(png), kind="png", scale=8, border=4, dark="#0A1A3F", light="#FFFFFF")
    try:
        import cv2
        decoded, *_ = cv2.QRCodeDetector().detectAndDecode(cv2.imread(str(png)))
        if decoded != TELEGRAM_URL:
            raise SystemExit(f"QR verification failed: decoded {decoded!r}")
        print(f"QR verified: decodes to {decoded}")
    except ImportError:
        print("opencv not installed: QR generated but not decoded locally")
    finally:
        png.unlink(missing_ok=True)
    print(f"wrote {out.relative_to(ROOT)}")
    return out


def join_button() -> str:
    W, H = 336, 56
    # طائرة ورقية عامة (ليست شعار Telegram التجاري)
    plane = ('<path d="M28 28 L46 20 L40 38 L35 32 Z" fill="#FFFFFF"/>'
             '<path d="M35 32 L46 20" stroke="#0A1A3F" stroke-opacity="0.35" stroke-width="1.2"/>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Join Electron AI on Telegram">
  <title>Join Electron AI on Telegram</title>
  <defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#1F5FD6"/><stop offset="1" stop-color="#0EA5C6"/></linearGradient></defs>
  <rect width="{W}" height="{H}" rx="28" fill="url(#g)"/>
  <circle cx="37" cy="28" r="18" fill="#FFFFFF" fill-opacity="0.16"/>
  {plane}
  <text x="70" y="35" font-family="{SANS}" font-size="17" font-weight="600" fill="#FFFFFF">Join Electron AI on Telegram</text>
</svg>
'''


def divider(mode: str) -> str:
    t = THEMES[mode]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="14" viewBox="0 0 1000 14" aria-hidden="true">
  <defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="{t["blue"]}" stop-opacity="0"/><stop offset="0.5" stop-color="{t["cyan"]}"/>
    <stop offset="1" stop-color="{t["blue"]}" stop-opacity="0"/></linearGradient></defs>
  <rect x="0" y="6" width="1000" height="1.5" fill="url(#g)"/>
  <circle cx="500" cy="6.75" r="3.5" fill="{t["cyan"]}"/>
</svg>
'''


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[1])
    ap.add_argument("--ana-results", type=Path, default=None, help="path to ANA-ECC v0.4/results/v04_llm.json")
    ap.add_argument("--skip-qr", action="store_true")
    args = ap.parse_args()

    data = load_ana_results(args.ana_results)
    for mode in ("dark", "light"):
        write(ASSETS / "banners" / f"hero-{mode}.svg", banner(mode))
        write(ASSETS / "research" / f"ana-ecc-v04-results-{mode}.svg", research_figure(mode, data))
        write(ASSETS / "icons" / f"divider-{mode}.svg", divider(mode))
    write(ASSETS / "social" / "join-telegram-button.svg", join_button())
    if not args.skip_qr:
        build_qr()


if __name__ == "__main__":
    main()
