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

## 2026-12-16, working plan (Claude session, `claude/project-thread-fvzyh4`)

- Task T10 (added and done in this branch): recorded the plan so far from Evan's planning discussion
  in `docs/plan/working-plan.md` (course in Portsmouth and Exeter, NH; hand-drawn routes; slowest-first
  waves; DNF checkpoints with cutoffs worked back from reopening; objective of closure time plus a
  congestion penalty; deterministic, then Monte Carlo, then optimization). Added it to
  `docs/plan/README.md`.
- Nothing is recorded in `docs/DECISIONS.md`: the items are a draft until a team member signs them
  off. Flagged as open or unverified: the 30 km road distance, the 3% DNF cap, the cutoff percentile
  and buffer, and the congestion cost of slowest-first waves.
- AI use: Claude wrote this file from a summary of the discussion, which was held with Claude. Evan
  to confirm which ideas Claude proposed, for the AI Use Statement. No code, figures or tables.
