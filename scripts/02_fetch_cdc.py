"""Download the CDC files from data.cdc.gov: current weekly cases and the two vaccination datasets.

data.cdc.gov retired its old bulk download (/api/views/<id>/rows.csv, HTTP 410 from December 2026). The export that
replaced it (/api/v3/views/<id>/export.csv) has the same columns but writes counts of 1,000 or more with a thousands
comma ("1,003"). Every later script reads these counts with pd.to_numeric(errors="coerce"), which would turn "1,003"
into a blank and drop the count without an error, so the commas are taken out here, once, before anything reads the file.
"""
import re

import pandas as pd

from common import RAW, download

FILES = {
    "x9gk-5huc": "NNDSS Weekly Data (2022 on)",
    "fhky-rtsk": "Vaccination Coverage among Young Children (0-35 Months), NIS-Child",
    "ijqb-a7ye": "Vaccination Coverage and Exemptions among Kindergartners",
}
GROUPED = re.compile(r"^-?\d{1,3}(,\d{3})+(\.\d+)?$")   # a number written with thousands commas, and nothing else


def drop_thousands_commas(p):
    df = pd.read_csv(p, dtype=str, keep_default_na=False)
    n = 0
    for c in df.columns:
        hit = df[c].str.match(GROUPED)
        if hit.any():
            df.loc[hit, c] = df.loc[hit, c].str.replace(",", "", regex=False)
            n += int(hit.sum())
    df.to_csv(p, index=False)
    return n


if __name__ == "__main__":
    for key, name in FILES.items():
        p = download(f"https://data.cdc.gov/api/v3/views/{key}/export.csv", RAW / "cdc" / f"{key}.csv")
        n = drop_thousands_commas(p)
        print(p.name, p.stat().st_size, name, f"| {n} numbers had thousands commas")
