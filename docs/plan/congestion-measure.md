# Congestion measure: crowding as pair-time (draft)

From the team's planning discussion with Claude, 2026-12-15 and 2026-12-16 (task T11). **Draft:** not
signed off in `docs/DECISIONS.md`, and it conflicts in part with `docs/plan/working-plan.md` on branch
`claude/project-thread-fvzyh4` (see "Open" at the end). The arguments here are to be examined more
closely while the paper is written.

## 1. What the team has said so far

- Roads only need to be closed for the bike and run. The team intends to use **cutoff times** and
  **wave order** as the main levers.
- Congestion should be **one measure**, the simplest that can be defended. The team's starting idea
  was "the integral of the density squared, divided by the width of the course".
- Crowding cannot be ignored: skilled athletes may be comfortable in a crowd, but amateurs are not.
  Counting overtakes alone is not enough, and counting both crowding and overtakes is too complicated.
- **Course width** is left out for now. Multiple routes of different widths may be an extension later.
- **The paper must convincingly justify** measuring crowding rather than overtakes, and must justify
  the exponent 2 (rather than 1.5, or anything else above 1).

## 2. The measure

Treat each leg as a line. Let $\rho(x,t)$ be the number of athletes per meter at position $x$ (m)
and time $t$ (s). The congestion of a race plan is

$$C = \int\!\!\int \rho(x,t)^2 \, dx \, dt ,$$

summed over every leg and the whole race. Lower is better. $C$ is only compared between race plans,
so it needs no threshold for "too congested".

## 3. Why $\rho^2$: the pairing argument

**Close pairs at one moment.** Say two athletes interact (block, draft, bump) when they are within a
short distance $\delta$ of each other. An athlete at $x$ has about $2\delta\,\rho(x,t)$ others within
$\delta$ (ahead or behind). There are $\rho(x,t)\,dx$ athletes in a short stretch $dx$, so the number
of ordered close pairs is about $\int 2\delta\,\rho^2\,dx$, and each pair is counted twice:

$$\text{close pairs at time } t \approx \delta \int \rho(x,t)^2 \, dx .$$

The square appears because a pair needs two athletes in the same place.

**Over the race.** $\delta C$ is the total **pair-time**: for every pair of athletes, the time they
spent within $\delta$ of each other, added up over all pairs. $\delta$ multiplies every race plan's
score by the same constant, so it cannot change which plan is best, and we never choose a closeness
threshold for the ranking (but see Section 6).

**What an athlete feels.** Dividing by the total athlete-time on the course gives

$$\bar\rho_{\text{exp}} = \frac{\int\!\!\int \rho^2 \, dx\, dt}{\int\!\!\int \rho \, dx\, dt} ,$$

the **average density an athlete experiences**, averaged over every athlete and every moment of their
race. The denominator is the sum of all athletes' race times, which the wave schedule does not change
(only cutoffs do), so minimizing $C$ is minimizing $\bar\rho_{\text{exp}}$. It is not the average
density of the course: an empty stretch of road lowers the course average but nobody is there to
feel it (the same effect as the "class-size paradox": the average class a student sits in is larger
than the average class size a school reports).

## 4. Why crowding covers overtakes

When a faster athlete passes a slower one at speed difference $\Delta v$, the two are within
$\delta$ of each other for a time $2\delta/\Delta v$. So every overtake adds pair-time inversely
proportional to $\Delta v$:

- a quick pass at a large speed difference adds almost nothing, and hinders almost no one;
- a slow pass, where the faster athlete is stuck behind for minutes, adds a lot: this is the problem's
  own example ("a crowd of slower swimmers should not slow down faster swimmers");
- athletes moving together in a pack add their whole shared time, which is the crowding amateurs
  dislike.

A count of overtakes treats a one-second pass and a five-minute struggle the same. Pair-time weights
each pass by how long it blocks, and it includes crowding. Proposed check for the paper: report the
number of overtakes of the chosen plan next to the other plans' (not optimized, only reported), to
show the chosen plan is not bad on overtakes either.

## 5. Why the exponent 2

- **Exponent 1** gives $\int\!\!\int \rho = $ total athlete-time, which no wave schedule changes: it
  cannot tell plans apart. Any useful exponent is above 1.
- **Exponent 2** counts pairs (Section 3).
- **Exponent 3** counts triples (three athletes all within $\delta$), so it weighs dense clumps more.
- **Exponent 1.5** has no counting meaning.

So 2 is the lowest exponent that responds to the schedule, and the one with a meaning. Sensitivity
check: rerun the final comparison with exponents 1.5 and 3 and report whether the chosen plan changes.

## 6. A catch at the starts, and the exact form

$\delta\int\rho^2dx$ assumes $\rho$ barely changes over a distance $\delta$. That fails at a wave
start, where the whole wave is at $x = 0$. In the continuous model a wave that starts together spreads
over a width proportional to $t$, so $\int\rho^2dx \approx N^2/(ct)$ for some constant $c$ just after
the start, and $\int dt/t$ from $t = 0$ is infinite for every plan. The exact pair count does not have
this problem:

$$P = \tfrac12 \int\!\!\int\!\!\int \rho(x,t)\,\rho(y,t)\, \mathbf 1\{|x-y|<\delta\} \, dx\, dy\, dt .$$

$P$ is finite (at most $N^2/2$ pairs at any moment) and equals $\delta C$ wherever athletes have
spread out. Near a start, a wave of $N_w$ athletes adds about $\tfrac12 N_w^2$ times the time it takes
to spread beyond $\delta$: the measure penalizes **wave size quadratically**, which is the incentive
we want. So $\delta$ does matter at the starts and needs a sourced value there (for example, a
spacing between swimmers at a mass start); elsewhere it drops out.

## 7. Variables

| Symbol | Meaning | Units |
|---|---|---|
| $x$ | Position along a leg, from the start of the leg | m |
| $t$ | Time since the first wave starts | s |
| $\rho(x,t)$ | Athletes per meter at $x$ and $t$ | athletes/m |
| $C$ | Congestion: $\int\!\!\int\rho^2\,dx\,dt$ | athletes²·s/m |
| $\delta$ | Distance within which two athletes interact | m |
| $P$ | Pair-time: total time pairs of athletes spend within $\delta$ | pair·s |
| $\bar\rho_{\text{exp}}$ | Average density an athlete experiences | athletes/m |
| $\Delta v$ | Speed difference of two athletes in an overtake | m/s |
| $N_w$ | Athletes in wave $w$ | athletes |

## Open

1. **Conflict with `working-plan.md`** (branch `claude/project-thread-fvzyh4`), which proposes
   minimizing closure time plus a weighted congestion penalty, with density caps from cited sources.
   This file proposes minimizing $C$ with road closure (with margin) as a constraint only. The team
   decides which; then one plan file is kept.
2. A sourced value of $\delta$ at the swim start (and wherever athletes are bunched).
3. Whether to keep width out entirely (with constant width per leg it only rescales $C$).
