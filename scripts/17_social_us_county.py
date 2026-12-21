"""Social GIF: U.S. county measles cases adding up over the year, every state on one map.

The national version of 16_social_state_county.py. Same colors as the map's state drill-down (viz/template.html), the county shading lightened toward white:
counties shaded by each state's latest county kindergarten MMR figure, dark red circles for confirmed measles cases
(Johns Hopkins), by report date, from January 1 through one Friday a frame. Health districts and regions listed in
data/regions.json are drawn at the middle of their counties with a dashed ring, as on the map, and labeled with
their state; rows for an unknown county are counted
but not drawn (the number is printed). No national total is drawn: Johns Hopkins and CDC totals differ.
White background and Inter (CHARTS.md). Frames are SVG screenshotted with headless Chrome.

Usage: .venv/bin/python scripts/17_social_us_county.py [START, a Friday, default the first Friday of the year]
Output: posts/disease-vaccination-viz/social/us-county-measles-<year>.gif and a still PNG of the last frame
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
REGIONS = json.loads((ROOT / "data" / "regions.json").read_text())
OUT_DIR = ROOT / "posts" / "disease-vaccination-viz" / "social"
TMP = ROOT / "data" / "tmp" / "social-us"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
PIL_PY = Path.home() / ".claude" / "tools" / "prismic" / ".venv" / "bin" / "python"   # carries Pillow
FONTS = Path.home() / ".claude" / "d4tp-process" / "fonts"

def wash(hexc, k=0.45):
    """the map's step color mixed toward white, so at national scale the shading sits behind the case circles"""
    return "#" + "".join(f"{round(int(hexc[i:i + 2], 16) * k + 255 * (1 - k)):02x}" for i in (1, 3, 5))


STEPS = [(95, wash("#86c383"), "95% or more"), (90, wash("#f4c457"), "90% to under 95%"), (0, wash("#e2675f"), "under 90%")]
NOFIG, NOFIG_LINE, CASE_DOT = "#ffffff", "#b5b1a8", "#6e0f1c"
TEXT, MUTED = "#15181c", "#555d67"

raw = pd.read_csv(ROOT / "data" / "raw" / "jhu" / "measles_county_all_updates.csv", dtype=str)
raw["fips"] = raw.location_id.fillna("00000").str.zfill(5)
raw["cases"] = raw.value.astype(int)
year = int(raw.date.max()[:4])
last = dt.date.fromisoformat(raw.date.max())
rows = raw[raw.date >= f"{year}"].copy()

# every county center, and where each row is drawn: its county, or the middle of a listed region's counties
CC = {f: c for sh in D["shapes"].values() for f, c in sh["cc"].items()}


def place(r):
    if r.location_name in REGIONS:
        pts = [CC[f] for f in REGIONS[r.location_name]["fips"] if f in CC]
        return ("R:" + r.location_name, (sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts))) if pts else (None, None)
    if r.location_name.startswith("Unknown County") or r.fips.startswith("000") or r.fips not in CC:
        return None, None
    return r.fips, tuple(CC[r.fips])


rows[["key", "xy"]] = rows.apply(lambda r: pd.Series(place(r)), axis=1)
unplaced = rows[rows.key.isna()]
placed = rows[rows.key.notna()]
built = pd.read_csv(ROOT / "data" / "county_measles.csv", dtype={"fips": str})
assert rows.cases.sum() == built[built.year == year].cases.sum(), "raw file does not match data/county_measles.csv: re-download"
XY = dict(zip(placed.key, placed.xy))
NAME = {k: (REGIONS[k[2:]]["label"] if k.startswith("R:") else n) for k, n in zip(placed.key, placed.location_name)}

# ---- layout: the 50 states and DC fit into the map box ----
W, H = 1200, 1120
boxes = [sh["box"] for sh in D["shapes"].values()]
bx0, by0 = min(b[0] for b in boxes), min(b[1] for b in boxes)
bx1, by1 = max(b[0] + b[2] for b in boxes), max(b[1] + b[3] for b in boxes)
MX, MY, MW, MH = 50, 215, 1100, 700
k = min(MW / (bx1 - bx0), MH / (by1 - by0))
ox, oy = MX + (MW - (bx1 - bx0) * k) / 2 - bx0 * k, MY - by0 * k
P = lambda x, y: (ox + x * k, oy + y * k)
R = lambda n: 1.6 + math.sqrt(n) * 0.8   # radius in pixels: 1 case 2.4, 100 cases 9.6, 700 cases 22.8
fill = lambda v: NOFIG if v is None else next(c for lo, c, _ in STEPS if v >= lo)
halo = 'stroke="#fff" stroke-width="6" paint-order="stroke" stroke-linejoin="round"'

counties = f'<g transform="translate({ox:.2f},{oy:.2f}) scale({k:.4f})">'
for st, sh in D["shapes"].items():
    vyear = max((int(y) for f in sh["c"] for y in (D["cmmr"].get(f) or {})), default=None)
    for f, (cname, d) in sh["c"].items():
        v = (D["cmmr"].get(f) or {}).get(str(vyear)) if vyear else None
        counties += f'<path d="{d}" fill="{fill(v)}" stroke="{"#fff" if v is not None else NOFIG_LINE}" stroke-width="{0.35 / k:.3f}"/>'
    counties += f'<path d="{sh["d"]}" fill="none" stroke="{MUTED}" stroke-width="{0.9 / k:.3f}"/>'
counties += "</g>"

ly = MY + MH + 20
legend = f'<text x="60" y="{ly}" font-size="21" font-weight="600" fill="{TEXT}">Measles cases</text>'
cx = 60
for n in (10, 100, 500):
    r = R(n)
    legend += (f'<circle cx="{cx + r}" cy="{ly + 36}" r="{r}" fill="{CASE_DOT}" fill-opacity=".85" stroke="#fff" stroke-width="1"/>'
               f'<text x="{cx + 2 * r + 8}" y="{ly + 43}" font-size="20" fill="{MUTED}">{n}</text>')
    cx += 2 * r + 60
# a health district or region: the live map's dashed ring, dark here so it reads on white
REGION_RING = f'stroke="{TEXT}" stroke-width="1.6" stroke-dasharray="4 3"'
legend += (f'<circle cx="{60 + R(100)}" cy="{ly + 88}" r="{R(100)}" fill="{CASE_DOT}" fill-opacity=".8" {REGION_RING}/>'
           f'<text x="{60 + 2 * R(100) + 10}" y="{ly + 95}" font-size="20" fill="{MUTED}">Dashed: a health district or region of several counties, drawn at their middle</text>')
legend += f'<text x="440" y="{ly}" font-size="21" font-weight="600" fill="{TEXT}">County kindergartners with 2 MMR doses, latest school year</text>'
cx = 440
for _, c, lab in STEPS + [(None, NOFIG, "no figure")]:
    stroke = NOFIG_LINE if c == NOFIG else "none"
    legend += (f'<rect x="{cx}" y="{ly + 22}" width="22" height="22" fill="{c}" stroke="{stroke}" stroke-width="1.2"/>'
               f'<text x="{cx + 30}" y="{ly + 40}" font-size="20" fill="{MUTED}">{lab}</text>')
    cx += 30 + len(lab) * 10.5 + 26

head = (f'<text x="60" y="84" font-size="46" font-weight="700" fill="{TEXT}">Measles cases by county, {year}</text>'
        f'<text x="60" y="128" font-size="25" fill="{MUTED}">Confirmed cases since January 1, by report date. Where a state</text>'
        f'<text x="60" y="160" font-size="25" fill="{MUTED}">reports by health district or region, the circle is dashed.</text>')
foot = (f'<text x="60" y="{H - 52}" font-size="20" fill="{MUTED}">Source: Johns Hopkins University (measles cases and county vaccination). Cases are provisional.</text>'
        f'<text x="60" y="{H - 24}" font-size="20" font-weight="600" fill="{TEXT}">Data 4 The People</text>')
fonts = "".join(f'@font-face{{font-family:Inter;src:url("{(FONTS / f"Inter-{s}.ttf").as_uri()}");font-weight:{w}}}'
                for s, w in (("Regular", 400), ("SemiBold", 600), ("Bold", 700)))
ST_OF = {f: st for st, sh in D["shapes"].items() for f in sh["c"]}
ST_NAME = {s["k"]: s["n"] for s in D["states"]}


def label(key):
    """county labels end in the state ("Grant County, WI"); a region gets its state too, never its name alone"""
    if key.startswith("R:"):
        reg = REGIONS[key[2:]]
        if reg["label"].endswith(" Health Planning Region"):   # Virginia's five regions
            return f'{reg["label"].replace(" Health Planning Region", "")} health region, {reg["st"]}'   # not "Northwest Virginia"
        return f'{reg["label"]}, {reg["st"]}'
    st, name = ST_OF[key], NAME[key].split(", ")[0]
    unit = {"LA": " Parish", "AK": ""}.get(st, "" if name.endswith("city") else " County")
    return f"{name}{unit}, {st}"


def frame(through):
    tot = placed[placed.date <= through.isoformat()].groupby("key").cases.sum()
    cases = sorted(((int(n), key) for key, n in tot.items() if n > 0), reverse=True)
    g = ""
    for n, key in cases:   # largest first, so small circles sit on top
        x, y = P(*XY[key])
        multi = key.startswith("R:") and len(REGIONS[key[2:]]["fips"]) > 1   # a one-county region is drawn as a county
        ring = REGION_RING if multi else 'stroke="#fff" stroke-width="1"'
        g += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{R(n):.1f}" fill="{CASE_DOT}" fill-opacity=".8" {ring}/>'
    for n, key in cases[:3]:
        if n < 50:
            continue
        x, y = P(*XY[key])
        t = label(key)
        right = x + R(n) + 6 + len(t) * 10.5 < W - 20   # flip to the left of the circle near the right edge
        tx, anchor = (x + R(n) + 6, "start") if right else (x - R(n) - 6, "end")
        g += (f'<text x="{tx:.1f}" y="{y - 2:.1f}" font-size="19" font-weight="600" fill="{TEXT}" text-anchor="{anchor}" {halo}>{t}</text>'
              f'<text x="{tx:.1f}" y="{y + 20:.1f}" font-size="18" fill="{TEXT}" text-anchor="{anchor}" {halo}>{n:,}</text>')
    clock = f'<text x="60" y="206" font-size="30" font-weight="700" fill="{TEXT}">Through {through:%B} {through.day}</text>'
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Inter,Helvetica,Arial,sans-serif">'
            f'<rect width="{W}" height="{H}" fill="#fff"/>{head}{clock}{counties}{g}{legend}{foot}</svg>')


if __name__ == "__main__":
    j1 = dt.date(year, 1, 1)
    start = dt.date.fromisoformat(sys.argv[1]) if len(sys.argv) > 1 else j1 + dt.timedelta(days=(4 - j1.weekday()) % 7)
    TMP.mkdir(parents=True, exist_ok=True)
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    dates, d = [], start
    while d < last:
        dates.append(d)
        d += dt.timedelta(days=7)
    dates.append(last)
    pngs = []
    for i, d in enumerate(dates):
        html, png = TMP / f"{i:02d}.html", TMP / f"{i:02d}.png"
        html.write_text(f'<!doctype html><html><head><meta charset="utf-8"><style>{fonts}html,body{{margin:0;background:#fff}}</style></head><body>{frame(d)}</body></html>')
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--window-size={W},{H}",
                        "--virtual-time-budget=4000", f"--screenshot={png}", html.as_uri()], check=True, capture_output=True)
        pngs.append(png)
    out = OUT_DIR / f"us-county-measles-{year}.gif"
    still = OUT_DIR / f"us-county-measles-{year}.png"
    ms = [300] * (len(pngs) - 1) + [5000]
    code = ("import sys,json,shutil\nfrom PIL import Image\nfs=json.loads(sys.argv[1]);ms=json.loads(sys.argv[2])\n"
            "ims=[Image.open(f).convert('RGB').quantize(colors=128,method=Image.Quantize.MEDIANCUT) for f in fs]\n"
            "ims[0].save(sys.argv[3],save_all=True,append_images=ims[1:],duration=ms,loop=0,optimize=True)\n"
            "shutil.copy(fs[-1],sys.argv[4])\n")
    subprocess.run([str(PIL_PY), "-c", code, json.dumps([str(p) for p in pngs]), json.dumps(ms), str(out), str(still)], check=True)
    top = placed.groupby("key").cases.sum().sort_values(ascending=False).head(5)
    print(out, f"{len(pngs)} frames, {out.stat().st_size // 1024} KB | drawn {placed.cases.sum():,} of {rows.cases.sum():,} cases;"
          f" not drawn (unknown county or no place): {unplaced.cases.sum():,} in {unplaced.location_name.nunique()} rows-names |",
          [(label(k_), int(n)) for k_, n in top.items()])
