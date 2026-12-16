# models/explore/

Data exploration only (no modeling choices are made here). Tasks T4 and T11.

| File | What it does |
|---|---|
| `explore_times.py` | Percentiles of time on the roads, a mass-start road closure, skewness by group and leg, correlations between legs, a comparison of six distribution families per leg, and shifted lognormal fits. |
| `results/summary.md` | Every table, readable without running code. |
| `results/fit_comparison.csv` | KS statistic and fitted 99th percentile per group, leg and family. |
| `results/shifted_lognormal.csv` | Fitted shifted lognormal parameters per open group and leg. |

Run from the repository root (a few seconds; needs the packages in `requirements.txt`):

```
python models/explore/explore_times.py
```

It also writes `figures/explore/shifted_lognormal_fit.png`.
