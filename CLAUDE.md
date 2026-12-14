# CLAUDE.md: rules for AI sessions in this repository

This repository is a team's MAT690 math modeling paper on **HiMCM 2016 Problem A, "Swim, Bike, and
Run"** (planning a triathlon's divisions and wave starts to limit congestion and road closure). The
problem is in `docs/PROBLEM.md`.

Read this file, `docs/PROBLEM.md`, `docs/TASKS.md`, the end of `docs/LOG.md` and `docs/DECISIONS.md`
before doing anything. Where this file and a team member's instruction disagree, the team member wins.

## Rule 1: no outside solutions

Nobody, human or AI, looks at past solutions, judges' commentary, papers, blogs, videos or forum
posts about the HiMCM 2016 problems. Web searches are about the subject (triathlon wave starts,
course capacity, swim or bike congestion, road-closure practice, athletes' speeds), **never** about
the contest, COMAP or this problem: do not put "HiMCM", "COMAP", "Swim, Bike, and Run" or the problem's
wording in a search. If a search or page shows anything about the contest's solutions anyway, do not
open it, and record what happened in `docs/LOG.md`.

## How work is shared

- **The previous project's repository is not reachable from here.** When a task needs one of its
  files (e.g. `paper/build_paper.py`, its `CLAUDE.md`), ask the team for it at that point; don't
  rebuild it from scratch.

- **Shared record on `main`:** `docs/TASKS.md` (claim before starting), `docs/LOG.md` (append only),
  `docs/ASSUMPTIONS.md`, `docs/DECISIONS.md`. A new session should understand the state of the project
  from these alone.
- **One task per session, one claim, one merge.** Claim the task in `docs/TASKS.md` on `main` first,
  work on your branch, merge into `main` when the task is done (not at the end of the session), and
  add a log entry.
- **Humans decide, agents propose.** For any modeling choice (a definition, a constant, a division
  rule, a scoring rule), list the options with their effect on the results and **wait**. Make the
  change only after a team member decides. Record the decision in `docs/DECISIONS.md` with their
  name, the date, and their words. Do not undo or rework a recorded decision; if you think one is
  wrong, say so and ask.
- **One owner per file family** at a time (`paper/`, `models/<name>/`, `docs/plan/`). Do not edit a
  file family another open task has claimed.
- **Assumption numbers:** when a task will add assumptions, reserve a range (e.g. A20–A29) in its
  claim in `docs/TASKS.md`, and use only that range.
- **No work left on a branch overnight.** Merge it (into `experiments/` if it is not part of the
  model) or record in the log that it is abandoned. Agents cannot delete branches; a human does.
- **Short runs:** a model run takes at most about 10 minutes and 4 processes.
- **AI-use record:** when an AI proposes a method the team adopts, or code produces a figure or table
  used in the paper, note it in the log entry. When a person catches an AI error, log that too; the
  AI Use Statement is written from these entries.

## Order of work (gates are signed off by a team member in `docs/DECISIONS.md`)

1. **Setup and reading.** Gate: everyone has read the problem; course rules recorded.
2. **Plan** in `docs/plan/`, starting from `docs/plan/requirements.md`. **No model code before the
   plan's Part 1 is approved**; code before then only explores the data (`models/explore/`).
3. **First end-to-end version:** crude, but answers every problem part with one figure each.
4. **Improve and analyze:** sensitivity checks, then **model freeze** two days before the due date.
5. **Paper:** outline early; sections written as their model part freezes; executive summary last.
   There is no letter to the Mayor (D4).
6. **Review and format:** consistency check (`docs/plan/final-checklist.md`), page count in Google
   Docs, text freeze.

## Modeling standards

- Every variable, term and constant serves a row of `docs/plan/requirements.md` or a recorded
  decision. If it doesn't, leave it out.
- Use the simplest method that answers the question. Add complexity only after the simple one is shown
  to fail, and record how it failed.
- Every constant has a source, a derivation, data in this repository, or the label **unverified**
  plus a sensitivity check. Claims about the world go in `docs/ASSUMPTIONS.md`.
- "Congestion", "adequate", "best" and similar words are defined from an outside fact (a cited
  standard, a measured capacity, the data), not a threshold we pick.
- The final answer must meet every stated requirement **with margin** (road closure well under 5.5
  hours, not at 5.5). The rule that selects the final answer may not trade a stated requirement for an
  internal score.
- After each full run, check units and orders of magnitude, each requirement's margin, that each
  objective term actually varies across options, and that the result is stable to uncertain choices.
- Results are readable without running code: CSV, Markdown and PNG outputs, with a README per folder.

## Naming (fixed; do not rename without a recorded decision)

- The problem's questions are "Problem Part 1", "Problem Part 2", "Problem Part 3" (the problem's Part I,
  II, III), with Arabic numerals. Part 1's two questions are "Problem Part 1(a)" (divisions) and
  "Problem Part 1(b)" (wave schedule). A teacher addition, if any, gets one name, recorded in
  `docs/DECISIONS.md`, and is used everywhere.
- Assumptions are A1, A2, …; decisions D1, D2, …; tasks T1, T2, …. Numbers are never reused or
  renumbered.
- Legs and transitions use the data's names: swim, T1, bike, T2, run. Categories as in the data
  (`M OPEN`, `CLY`, ...); "division" means a group we award, and "wave" means a group that starts
  together; keep the two words separate.
- Times in the paper as clock times (7:00 a.m.) or durations in h:mm; distances in m and km.
- When something is renamed, rename it everywhere in one commit, then grep for the old name.

## Paper style guide

- The reader knows basic math: define every term before using it.
- Answer each question first, in its own terms (a list of divisions, a table of wave start times),
  then explain. The executive summary states the answers with numbers.
- Equations in LaTeX with every variable defined, with units; each section that uses variables ends
  with a variable table.
- Tables and figures numbered by section (Table 4.1, Figure 4.2); every figure has a caption saying
  what it shows and how it was made.
- APA citations, including the AI tool: Anthropic. (2026). *Claude* [Large language model].
- Percentages as 25%; differences of percentages in "percentage points".
- Plain, conversational sentences; no filler.
- A weaknesses section with real weaknesses, each with a possible improvement.
- Every number in the paper matches a result file. When text is cut, search for everything that
  pointed to it.
- Length: 8 to 20 pages, not counting references, title page, table of contents, appendices,
  executive summary, or AI Use Statement. Measured in Google Docs, not in a local PDF build.
- The paper links to this repository, so everything committed here is meant to be read by the
  teacher: keep it tidy and never commit secrets or personal information.
