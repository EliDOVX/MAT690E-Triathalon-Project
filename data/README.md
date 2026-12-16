# data/

| File | What it is |
|---|---|
| `raw/HiMCM_TriDataSet.xlsx` | The problem's attachment, unchanged. Downloaded 2026-12-14 from <https://www.contest.comap.com/highschool/contests/himcm/2016_Files/HiMCM_TriDataSet.xlsx>. One sheet, "2016 Triathlon Data". |
| `tri_results.csv` | The same data as CSV: one row per finisher, 3,217 rows. Made by `export_tridata.py`. |
| `external/` | Public results from other Olympic-distance races, used only as a check (see `external/README.md`). |
| `export_tridata.py` | Rebuilds the CSV from the `.xlsx`: `python data/export_tridata.py` (needs `openpyxl`). |

Source of the data: results of "a recent triathlon" at Olympic distance (1,500 m swim, 40 km bike,
10 km run), as the problem states. The problem does not name the race or its date.

## Columns of `tri_results.csv`

Column names are kept exactly as in the attachment. Meanings are from the problem's Problem Note 2.

| Column | Meaning | Type and units | Values in this file |
|---|---|---|---|
| `BIB NO.` | Registration number of the participant | integer, no units | 1 to 5,334, all unique (not consecutive) |
| `AGE` | Age on race day | integer, years | 19 to 79 |
| `GENDER` | `M` male, `F` female | text | M 2,263; F 954 |
| `CATEGORY` | Registration category | text | `M OPEN` 2,147; `F OPEN` 898; `CLY` 60; `ATH` 32; `M PREMIER` 49; `F PREMIER` 18; `M PRO` 7; `F PRO` 6 |
| `SWIM` | Swim time, 1,500 m | duration, hh:mm:ss | 0:12:02 to 0:54:05 |
| `T1` | Transition, swim to bike | duration, hh:mm:ss | 0:02:57 to 0:31:19 |
| `BIKE` | Bike time, 40 km | duration, hh:mm:ss | 0:57:06 to 3:12:42 |
| `T2` | Transition, bike to run | duration, hh:mm:ss | 0:00:44 to 0:16:02 |
| `RUN` | Run time, 10 km | duration, hh:mm:ss | 0:32:51 to 2:09:09 |
| `FINALTM` | Total of the five times above | duration, hh:mm:ss | 1:48:32 to 5:57:48 |

`CLY` (Clydesdale) is men over 220 lb; `ATH` (Athena) is women over 165 lb; both are open-race
categories. Categories are written in capitals in the data (`M PRO`), while the problem writes
`M Pro`.

## Checks done on 2026-12-14

- The sheet has 3,218 non-empty rows below the header. One of them is blank apart from a single space
  in `RUN`; the export drops it. No other row has missing values.
- For every one of the 3,217 rows, `SWIM + T1 + BIKE + T2 + RUN` equals `FINALTM` to the second.
- No time is zero. Every row's `GENDER` matches its `CATEGORY` (CLY are all M, ATH all F).
- The data hold finishers only: there are no did-not-start or did-not-finish rows.
- Not yet checked: whether any times are implausible (e.g. the slowest T1 of 31 minutes); that is a
  task in `docs/TASKS.md`.
