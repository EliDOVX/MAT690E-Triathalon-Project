# Leg-time distributions (exploration, task T10)

**What this is.** A quick check of which probability distribution fits each leg's time (swim, T1,
bike, T2, run, total) in the problem's data, compared with two real age-group Olympic-distance races
and one elite race. Exploration only: it proposes options and makes no modeling choice (the plan's
Part 1 is not approved yet).

**Run** (from the repository root, about 10 s): `python models/explore/leg_distributions/fit_legs.py`.
Needs `numpy`, `pandas`, `scipy`, `matplotlib`.

**Inputs.** `data/tri_results.csv` (the problem's 3,217 finishers) and `data/external/external_splits.csv`
(see `data/external/README.md`).

| Output | What it holds |
|---|---|
| `fits.csv` | For each data set, leg and candidate distribution: parameters (minutes), AIC, Kolmogorov–Smirnov distance D, and the error of the fitted 95th and 99th percentiles in minutes. `rank_by_AIC` 1 = best. |
| `percentiles.csv` | 5th, 50th, 95th, 99th percentiles, from the data and from each fit |
| `correlations.csv` | Spearman correlation between every pair of legs, and Pearson correlation of log times |
| `field_compare.csv` | Median, coefficient of variation, skewness, and 95th/50th percentile ratio per leg and data set |
| `independence_check.csv` | Total times if legs were drawn independently, vs. the real totals |
| `fits_problem_data.png` | Histograms of the problem data with the fitted densities |
| `qq_problem_data.png` | Q-Q plots: data quantiles against each fit's quantiles |

Candidates, all fitted by maximum likelihood: normal; lognormal; gamma; Weibull; shifted lognormal
(time = a fixed minimum + a lognormal part, three parameters).

## Results

### Problem data (3,217 finishers), times in minutes

| Leg | Data p5 / p50 / p95 / p99 | Best fit (AIC) | Shifted lognormal parameters | Plain lognormal μ, σ (of ln minutes) | Lognormal p99 error | Normal p99 error |
|---|---|---|---|---|---|---|
| Swim | 17.3 / 22.4 / 30.3 / 35.4 | shifted lognormal | shift 5.77, μ 2.817, σ 0.234 | 3.119, 0.174 | −1.6 | −2.8 |
| T1 | 4.2 / 7.6 / 14.8 / 19.4 | shifted lognormal | shift 1.32, μ 1.831, σ 0.465 | 2.038, 0.380 | −0.9 | −3.4 |
| Bike | 70.2 / 85.9 / 114.9 / 130.7 | shifted lognormal | shift 48.67, μ 3.625, σ 0.347 | 4.471, 0.154 | −5.7 | −8.6 |
| T2 | 1.3 / 2.7 / 6.5 / 9.4 | shifted lognormal | shift 0.39, μ 0.859, σ 0.578 | 1.033, 0.489 | −0.6 | −2.1 |
| Run | 44.0 / 58.3 / 83.6 / 98.0 | shifted lognormal | shift 18.82, μ 3.679, σ 0.288 | 4.077, 0.195 | −5.2 | −9.3 |
| Total | 141.2 / 178.8 / 239.3 / 269.2 | shifted lognormal | shift 61.44, μ 4.771, σ 0.244 | 5.197, 0.160 | −7.1 | −15.7 |

- Every leg is right-skewed (skewness 0.9 to 1.9), so a **normal distribution is a poor fit**: it
  puts the slowest athletes 2 to 9 minutes too early per leg, and even predicts negative transition
  times at the low end.
- **Plain lognormal** gets the middle right but its tail is too light: the 99th-percentile bike and
  run are about 5 to 6 minutes too fast. **Shifted lognormal** (a minimum time plus a lognormal) is
  best by AIC on every leg and gets the 95th and 99th percentiles within about 2 minutes. Beyond the
  99.5th percentile (a handful of very slow bikers, up to 3:12) every fit is still too light
  (see `qq_problem_data.png`). Gamma and Weibull are worse than lognormal on every leg.
- The same ranking holds for the open categories alone (pros and premier removed).

### Legs are strongly correlated

Spearman correlations in the problem data are 0.33 to 0.79 (bike–run 0.68, T1–bike 0.79, swim–run
0.45); the two real age-group races show 0.46 to 0.72. A slow swimmer is usually a slow cyclist and
runner. If a simulation draws each leg independently, the total time's spread shrinks: standard
deviation 19.7 min instead of 30.3, and the 99th-percentile total is 239.5 min instead of 269.2,
**about 30 minutes too fast**, right where the road-closure time is decided.

### Real race results compared (finishers only)

| Data set | n | Swim p50 | T1 p50 | Bike(+T2) p50 | Run p50 | Total p50 | Total p95/p50 |
|---|---|---|---|---|---|---|---|
| Problem data | 3,217 | 22.4 | 7.6 | 88.9 (bike+T2) | 58.3 | 178.8 | 1.34 |
| Kisarazu 2024, age group | 765 | 36.1 | 5.3 | 88.2 | 57.5 | 188.4 | 1.26 |
| Yokohama 2024, age group | 971 | 32.8 | 5.6 | 78.3 | 48.4 | 166.6 | 1.20 |
| Japan Championships 2023, elite men | 45 | 17.6 | 1.2 | 61.2 | 35.3 | 116.2 | 1.04 |

- Bike and run in the problem data look like a real age-group field (Kisarazu's medians are within
  1 minute). The problem data's **swim is fast** (median 22.4 min, 1:30 per 100 m) next to real
  age-group swims of 33 to 36 min, and its T1 is slow (7.6 vs. 5.3 to 5.6 min). Both are properties
  of the course (current, distance to transition), which is why the problem's own data, not another
  race's, should set our times.
- The real races have **lighter slow tails** (total p95/p50 of 1.20 to 1.26, vs. 1.34). They enforce
  cutoffs: about 7% of starters in each race have no official finish (DNF, over the time limit, or
  another non-finish code; Kisarazu 61 of 835, Yokohama 78 of 1,051), and they are not among the
  finishers. The problem data list finishers only and have no cutoff visible
  (slowest total 5:58). In Yokohama the swim is even symmetric (normal fits best), consistent with a
  swim cutoff trimming the tail.
- **Elite results are not a usable basis for the open field:** spreads are 2% to 5% of the median
  (vs. 16% to 18%), their bike is draft-legal pack riding, and three-parameter fits collapse to a
  normal. They are only relevant for the few pro and premier athletes.

## Options for the team (no choice made here)

1. **Resample whole athletes from the problem data** (bootstrap rows). Keeps each athlete's five times
   together, so correlations and the real slow tail come for free; nothing to fit. Cannot produce a
   time slower than the slowest in the data, and changing distances (Problem Part 2) needs a pace
   scaling rule.
2. **Fitted shifted-lognormal legs, drawn with correlation** (e.g. correlated normals on the log scale,
   using `correlations.csv`). Smooth and easy to scale for Problem Part 2; 5 × 3 parameters plus a
   correlation matrix; tail beyond the 99.5th percentile still a little light.
3. **Plain lognormal, independent legs.** Simplest, but the total's 99th percentile comes out about
   30 minutes too fast and each leg's tail several minutes too fast, so it understates road-closure
   time. Not recommended without a correction.
4. **Published summary statistics** (means and percentiles from other races). Gives medians but no
   correlations and no slow tail, and those races' courses differ (swim above), so useful only as a
   check on the data.
