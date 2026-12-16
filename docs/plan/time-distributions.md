# Distributions of leg times (draft)

From the team's planning discussion with Claude, 2026-12-15 and 2026-12-16 (task T11). **Draft:** not
signed off in `docs/DECISIONS.md`. Numbers come from `models/explore/results/summary.md` (made by
`models/explore/explore_times.py`). The arguments are to be examined more closely while the paper is
written.

## 1. The team's approach

- **Six groups:** gender × status (pro, premier, open). CLY (Clydesdale) and ATH (Athena) are
  open-race categories, so they are counted in M OPEN and F OPEN.
- Each group has a distribution of how far along the course its athletes are at each time; the team
  expected these to be **skewed right**, not normal. The model adds the groups together and changes
  the race's parameters to reduce congestion (see `congestion-measure.md`).
- **Keep it parametric as long as possible**: within each leg, and between groups where it can be
  done. Part of the work is finding a distribution that fits what we observe **and** is clean to add
  and transform. Switch to Monte Carlo (MC) only where parametric is no longer practical.
- **Pros (and premier) and congestion:** the team's view is that with so few pros, they cannot cause
  meaningful congestion. Suggested justification (Section 6) avoids tying this to how well their
  sample matches a distribution.

## 2. What the data show

- **Skewed right:** in the open groups, skewness is 1.1 to 1.45 per leg, and still 0.5 to 0.7 after
  taking logs, so a plain lognormal understates the slow tail. The pro (7 and 6 athletes) and premier
  (49 and 18) groups are too small to tell a shape.
- **Legs are correlated:** swim–bike 0.42, swim–run 0.45, bike–run 0.67. Leg distributions cannot be
  added as if independent.

## 3. Shifted lognormal for each group and leg

$$T = \tau + e^{Y}, \qquad Y \sim \mathcal N(\mu, \sigma^2),$$

with $T$ a leg time and $\tau$ a fixed shift. Compared with five other families (normal, lognormal,
gamma, inverse Gaussian, skew-normal), it fits best on every open-group leg (KS 0.011 to 0.034) and is
the only family whose 99th percentile is close to the data's (within about a minute in five of six
cases; 6 minutes low for F OPEN bike). The others understate the tail by up to 17 minutes, which
matters because the slow tail sets road closure. After subtracting $\tau$, the skewness left in
$\log(T-\tau)$ is −0.01 to +0.03.

| Group, leg | $\tau$ (min) | Fastest (min) | $\sigma$ |
|---|---|---|---|
| M OPEN swim / bike / run | 10.5 / 53.2 / 28.3 | 15.0 / 61.2 / 35.6 | 0.32 / 0.35 / 0.36 |
| F OPEN swim / bike / run | 11.3 / 56.7 / 31.5 | 15.7 / 69.8 / 41.3 | 0.29 / 0.34 / 0.37 |

Notes:

- The skew-normal is ruled out on its own terms: its skewness cannot exceed about 0.995, and the open
  groups' is 1.1 to 1.45.
- The shifted lognormal has three parameters, the others mostly two. The tail match is the stronger
  evidence, not the KS score.
- **$\tau$ is a fitted parameter, not a proven physical floor.** It is plausible as a top-speed time
  for the bike (53 min, about 45 km/h) and the run (28 min for 10 km), but not for the swim (10.5 min
  for 1,500 m is faster than any human).

## 4. Within a leg: exact

Let $f_T$ be a group's leg-time density, $d$ the leg length, and a wave of $N$ athletes start the leg
together at time 0. An athlete is at $x = d\,t/T$, so

$$\rho(x,t) = N\, f_T\!\left(\frac{d\,t}{x}\right) \frac{d\,t}{x^2} ,$$

in closed form, from the leg-time density directly (no separate speed distribution is needed).

- **Waves:** a wave starting at time $s$ replaces $t$ by $t-s$.
- **Groups:** several groups or waves on the same leg add their densities; each term stays exact.
- **Changing distances (Problem Part 2):** at constant pace, scaling a leg's distance by $k$ scales its
  time by $k$, which is again a shifted lognormal with $\tau \to k\tau$ and $\mu \to \mu + \ln k$.

## 5. Between legs: one approximation, checked by MC

**Arrival-time formulation.** Let $A(x)$ be the time an athlete reaches point $x$, measured along the
whole course: wave start + earlier legs and transitions + the part of the current leg already done.
For a wave of $N$ athletes, the number past $x$ at time $t$ is $N\,P(A(x)\le t)$, so

$$\rho(x,t) = -N \frac{\partial}{\partial x} P\big(A(x) \le t\big),$$

exactly, on every leg. The difficulty is only the distribution of $A(x)$, a sum of correlated leg
times:

- the normal is the only family closed under adding correlated variables, and it fits worst;
- the shifted lognormal fits best but is not closed under addition.

**Proposal:** keep it as parametric as possible. The shifts add exactly. The mean and variance of a
sum of correlated lognormals are exact in closed form (from
$E[e^{Y_i+Y_j}] = e^{\mu_i+\mu_j+(\sigma_i^2+\sigma_j^2+2r_{ij}\sigma_i\sigma_j)/2}$, with $r_{ij}$
the correlation of $Y_i$ and $Y_j$). Only the shape of the sum is approximated, by matching a lognormal
to those moments (the Fenton–Wilkinson approximation). Monte Carlo simulation of individual athletes
is then the **check** on the approximation, not the method. Story for the paper: we wanted both a good
fit and closure under addition, cannot have both, so we chose fit and kept sums parametric by matching
moments.

**Joint model of the legs.** A one-factor model, $Y_{\text{leg}} = (\text{shared fitness}) +
(\text{leg-specific skill})$, gives the correlations between legs naturally.

## 6. Small groups (pro, premier)

Suggested justification for treating the pros as negligible: they are about a dozen athletes spread
over 40 km of bike course, so their own crowding comes out near zero if they are simply kept in the
density sum; no special assumption is needed. Their distribution's shape affects neither road closure
(set by the slowest athletes) nor crowding (set by the large groups). The sponsor cares most that pros
are not held up, so they matter as the athletes who suffer congestion; starting them first makes that
cost near zero. For fitting: borrow $\sigma$ and the relative shift from the matching open group and
fit only the scale.

## 7. Future: deriving the shifted lognormal (not now)

Goal: justify the family from simpler random variables, not only from the fit. Sketch:

- **A speed ceiling.** If an athlete would finish the leg in $\tau = d/v_{\max}$ at a top speed nobody
  exceeds, and is slowed by a factor $1+Z$ with $Z \ge 0$ their shortfall, then
  $T = \tau + \tau Z$. If $\tau Z$ is lognormal, $T$ is exactly a shifted lognormal, and the shift is
  the leg time at the ceiling.
- **Why the shortfall is lognormal.** If the shortfall is the product of many independent factors
  (fitness, technique, body mass, age, equipment, experience), its log is a sum of many small terms, so
  by the central limit theorem it is close to normal.
- **Predictions to check:** (1) $\tau$ is plausible as a top-speed time (holds for bike and run, fails
  for the swim); (2) $\sigma$ is similar across legs if fitness is a shared factor (fitted: 0.29 to
  0.37); (3) the one-factor model reproduces the correlations between legs.

This makes the family reasonable, not proven; with the data's confirmation it is much stronger than
the fit alone.

## 8. Variables

| Symbol | Meaning | Units |
|---|---|---|
| $T$ | Leg time of one athlete | min |
| $\tau$ | Shift of the shifted lognormal | min |
| $Y$ | $\log(T-\tau)$, normal | log min |
| $\mu,\ \sigma$ | Mean and standard deviation of $Y$ | log min |
| $f_T$ | Density of $T$ | 1/min |
| $d$ | Leg length | m |
| $N$ | Athletes in a wave | athletes |
| $s$ | Wave start time | min |
| $A(x)$ | Time an athlete reaches point $x$ | min |
| $k$ | Factor by which a leg's distance is changed | none |
| $v_{\max}$ | Speed ceiling in the derivation sketch | m/min |
| $Z$ | Relative shortfall from the speed ceiling | none |
| $r_{ij}$ | Correlation between $Y_i$ and $Y_j$ | none |

## Open

1. Fit T1 and T2 too: they are not on the road, but they shift $A(x)$ and have long tails (T1 up to
   31 minutes).
2. Test the Fenton–Wilkinson approximation against MC on the bike and run.
3. Decide how to scale the data's 3,217 finishers to about 2,000 athletes.
