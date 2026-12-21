"""Hero for the viz page (disease-vaccination-viz), in the new site design: words on the left, the measles split-tile
map on the right, white, 1680x1080. Layout from PROCESS.md, Step 2d, "Words on a chart hero" (model:
scripts/hero_viz.py in Data4ThePeople/SNAP_Poverty). Drawn as one SVG page and screenshotted with headless Chrome.

The map (it replaced a dark hero, scripts/13_hero.py, December 21, 2026): each state split corner to corner, top left kindergarten
MMR coverage for the school year ending in the map's last year, bottom right measles cases per 100,000 residents that
year. Same cutoffs and the same status colors as the live map, so the hero matches what readers see; every value is
read from viz/data.json. No number or finding in the words (a cover line, not a chart title).

Run from the repo root: .venv/bin/python scripts/hero_disease-vaccination-viz.py [out-name]
Output: posts/disease-vaccination-viz/images/<out-name> (default disease-vaccination-viz-hero-1680x1080.png) and
disease-vaccination-viz-hero-source.html
"""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
D = json.loads((ROOT / "viz" / "data.json").read_text())
OUT = ROOT / "posts" / "disease-vaccination-viz" / "images"
NAME = sys.argv[1] if len(sys.argv) > 1 else "disease-vaccination-viz-hero-1680x1080.png"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
FONTS = Path.home() / ".claude" / "d4tp-process" / "fonts"
W, H = 1680, 1080
BLUE, TEXT, MUTED = "#0b5cab", "#15181c", "#555d67"                         # CHARTS.md site colors
GREEN, AMBER, RED = "#86c383", "#f4c457", "#e2675f"                         # the live map's steps (viz/template.html)
NOFIG, NOFIG_LINE = "#ffffff", "#b5b1a8"                                    # the live map's "no figure": white, outlined
cov_fill = lambda v: NOFIG if v is None else GREEN if v >= 95 else AMBER if v >= 90 else RED
rate_fill = lambda r: NOFIG if r is None else RED if r > 1 else AMBER if r >= 0.1 else GREEN

y = D["y1"]
i = y - D["y0"]
mmr = D["vax"]["kinder"]["mmr"]
cells = []
for s in D["states"]:
    st = s["k"]
    p = mmr.get(st, {}).get(str(y))
    v = p[0] if p else None
    c = D["cases"]["measles"][st][i]
    pop = D["pop"][st][i]
    cells.append((s, cov_fill(v), rate_fill(c / pop * 1e5 if c is not None and pop else None)))
school = f"{y - 1}-{str(y)[2:]}"

# ---- the chart: tiles and key, 860 wide, ending 130 from the right, centered top to bottom ----
CW, GAP = 860, 6
cols, rows = max(s["c"] for s in D["states"]) + 1, max(s["r"] for s in D["states"]) + 1
TW = (CW - GAP * (cols - 1)) / cols
TH = TW * 0.85
MAP_H = rows * TH + (rows - 1) * GAP
KEY_GAP, KEY_H = 56, 150
CH = MAP_H + KEY_GAP + KEY_H
CX, CY = W - 130 - CW, (H - CH) / 2

tiles = ""
for s, top, bot in cells:
    x, yy = CX + s["c"] * (TW + GAP), CY + s["r"] * (TH + GAP)
    edge = NOFIG_LINE if NOFIG in (top, bot) else "none"
    tiles += (f'<g transform="translate({x:.1f},{yy:.1f})"><clipPath id="c{s["k"]}"><rect width="{TW:.1f}" height="{TH:.1f}" rx="5"/></clipPath>'
              f'<g clip-path="url(#c{s["k"]})"><path d="M0,0H{TW:.1f}L0,{TH:.1f}Z" fill="{top}"/><path d="M{TW:.1f},0V{TH:.1f}H0Z" fill="{bot}"/>'
              f'<line x1="{TW:.1f}" y1="0" x2="0" y2="{TH:.1f}" stroke="#fff" stroke-width="2"/></g>'
              f'<rect width="{TW:.1f}" height="{TH:.1f}" rx="5" fill="none" stroke="{edge}" stroke-width="1.5"/>'
              f'<text x="7" y="21" font-size="17" font-weight="600" fill="{TEXT}">{s["k"]}</text></g>')


def key_row(x0, y0, label, items):
    out = f'<text x="{x0}" y="{y0}" font-size="22" font-weight="600" fill="{TEXT}">{label}</text>'
    x = x0
    for color, txt, w in items:
        stroke = NOFIG_LINE if color == NOFIG else "none"
        out += (f'<rect x="{x}" y="{y0 + 14}" width="22" height="22" rx="3" fill="{color}" stroke="{stroke}" stroke-width="1.5"/>'
                f'<text x="{x + 32}" y="{y0 + 32}" font-size="21" fill="{MUTED}">{txt}</text>')
        x += w
    return out


ky = CY + MAP_H + KEY_GAP
key = (f'<g transform="translate({CX},{ky})"><rect width="104" height="104" rx="5" fill="#fff" stroke="{MUTED}" stroke-width="1.5"/>'
       f'<path d="M104,0L0,104" stroke="{MUTED}" stroke-width="1.5"/>'
       f'<text x="8" y="22" font-size="14" font-weight="600" fill="{TEXT}">Vaccinated</text>'
       f'<text x="96" y="94" font-size="14" font-weight="600" fill="{TEXT}" text-anchor="end">Cases</text></g>'
       + key_row(CX + 136, ky + 16, f"Top left: kindergartners with MMR, {school}",
                 [(GREEN, "95%+", 110), (AMBER, "90 to 94.9%", 170), (RED, "under 90%", 150), (NOFIG, "no figure", 140)])
       + key_row(CX + 136, ky + 96, f"Bottom right: measles cases per 100,000, {y}",
                 [(RED, "over 1", 110), (AMBER, "0.1 to 1", 170), (GREEN, "under 0.1", 150)]))

# ---- the words: kicker, headline, subline, brand (PIL's top-left y in the model becomes a baseline here) ----
x, yy = 140, 262
words = f'<rect x="{x}" y="{yy}" width="64" height="8" fill="{BLUE}"/>'
yy += 40
words += f'<text x="{x}" y="{yy + 29}" font-size="30" font-weight="600" fill="{BLUE}">INTERACTIVE MAP</text>'
yy += 62
for line in ("Infectious", "disease and", "vaccination,", "state by state"):
    words += f'<text x="{x}" y="{yy + 62}" font-size="64" font-weight="700" fill="{TEXT}" font-family="Schibsted Grotesk">{line}</text>'
    yy += 76
yy += 26
for line in ("Every state and DC,", f"1920 to {y}"):
    words += f'<text x="{x}" y="{yy + 35}" font-size="36" fill="{MUTED}">{line}</text>'
    yy += 48
words += f'<text x="{x}" y="{H - 110 + 27}" font-size="28" font-weight="600" fill="{TEXT}">Data 4 The People</text>'

fonts = "".join(f'@font-face{{font-family:"{fam}";src:url("{(FONTS / f).as_uri()}");font-weight:{wt}}}'
                for fam, f, wt in (("Inter", "Inter-Regular.ttf", 400), ("Inter", "Inter-SemiBold.ttf", 600),
                                   ("Schibsted Grotesk", "SchibstedGrotesk-Bold.ttf", 700)))
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Inter,sans-serif">'
       f'<rect width="{W}" height="{H}" fill="#fff"/>{words}{tiles}{key}</svg>')
OUT.mkdir(parents=True, exist_ok=True)
html = OUT / "disease-vaccination-viz-hero-source.html"
html.write_text(f'<!doctype html><html><head><meta charset="utf-8"><style>{fonts}html,body{{margin:0;background:#fff}}</style></head><body>{svg}</body></html>')
png = OUT / NAME
subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--window-size={W},{H}",
                "--virtual-time-budget=3000", f"--screenshot={png}", html.as_uri()], check=True, capture_output=True)
print(png, f"| chart {CW}x{CH:.0f} at ({CX},{CY:.0f}); tiles {TW:.1f}x{TH:.1f}; map {y}, school year {school}")
