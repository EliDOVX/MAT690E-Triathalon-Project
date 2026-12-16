# Log

Append only. Newest at the bottom. Each entry: date, who (session or person), what was done, files,
and any AI-use notes (methods proposed and adopted, figures or tables produced, errors a person caught).

---

## 2026-12-14, setup (Claude session, `claude/zen-edison-qbcp9p`)

- Created the repository layout, `CLAUDE.md` (Rule 1, workflow, standards, naming, style guide),
  `README.md`, the shared records in `docs/`, and `docs/plan/requirements.md`.
- Copied Problem A from the COMAP 2016 problems page into `docs/PROBLEM.md` word for word, and added the
  course's page limit. Only the problem page itself was opened (it also holds the text of Problem B;
  nothing else was searched or opened).
- Downloaded the attachment to `data/raw/HiMCM_TriDataSet.xlsx`, exported it to
  `data/tri_results.csv` (3,217 rows) with `data/export_tridata.py`, and documented the columns and
  checks in `data/README.md`.
- Recorded the team's three decisions so far (D1–D3).
- AI use: Claude wrote all files in this commit from the team's workflow document and instructions.

## 2026-12-14, course rules (Claude session, `claude/zen-edison-qbcp9p`)

- Recorded D4 (no letter to the Mayor) and D5 (teacher extension not released yet). Updated
  `docs/PROBLEM.md`, `docs/plan/requirements.md` (R6 struck), `docs/plan/final-checklist.md`,
  `CLAUDE.md` and `docs/TASKS.md` (T8 reworded, T9 added) to match.

## 2026-12-16, congestion and distributions (Claude session, `claude/zen-edison-qbcp9p`, task T11)

- Recorded the team's planning discussion of 2026-12-15 and 2026-12-16 in two draft plan files:
  `docs/plan/congestion-measure.md` and `docs/plan/time-distributions.md`. Added A3–A5. Nothing is in
  `docs/DECISIONS.md`: the team has not signed off, and the files conflict in part with
  `docs/plan/working-plan.md` on branch `claude/project-thread-fvzyh4` (open question 0 in
  `docs/TASKS.md`). Task number T11 was used because T10 is taken on that branch.
- Added `models/explore/explore_times.py` with its results and `figures/explore/shifted_lognormal_fit.png`,
  and `requirements.txt`.
- Ideas from the team: six groups (gender × status); skewed-right distributions per group, added
  together; a congestion measure like $\int\rho^2$ divided by width; cutoffs and wave order as levers;
  pros negligible because there are few; crowding matters more for amateurs; width set aside; one
  simple measure; parametric as long as possible, then Monte Carlo; deriving the distribution from
  simpler principles; the question of the exponent.
- AI use (Claude proposed): reading $\int\int\rho^2$ as pair-time and as the density athletes
  experience; that it covers overtakes weighted by $2\delta/\Delta v$; why exponent 2; the divergence at
  wave starts and the exact windowed form; comparing six families and choosing the shifted lognormal;
  the arrival-time formula $\rho = -N\,\partial_x P(A(x)\le t)$; Fenton–Wilkinson moment matching with
  MC as a check; the one-factor model; the speed-ceiling derivation sketch. Claude also wrote all files
  and code in this entry.
- Error caught (by Claude, while scripting): in chat on 2026-12-15 Claude said 6 athletes finish more
  than 5.5 hours after the first cyclist reaches the road; the correct number is 1 (the one-off
  calculation compared against the wrong time). The script's number is the one to use.
