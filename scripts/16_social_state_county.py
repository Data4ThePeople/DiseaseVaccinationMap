"""Social GIF: one state's county measles cases adding up over the year, drawn from the live map's state view.

Same colors and circle sizes as the map's state drill-down (viz/template.html, stateSvg): counties shaded by the
latest county kindergarten MMR figure, dark red circles for confirmed measles cases (Johns Hopkins). Each frame is the
running total of cases by report date from January 1 through one Friday (date shown, no state total); one frame a week from START to the last
report date, which is held. White background and Inter (CHARTS.md). Frames are SVG screenshotted with headless Chrome.

Usage: .venv/bin/python scripts/16_social_state_county.py WI 2026-08-07
Output: posts/disease-vaccination-viz/social/<st>-county-measles-<year>.gif and a still PNG of the last frame
"""
import datetime as dt
import json
import math
import subprocess
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
D = json.loads((ROOT / "viz" / "data.json").read_text())
OUT_DIR = ROOT / "posts" / "disease-vaccination-viz" / "social"
TMP = ROOT / "data" / "tmp" / "social-county"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
PIL_PY = Path.home() / ".claude" / "tools" / "prismic" / ".venv" / "bin" / "python"   # carries Pillow
FONTS = Path.home() / ".claude" / "d4tp-process" / "fonts"

# the map's own colors (viz/template.html): county steps, "no figure", the case circles
STEPS = [(95, "#86c383", "95% or more"), (90, "#f4c457", "90% to under 95%"), (0, "#e2675f", "under 90%")]
NOFIG, NOFIG_LINE, CASE_DOT = "#ffffff", "#b5b1a8", "#6e0f1c"
TEXT, MUTED = "#15181c", "#555d67"   # CHARTS.md text colors

st = sys.argv[1] if len(sys.argv) > 1 else "WI"
start = dt.date.fromisoformat(sys.argv[2] if len(sys.argv) > 2 else "2026-08-07")
sh = D["shapes"][st]
name = next(s["n"] for s in D["states"] if s["k"] == st)

# case rows by report date: the same file and county codes 10_build_county.py uses (it must be the current download)
raw = pd.read_csv(ROOT / "data" / "raw" / "jhu" / "measles_county_all_updates.csv", dtype=str)
raw["fips"] = raw.location_id.fillna("00000").str.zfill(5)
raw["cases"] = raw.value.astype(int)
year = int(raw.date.max()[:4])
last = dt.date.fromisoformat(raw.date.max())
rows = raw[(raw.date >= f"{year}") & raw.fips.isin(sh["c"].keys())]
off = raw[(raw.date >= f"{year}") & raw.location_name.str.endswith(", " + name) & ~raw.fips.isin(sh["c"].keys())]
assert off.empty, f"{name} has rows not tied to a county; draw them before using this image:\n{off}"
built = pd.read_csv(ROOT / "data" / "county_measles.csv", dtype={"fips": str})
built = built[(built.year == year) & built.fips.isin(sh["c"].keys())].cases.sum()
assert rows.cases.sum() == built, f"raw file ({rows.cases.sum()}) does not match data/county_measles.csv ({built}): re-download"
vyear = max((int(y) for f in sh["c"] for y in (D["cmmr"].get(f) or {})), default=None)

W = H = 1200
MX, MY, MW, MH = 60, 240, 760, 760          # the box the state is fit into
bx, by, bw, bh = sh["box"]
k = min(MW / bw, MH / bh)                   # map units to pixels
ox, oy = MX + (MW - bw * k) / 2 - bx * k, MY + (MH - bh * k) / 2 - by * k
P = lambda x, y: (ox + x * k, oy + y * k)
R = lambda n: bw * k / 260 * (2.2 + math.sqrt(n) * 1.1)   # the map's circle size, scaled to this width
fill = lambda v: NOFIG if v is None else next(c for lo, c, _ in STEPS if v >= lo)
halo = 'stroke="#fff" stroke-width="6" paint-order="stroke" stroke-linejoin="round"'
# where each label goes: (dx, dy, anchor) from the circle's edge; counties not listed get a label to the right
LABEL_AT = {"55043": ("below", "end"), "55065": ("below", "start")}   # Grant and Lafayette sit side by side

counties = f'<g transform="translate({ox},{oy}) scale({k})">'
for f, (cname, d) in sh["c"].items():
    v = (D["cmmr"].get(f) or {}).get(str(vyear)) if vyear else None
    counties += f'<path d="{d}" fill="{fill(v)}" stroke="{"#fff" if v is not None else NOFIG_LINE}" stroke-width="{1.2 / k}"/>'
counties += f'<path d="{sh["d"]}" fill="none" stroke="{MUTED}" stroke-width="{1.5 / k}"/></g>'

legend, lx, cy = "", 860, 330
legend += f'<text x="{lx}" y="{cy}" font-size="22" font-weight="600" fill="{TEXT}">Measles cases</text>'
cy += 30
for n in (10, 100, 500):
    r = R(n)
    legend += (f'<circle cx="{lx + R(500)}" cy="{cy + r}" r="{r}" fill="{CASE_DOT}" fill-opacity=".85" stroke="#fff" stroke-width="1.5"/>'
               f'<text x="{lx + 2 * R(500) + 14}" y="{cy + r + 8}" font-size="22" fill="{MUTED}">{n}</text>')
    cy += 2 * r + 14
cy += 40
legend += (f'<text x="{lx}" y="{cy}" font-size="22" font-weight="600" fill="{TEXT}">Kindergartners</text>'
           f'<text x="{lx}" y="{cy + 28}" font-size="22" font-weight="600" fill="{TEXT}">with 2 MMR doses</text>')
cy += 62
for _, c, lab in STEPS:
    legend += f'<rect x="{lx}" y="{cy - 18}" width="24" height="24" fill="{c}"/><text x="{lx + 36}" y="{cy}" font-size="22" fill="{MUTED}">{lab}</text>'
    cy += 38
legend += (f'<rect x="{lx}" y="{cy - 18}" width="24" height="24" fill="{NOFIG}" stroke="{NOFIG_LINE}" stroke-width="1.5"/>'
           f'<text x="{lx + 36}" y="{cy}" font-size="22" fill="{MUTED}">no figure</text>')

head = (f'<text x="60" y="84" font-size="46" font-weight="700" fill="{TEXT}">Measles cases in {name} counties, {year}</text>'
        f'<text x="60" y="128" font-size="25" fill="{MUTED}">Confirmed cases since January 1, by report date. Counties are shaded</text>'
        f'<text x="60" y="160" font-size="25" fill="{MUTED}">by kindergartners with 2 MMR doses, {vyear - 1}-{str(vyear)[2:]} school year.</text>')
foot = (f'<text x="60" y="{H - 62}" font-size="20" fill="{MUTED}">Source: Johns Hopkins University (measles cases and county vaccination). Cases are provisional.</text>'
        f'<text x="60" y="{H - 32}" font-size="20" font-weight="600" fill="{TEXT}">Data 4 The People</text>')
font_css = "".join(f'@font-face{{font-family:Inter;src:url("{(FONTS / f"Inter-{s}.ttf").as_uri()}");font-weight:{w}}}'
                   for s, w in (("Regular", 400), ("SemiBold", 600), ("Bold", 700)))


def frame(through):
    tot = rows[rows.date <= through.isoformat()].groupby("fips").cases.sum()
    cases = sorted(((int(n), f) for f, n in tot.items() if n > 0 and f in sh["cc"]), reverse=True)
    g = ""
    for n, f in cases:   # largest first, so small circles sit on top
        x, y = P(*sh["cc"][f])
        g += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{R(n):.1f}" fill="{CASE_DOT}" fill-opacity=".85" stroke="#fff" stroke-width="1.5"/>'
    for n, f in cases[:3]:   # the three largest, labeled
        if n < 50:
            continue
        x, y = P(*sh["cc"][f])
        where, anchor = LABEL_AT.get(f, ("right", "start"))
        tx, ty = (x + R(n) + 10, y - 4) if where == "right" else (x, y + R(n) + 26)
        g += (f'<text x="{tx:.1f}" y="{ty:.1f}" font-size="24" font-weight="600" fill="{TEXT}" text-anchor="{anchor}" {halo}>{sh["c"][f][0]}</text>'
              f'<text x="{tx:.1f}" y="{ty + 27:.1f}" font-size="22" fill="{TEXT}" text-anchor="{anchor}" {halo}>{n:,}</text>')
    total = int(tot.sum())
    # the date only: Johns Hopkins state totals can differ a lot from CDC's, so the image shows no state total
    clock = f'<text x="60" y="218" font-size="30" font-weight="700" fill="{TEXT}">Through {through:%B} {through.day}</text>'
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Inter,Helvetica,Arial,sans-serif">'
           f'<rect width="{W}" height="{H}" fill="#fff"/>{head}{clock}{counties}{g}{legend}{foot}</svg>')
    return svg, total


TMP.mkdir(parents=True, exist_ok=True)
OUT_DIR.mkdir(parents=True, exist_ok=True)
dates = []
d = start
while d < last:
    dates.append(d)
    d += dt.timedelta(days=7)
dates.append(last)
pngs, totals = [], []
for i, d in enumerate(dates):
    svg, total = frame(d)
    html, png = TMP / f"{st}-{i:02d}.html", TMP / f"{st}-{i:02d}.png"
    html.write_text(f'<!doctype html><html><head><meta charset="utf-8"><style>{font_css}html,body{{margin:0;background:#fff}}</style></head><body>{svg}</body></html>')
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--window-size={W},{H}",
                    "--virtual-time-budget=3000", f"--screenshot={png}", html.as_uri()], check=True, capture_output=True)
    pngs.append(png); totals.append(total)
assert totals[-1] == built
out = OUT_DIR / f"{st.lower()}-county-measles-{year}.gif"
still = OUT_DIR / f"{st.lower()}-county-measles-{year}.png"
ms = [700] * (len(pngs) - 1) + [5000]
code = ("import sys,json,shutil\nfrom PIL import Image\nfs=json.loads(sys.argv[1]);ms=json.loads(sys.argv[2])\n"
        "ims=[Image.open(f).convert('RGB').quantize(colors=96,method=Image.Quantize.MEDIANCUT) for f in fs]\n"
        "ims[0].save(sys.argv[3],save_all=True,append_images=ims[1:],duration=ms,loop=0,optimize=True)\n"
        "shutil.copy(fs[-1],sys.argv[4])\n")
subprocess.run([str(PIL_PY), "-c", code, json.dumps([str(p) for p in pngs]), json.dumps(ms), str(out), str(still)], check=True)
print(out, f"{len(pngs)} frames, {out.stat().st_size // 1024} KB;", list(zip([str(d) for d in dates], totals)))
