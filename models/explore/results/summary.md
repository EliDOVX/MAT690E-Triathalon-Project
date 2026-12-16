# Data exploration: leg times (tasks T4, T11)

Made by `models/explore/explore_times.py` from `data/tri_results.csv` (3,217 finishers).
Times in minutes unless marked h:mm. CLY and ATH are counted in the open groups.

## 1. Time on the roads (bike + T2 + run) and whole race

| Athletes | Bike + T2 + run (h:mm) | Whole race (h:mm) |
|---|---|---|
| Median | 2:27 | 2:58 |
| 90th percentile | 3:05 | 3:43 |
| 95th percentile | 3:18 | 3:59 |
| 99th percentile | 3:47 | 4:29 |
| Slowest | 5:14 | 5:57 |

If all athletes started together, roads would close when the first athlete leaves T1 (0:15 after the start) and open when the last finishes (5:57): a closure of **5:42**. Athletes who finish more than 5.5 hours after the first athlete reaches the bike course: 1.

## 2. Skewness by group and leg

Skewness of the raw times, and (in brackets) of their logarithms.

| Group | n | Swim | Bike | Run | Total |
|---|---|---|---|---|---|
| M PRO | 7 | +0.93 (+0.86) | -0.57 (-0.63) | +0.69 (+0.59) | +0.65 (+0.58) |
| F PRO | 6 | +0.60 (+0.59) | -0.42 (-0.43) | +0.82 (+0.74) | -0.15 (-0.18) |
| M PREMIER | 49 | +0.35 (+0.16) | +0.79 (+0.66) | +0.52 (+0.30) | +0.51 (+0.39) |
| F PREMIER | 18 | +0.66 (+0.58) | -0.38 (-0.57) | -0.23 (-0.37) | +0.27 (+0.08) |
| M OPEN | 2207 | +1.19 (+0.47) | +1.34 (+0.74) | +1.18 (+0.55) | +0.91 (+0.47) |
| F OPEN | 930 | +1.12 (+0.54) | +1.45 (+0.72) | +1.15 (+0.53) | +1.07 (+0.51) |

The open groups are skewed right even after taking logs, so a plain lognormal understates their slow tail. The pro and premier groups are too small to tell a shape.

## 3. Correlation between legs (all athletes)

| | Swim | Bike | Run |
|---|---|---|---|
| Swim | 1.00 | 0.42 | 0.45 |
| Bike | 0.42 | 1.00 | 0.67 |
| Run | 0.45 | 0.67 | 1.00 |

Leg times are positively correlated, so leg distributions cannot be added as if independent.

## 4. Which distribution family fits each leg (open groups)

KS = largest gap between the fitted and the empirical cumulative distribution (lower is better). The 99th percentile matters most: the slow tail sets road closure. Fitted by maximum likelihood with scipy. The shifted lognormal has 3 parameters, the others 2.

**M OPEN, swim** (n = 2207; data 99th percentile 36.3)

| Family | KS | Fitted 99th percentile |
|---|---|---|
| normal | 0.060 | 33.4 |
| lognormal | 0.031 | 34.5 |
| shifted lognormal | 0.015 | 36.3 |
| gamma | 0.040 | 34.0 |
| inverse Gaussian | 0.031 | 34.5 |
| skew-normal | 0.027 | 35.5 |

**M OPEN, bike** (n = 2207; data 99th percentile 120.9)

| Family | KS | Fitted 99th percentile |
|---|---|---|
| normal | 0.080 | 112.2 |
| lognormal | 0.054 | 114.0 |
| shifted lognormal | 0.011 | 121.0 |
| gamma | 0.063 | 113.2 |
| inverse Gaussian | 0.055 | 114.0 |
| skew-normal | 0.031 | 117.9 |

**M OPEN, run** (n = 2207; data 99th percentile 95.1)

| Family | KS | Fitted 99th percentile |
|---|---|---|
| normal | 0.089 | 87.1 |
| lognormal | 0.048 | 90.3 |
| shifted lognormal | 0.018 | 96.5 |
| gamma | 0.062 | 88.9 |
| inverse Gaussian | 0.050 | 90.3 |
| skew-normal | 0.037 | 92.9 |

**F OPEN, swim** (n = 930; data 99th percentile 33.3)

| Family | KS | Fitted 99th percentile |
|---|---|---|
| normal | 0.076 | 30.3 |
| lognormal | 0.046 | 31.0 |
| shifted lognormal | 0.034 | 32.4 |
| gamma | 0.056 | 30.8 |
| inverse Gaussian | 0.047 | 31.0 |
| skew-normal | 0.041 | 31.8 |

**F OPEN, bike** (n = 930; data 99th percentile 150.9)

| Family | KS | Fitted 99th percentile |
|---|---|---|
| normal | 0.075 | 133.9 |
| lognormal | 0.044 | 136.5 |
| shifted lognormal | 0.019 | 144.7 |
| gamma | 0.055 | 135.4 |
| inverse Gaussian | 0.045 | 136.5 |
| skew-normal | 0.028 | 141.4 |

**F OPEN, run** (n = 930; data 99th percentile 101.7)

| Family | KS | Fitted 99th percentile |
|---|---|---|
| normal | 0.080 | 91.1 |
| lognormal | 0.047 | 94.4 |
| shifted lognormal | 0.019 | 101.4 |
| gamma | 0.059 | 92.9 |
| inverse Gaussian | 0.048 | 94.4 |
| skew-normal | 0.033 | 97.3 |

## 5. Shifted lognormal fits

T = tau + exp(Y), Y normal with mean mu and standard deviation sigma; T and tau in minutes. The last column is the skewness left in log(T - tau); near 0 means the shifted lognormal captures the skew. Only groups with at least 100 athletes are fitted.

| Group | Leg | tau (shift) | Fastest in data | mu | sigma | Skew of log(T - tau) |
|---|---|---|---|---|---|---|
| M OPEN | swim | 10.5 | 15.0 | 2.507 | 0.320 | +0.01 |
| M OPEN | bike | 53.2 | 61.2 | 3.394 | 0.353 | +0.02 |
| M OPEN | run | 28.3 | 35.6 | 3.379 | 0.363 | +0.02 |
| F OPEN | swim | 11.3 | 15.7 | 2.371 | 0.291 | +0.03 |
| F OPEN | bike | 56.7 | 69.8 | 3.676 | 0.344 | +0.03 |
| F OPEN | run | 31.5 | 41.3 | 3.377 | 0.374 | -0.01 |

Figure: `figures/explore/shifted_lognormal_fit.png`.
