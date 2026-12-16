# data/external/

Public results from other Olympic-distance races (1.5 km swim, 40 km bike, 10 km run), used only to
check the problem's data (task T10). They are not the problem's data.

| File | What it is |
|---|---|
| `fetch_external.py` | Downloads the three races below and writes `external_splits.csv`: `python data/external/fetch_external.py` |
| `external_splits.csv` | One row per entrant, 2,139 rows. Names, bib numbers and residence are dropped. |

Source: the public GitHub archive [matsubo/triathlon-result-data](https://github.com/matsubo/triathlon-result-data)
(Japanese race results collected from published result pages), downloaded 2026-12-16.

| `race` | Race | Field | Entrants | Finishers |
|---|---|---|---|---|
| `yokohama_2024_ag` | Yokohama, 2024-05-12, Olympic distance | age group (mass participation) | 1,164 | 972 |
| `kisarazu_2024_ag` | Kisarazu, 2024-06-30, Olympic distance | age group | 917 | 765 |
| `japan_champs_2023_elite_men` | Japan Championships, 2023-10-15, elite men | elite, draft-legal | 58 | 45 |

Columns: `race`, `field`, `status` (`finisher`, or the race's own code: `DNF` did not finish, `DNS`
did not start, `DSQ` disqualified, `TOV` over the time limit, `LAP` lapped out, `SKIP`/`OPEN` other
non-finish codes as published), `age`, `gender`, `age_group`, then `SWIM`, `T1`, `BIKE`, `T2`, `RUN`,
`FINALTM` as h:mm:ss.

- The two age-group races publish no T2: their `BIKE` includes T2 and `T2` is blank. For every
  finisher `SWIM + T1 + BIKE + RUN = FINALTM`, except one Yokohama finisher with no T1 or bike time
  (dropped in the analysis).
- The elite race reports all five times and they add up to the total for every finisher.
