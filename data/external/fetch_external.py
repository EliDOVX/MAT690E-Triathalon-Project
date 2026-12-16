"""Download public Olympic-distance results and save de-identified splits.

Source: the public GitHub archive matsubo/triathlon-result-data (Japanese race results, collected
from the organizers' and the Japan Triathlon Union's published result pages). Names, residence and
bib numbers are dropped here, so only age, gender, age group and times are kept.

Run from the repository root:  python data/external/fetch_external.py
Writes data/external/external_splits.csv
"""
import csv
import io
import urllib.request
from pathlib import Path

BASE = "https://raw.githubusercontent.com/matsubo/triathlon-result-data/main/master/"
RACES = {
    # race id: (path in the archive, field type, column map)
    "yokohama_2024_ag": (
        "yokohama/2024-05-12/yokohama.tsv", "age group",
        # swim lap excludes T1; bike lap runs from end of T1 to end of bike and, with no T2 column,
        # includes T2 (checked: swim+T1+bike+run equals the total)
        {"rank": "総合順位", "age": "年齢", "gender": "性別", "group": "年齢区分", "total": "総合記録",
         "swim": "スイムラップ", "t1": "T1", "bike": "バイクラップ", "t2": None, "run": "ランラップ"}),
    "kisarazu_2024_ag": (
        "kisarazu/2024-06-30/kisarazu_od_2024.tsv", "age group",
        {"rank": "総合順位", "age": "年齢", "gender": "性別", "group": "区分", "total": "総合記録",
         "swim": "スイムラップ", "t1": "T1", "bike": "バイクラップ", "t2": None, "run": "ランラップ"}),
    "japan_champs_2023_elite_men": (
        "japan_championship/2023-10-15/japan_championship_men_2023.tsv", "elite (draft legal)",
        {"rank": "Pos", "age": None, "gender": None, "group": None, "total": "Time",
         "swim": "Swim", "t1": "T1", "bike": "Bike", "t2": "T2", "run": "Run"}),
}
GENDER = {"男": "M", "女": "F"}
OUT = Path(__file__).with_name("external_splits.csv")
FIELDS = ["race", "field", "status", "age", "gender", "age_group",
          "SWIM", "T1", "BIKE", "T2", "RUN", "FINALTM"]


def main():
    rows = []
    for race, (path, field, cmap) in RACES.items():
        with urllib.request.urlopen(BASE + path, timeout=60) as r:
            text = r.read().decode("utf-8")
        for rec in csv.DictReader(io.StringIO(text), delimiter="\t"):
            get = lambda k: (rec.get(cmap[k]) or "").strip() if cmap[k] else ""
            rank = get("rank")
            status = "finisher" if rank.isdigit() else rank  # DNF, DNS, LAP ...
            rows.append({
                "race": race, "field": field, "status": status,
                "age": get("age"), "gender": GENDER.get(get("gender"), "M" if race.endswith("men") else ""),
                "age_group": get("group"),
                "SWIM": get("swim"), "T1": get("t1"), "BIKE": get("bike"), "T2": get("t2"),
                "RUN": get("run"), "FINALTM": get("total") if status == "finisher" else "",
            })
    with OUT.open("w", newline="") as f:
        w = csv.DictWriter(f, FIELDS)
        w.writeheader()
        w.writerows(rows)
    print(f"wrote {len(rows)} rows to {OUT}")


if __name__ == "__main__":
    main()
