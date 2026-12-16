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

## 2026-12-16, leg distributions (Claude session, `claude/project-thread-hd5wty`), task T10

- Evan asked for a quick look at whether real race results are a good basis for leg-time
  distributions. Fitted normal, lognormal, gamma, Weibull and shifted lognormal to each leg of the
  problem's data and of two public age-group races and one elite race. Files:
  `models/explore/leg_distributions/` (script, CSVs, two figures, README with results and options),
  `data/external/` (download script, de-identified splits, README).
- Rule 1: searches were about triathlon results data sets only; no page about the contest was shown
  or opened.
- Findings, for the team to decide on (no choice made): legs are right-skewed, so normal fits are poor;
  shifted lognormal fits best on every leg; legs are correlated (Spearman 0.33 to 0.79), and drawing
  legs independently makes the 99th-percentile total about 30 minutes too fast; real races have
  cutoffs and lighter tails, and the problem data's swim is much faster than the real races'.
- AI use: Claude found the data, wrote the scripts, and produced all tables and figures in these
  folders. Nothing here is adopted yet.

## 2026-12-16, leg distributions, revision (Claude session, `claude/project-thread-hd5wty`), task T10

- Evan: "we really want to minimize data scraping. This should be a math intensive project." Removed
  `data/external/` and the outside-race comparison; the analysis now uses only the problem's data.
- Evan questioned the swim times. Checked: 16 swims in the data beat the 1,500 m pool world record
  (10 men under 14:26.79, 6 women under 15:20.48; source in the folder README), fastest 12:02. Recorded
  in `models/explore/leg_distributions/README.md` as a data problem needing a correction or sensitivity
  check. A person (Evan) caught this; the earlier AI write-up called the swim "fast" without testing
  whether it was possible.

## 2026-12-16, congestion integral notes (Claude session, `claude/project-thread-hd5wty`)

- Evan described the team's congestion measure, the double integral of p(x,t)² over position and
  time, and asked what it means and why it is squared. Wrote `docs/plan/congestion-integral-notes.md`:
  meaning (collision probability), why squared, closed form for one wave with lognormal speeds
  (checked numerically), multi-wave cross terms, and open points. No decision recorded.
- AI use: Claude derived the closed form and wrote the notes.
