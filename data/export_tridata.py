"""Export data/raw/HiMCM_TriDataSet.xlsx to data/tri_results.csv.

Copies the ten columns as given (times kept as hh:mm:ss) and drops the one
blank row in the sheet. See data/README.md for the columns and checks.

Run from the repository root:  python data/export_tridata.py
"""
import csv
from pathlib import Path

import openpyxl

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "data" / "raw" / "HiMCM_TriDataSet.xlsx"
OUT = ROOT / "data" / "tri_results.csv"
HEADER = ["BIB NO.", "AGE", "GENDER", "CATEGORY", "SWIM", "T1", "BIKE", "T2", "RUN", "FINALTM"]


def main():
    ws = openpyxl.load_workbook(SRC, data_only=True).active
    rows = list(ws.iter_rows(values_only=True))
    assert [c for c in rows[0][:10]] == HEADER, rows[0]
    out = []
    for r in rows[1:]:
        r = r[:10]
        if r[0] is None:  # blank rows (one holds a stray space in RUN)
            continue
        out.append([r[0], r[1], r[2], r[3]] + [t.strftime("%H:%M:%S") for t in r[4:10]])
    with OUT.open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(HEADER)
        w.writerows(out)
    print(f"wrote {len(out)} rows to {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
