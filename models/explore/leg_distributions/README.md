# Leg-time distributions (exploration, task T10)

**What this is.** A quick check of which probability distribution fits each leg's time (swim, T1,
bike, T2, run, total) in the problem's data. No outside race data is used (the team wants to avoid
scraping). Exploration only: it proposes options and makes no modeling choice (the plan's
Part 1 is not approved yet).

**Run** (from the repository root, about 10 s): `python models/explore/leg_distributions/fit_legs.py`.
Needs `numpy`, `pandas`, `scipy`, `matplotlib`.

**Input.** `data/tri_results.csv` (the problem's 3,217 finishers).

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
0.45). A slow swimmer is usually a slow cyclist and
runner. If a simulation draws each leg independently, the total time's spread shrinks: standard
deviation 19.7 min instead of 30.3, and the 99th-percentile total is 239.5 min instead of 269.2,
**about 30 minutes too fast**, right where the road-closure time is decided.

### The swim times are not physically possible for a 1,500 m swim

16 athletes swam faster than the world record for 1,500 m freestyle in a 50 m pool: 10 men under
14:26.79 (Johannes Liebmann, 2026) and 6 women under 15:20.48 (Katie Ledecky, 2018), source:
[Wikipedia, World record progression 1500 metres freestyle](https://en.wikipedia.org/wiki/World_record_progression_1500_metres_freestyle).
The fastest swim in the data is 12:02. Open-water swimming is slower than pool swimming (no walls to
push off, sighting, waves), so these times mean the swim course was short, current-assisted, or the
data are not real. The median, 22.4 min (1:30 per 100 m), is fast for an open field. Bike (median
27.9 km/h, fastest 42.0 km/h) and run look plausible. The swim's distribution therefore needs a
correction or a sensitivity check before it stands for a true 1,500 m swim.

## Options for the team (no choice made here)

1. **Lognormal per leg from the problem data, correlated through one ability factor.** μ and σ are
   the mean and standard deviation of ln(minutes) (swim 3.119, 0.174; bike 4.471, 0.154; run 4.077,
   0.195). Each athlete gets one standard normal Z (ability) and each leg an independent ε:
   ln t = μ + σ(ρZ + √(1−ρ²)ε). This keeps the correlation, needs no outside data, and scales to
   other distances (Problem Part 2).
2. **Shifted lognormal** (a minimum time plus a lognormal): best fit on every leg, one more parameter
   per leg.
3. **Plain lognormal, independent legs.** Simplest, but the total's 99th percentile comes out about
   30 minutes too fast, which understates road-closure time.
4. **Resample whole athletes from the problem data.** Keeps correlations and the slow tail, but is not
   a formula and inherits the swim problem above.
