# Notes: the congestion integral ∫∫ p(x,t)² dx dt

Explanatory notes for the team's chosen congestion measure (Evan, 2026-12-16). These notes record
no decision; the definition still has to go in `docs/DECISIONS.md`.

## The measure

$$C = \int_{t_0}^{t_1}\!\int_0^L p(x,t)^2\,dx\,dt$$

where $p(x,t)$ is the probability density that a randomly chosen athlete is at position $x$ on a leg
at time $t$.

## What it measures, and why it is squared

- $\int p(x,t)\,dx = 1$ at every moment, however bunched the athletes are, so the unsquared integral
  carries no information.
- $\int p(x,t)^2\,dx$ is the probability density that **two** independently chosen athletes are at
  the same place at time $t$ (the "collision probability"). For two athletes at $X_1, X_2$ with
  density $p$, the density of $X_1 - X_2$ at 0 is $\int p(x)^2\,dx$.
- Congestion is about pairs: one athlete alone is never congested. With $N$ athletes the expected
  number of pairs within a small distance $\delta$ of each other at time $t$ is about
  $\binom{N}{2}\,2\delta\int p(x,t)^2\,dx$.
- For a fixed course length it is smallest when athletes are spread evenly and grows as they bunch.
  Integrating over $t$ adds up how much pair-crowding happens over the race.

## What it replaces

Threshold rules such as "congested if more than $k$ athletes per 100 m" need a $k$ we would have to
choose and defend, and they switch on or off. $C$ has no threshold and varies smoothly with the wave
start times, so it can be minimized directly.

## Building p(x,t) from lognormal leg times

If a leg's time is lognormal, $T \sim \mathrm{LN}(\mu_T, \sigma)$, then the speed on a leg of length
$L$ is $V = L/T \sim \mathrm{LN}(\mu_v, \sigma)$ with $\mu_v = \ln L - \mu_T$ (same $\sigma$).
Assuming constant speed on the leg, an athlete from a wave that starts the leg at time $s$ is at
$x = V(t - s)$, so for that wave

$$p_w(x,t) = \frac{1}{t-s}\, f_V\!\left(\frac{x}{t-s}\right), \qquad 0 \le x \le L.$$

**Closed form for one wave** (while nobody has finished the leg):

$$\int_0^\infty p_w(x,t)^2\,dx = \frac{1}{t-s}\int_0^\infty f_V(v)^2\,dv
= \frac{e^{-\mu_v + \sigma^2/4}}{2\sqrt{\pi}\,\sigma\,(t-s)}.$$

Derivation: substitute $y = \ln v$; $f_V(v)^2\,dv = \frac{1}{2\pi\sigma^2} e^{-(y-\mu_v)^2/\sigma^2} e^{-y}\,dy$,
a Gaussian integral equal to $\frac{e^{-\mu_v+\sigma^2/4}}{2\sqrt\pi\,\sigma}$. Checked numerically
(μ_v = ln 4, σ = 0.2, t − s = 600 s): both sides 5.936 × 10⁻⁴.

So within a wave, congestion falls like $1/(t-s)$ as the wave spreads out, and is lower when speeds
are more varied (larger $\sigma$) or faster (larger $\mu_v$).

**Several waves.** With wave $w$ holding a fraction $n_w/N$ of the field and starting at $s_w$,
$p = \sum_w \frac{n_w}{N} p_w$, and

$$\int p^2\,dx = \sum_w \left(\frac{n_w}{N}\right)^2 \int p_w^2\,dx
+ \sum_{w \ne w'} \frac{n_w n_{w'}}{N^2} \int p_w\,p_{w'}\,dx.$$

The cross terms measure overlap between waves; spacing waves apart shrinks them, which is the
tradeoff against road-closure time.

## Things to settle

1. **The start blows up.** As $t \to s$ the single-wave term behaves like $1/(t-s)$, whose integral
   over $t$ diverges: the model puts everyone at $x = 0$ at once. Options: give the start a width
   (athletes cross the start over some seconds), or start the time integral a fixed time after
   each wave starts.
2. **One integral per leg or one for the race.** Swim (1.5 km), bike (40 km) and run (10 km) have
   different lengths and different meanings of "crowded"; the course density per meter is not
   comparable across legs without a weight.
3. **Pairs at equal speed.** Two athletes side by side at the same speed count as congestion though
   neither blocks the other. A variant weights pairs by their speed difference (passing).
4. **Leg-to-leg correlation** matters for the bike and run, where waves have already mixed; see
   `models/explore/leg_distributions/README.md`.

## Variables

| Symbol | Meaning | Units |
|---|---|---|
| $x$ | Distance along the leg from its start | m |
| $t$ | Clock time | s |
| $p(x,t)$ | Density of a random athlete's position at time $t$ | 1/m |
| $C$ | Congestion measure | s/m |
| $L$ | Leg length | m |
| $T$ | An athlete's leg time | s |
| $V$ | An athlete's speed on the leg | m/s |
| $\mu_T, \sigma$ | Mean and standard deviation of $\ln T$ | — |
| $\mu_v$ | Mean of $\ln V$, $= \ln L - \mu_T$ | — |
| $f_V$ | Probability density of $V$ | s/m |
| $s, s_w$ | Time a wave starts the leg | s |
| $n_w, N$ | Athletes in wave $w$; athletes in total | athletes |
| $\delta$ | Distance within which two athletes count as together | m |
