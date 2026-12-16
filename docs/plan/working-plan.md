# Working plan (draft)

What the team has settled on so far, from Evan's planning discussion on 2026-12-16. This is a draft,
not the approved plan: none of it is signed off in `docs/DECISIONS.md` yet, and no model code is
written until the plan's Part 1 is approved (see `CLAUDE.md`, "Order of work"). Items marked
**open** still need a team decision.

## 1. Course

- **Location.** The swim is in Portsmouth, NH; the bike heads toward Exeter, NH; the run is near
  Exeter.
- **Distances.** Olympic: 1.5 km swim, 40 km bike, 10 km run (Problem Note 1).
- **Bike detour.** Portsmouth to Exeter is about 30 km by road, so the bike route needs a detour of
  about 10 km to reach 40 km. The 30 km figure is **unverified** until the route is drawn.
- **Routes are drawn by hand**, in Google My Maps or the free tier of Ride with GPS (Strava's route
  builder needs a paid subscription). We compare 1 or 2 candidate routes rather than optimize the
  path, because the problem is about scheduling, not routing.
- **Segments.** Each route is split into segments where the roads change (for example, the bridge out
  of Portsmouth, town lines). Segment distances come from the drawn route. **Open:** the routes and
  their segment table.

## 2. Goal and requirements

- Roads are closed for **5.5 hours or less**, with margin (requirement R2). The closure is a hard
  constraint, never traded for a lower score.
- Congestion is kept low on every leg (requirement R1). How congestion is measured is task T5, and
  must come from an outside source, not a threshold we pick.

## 3. Race design levers

- **Wave order: slowest athletes first.** The slow tail is what keeps roads closed, so it starts
  earliest. **To check:** slowest-first means faster waves overtake slower ones, which works against
  the CEO's "slower swimmers should not slow down faster swimmers". The model must measure that cost,
  not assume it away.
- **DNF checkpoints with cutoff times.** An athlete who reaches a checkpoint after its cutoff is
  pulled from the course (did not finish, DNF).
  - Cutoff at a checkpoint = planned reopening time − a slow athlete's time for the rest of the course
    − a buffer. Which "slow athlete" (which percentile) and how big a buffer are **open**.
  - Checkpoints go where the roads change (bridge, town lines), besides T1 and T2.
  - Keep only checkpoints that meaningfully cut closure time: likely 1 or 2 on the bike and 1 on the
    run.

## 4. Optimization

- **Objective:** minimize total road-closure time plus a penalty for congestion. **Open:** the form
  and weight of the penalty (depends on T5).
- **Decision variables:** wave sizes, gaps between waves, checkpoint locations, cutoff times.
- **Constraints:**
  - road closure ≤ 5.5 h;
  - swim-wave size cap and road density caps (values from T5's sources);
  - DNF rate under a cap. The example value of 3% is **unverified**: it needs a source (typical DNF
    rates at Olympic-distance races) or a sensitivity check.

## 5. Method, in order

Simplest first; each step is added only if the one before it is shown to fall short, and the log
records how (`CLAUDE.md`, "Modeling standards").

1. **Deterministic model** with percentile athletes (5th, 50th, 95th) per leg, from
   `data/tri_results.csv`.
2. **Monte Carlo simulation** drawing split times from distributions (lognormal is the first
   candidate) fitted to the data set's race results.
3. **Optimization** by grid search, or simulated annealing if the grid is too large to search in a
   short run (about 10 minutes, 4 processes).
4. **Sensitivity analysis** on every unverified constant.

## 6. Next steps

1. Lock the course: draw the routes and record the segment distances.
2. Gather split data (the data set's legs and transitions; task T4 explores them).
3. Write the assumptions (`docs/ASSUMPTIONS.md`) and the objective, after T5 and T6.
4. Build the deterministic model (after the Plan gate).
5. Add Monte Carlo and optimization.

## How this relates to open tasks

- T5 (congestion definition) sets the density caps and the congestion penalty.
- T6 (road-closure measurement) settles what "closed" means; the checkpoint idea above is one input.
- T7 (draft the plan) starts from this file and `requirements.md`.
