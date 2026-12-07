"""Weekly refresh: download the sources that keep changing, rebuild the map, and check it.

    python scripts/weekly_refresh.py

Run each week by .github/workflows/weekly-refresh.yml, which commits and pushes only when this
script exits 0. It stops with an error, and nothing is pushed, when:
  - any step fails,
  - the tie-out finds a mismatch, or
  - CDC's weekly table has moved into a new year. A new year needs a person to look before it
    goes live (no population yet for the new year, provisional labels, the page's year range).

Downloaded again every run: CDC NNDSS weekly (x9gk-5huc), the Johns Hopkins measles tracker,
CDC kindergarten coverage (ijqb-a7ye), NIS-Child (fhky-rtsk) and Johns Hopkins county MMR.
The fixed sources the build and tie-out read (Project Tycho, BEA, map shapes) are downloaded
only when missing. The findings page is not rebuilt; it stays as published in Step 1.
"""
import json
import subprocess
import sys
from pathlib import Path

from common import DATA, RAW, download

ROOT = Path(__file__).resolve().parent.parent
PY = sys.executable

LIVE = [RAW / "cdc" / f for f in ("x9gk-5huc.csv", "ijqb-a7ye.csv", "fhky-rtsk.csv")] + \
       [RAW / "jhu" / f for f in ("measles_county_all_updates.csv", "mmr_data_us_counties_v2.csv", "mmr_data_sources_v2.csv")]

STEPS = [
    "01_fetch_tycho.py",        # skipped when the Tycho files are already there
    "02_fetch_cdc.py",
    "02c_fetch_geo.py",
    "05_build_cdc_recent.py",
    "06_build_cases.py",
    "07_build_vaccination.py",
    "10_build_county.py",
    "08_build_data.py",
    "09_build_viz.py",
    "11_coverage.py",
    "12_tieout.py",
]


def run(script):
    print(f"\n== {script}", flush=True)
    r = subprocess.run([PY, script], cwd=ROOT / "scripts")
    if r.returncode:
        sys.exit(f"Stopped: {script} failed (exit {r.returncode}). Nothing should be pushed.")


if __name__ == "__main__":
    before = json.loads((DATA / "cdc_recent_meta.json").read_text())
    for p in LIVE:
        p.unlink(missing_ok=True)
    download("https://apps.bea.gov/regional/zip/SAINC.zip", RAW / "bea" / "SAINC.zip")   # read by the tie-out

    for s in STEPS[:4]:
        run(s)
    after = json.loads((DATA / "cdc_recent_meta.json").read_text())
    if after["year"] != before["year"]:
        sys.exit(f"Stopped: CDC's weekly table now reaches {after['year']} (week {after['week']}); the page ends at "
                 f"{before['year']}. A new year needs a person to look before it goes live. Nothing should be pushed.")
    for s in STEPS[4:]:
        run(s)

    head = (DATA / "TIEOUT.md").read_text().splitlines()[3]
    if "all checks passed" not in head:
        sys.exit(f"Stopped: tie-out says {head}. Nothing should be pushed.")
    county = json.loads((DATA / "county_measles_meta.json").read_text())
    print(f"\nRefresh passed: CDC weekly through week {after['week']} of {after['year']}, "
          f"Johns Hopkins measles through {county['through']}.")
