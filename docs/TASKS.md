# Task board

Claim a task on `main` before starting: move it to **Claimed** with your session or name, the date,
the files you will change, and any assumption range you reserve. Move it to **Done** with a pointer to
the log entry. Task numbers are never reused.

## Open

| # | Task | Who | Files | Done when |
|---|---|---|---|---|
| T1 | Confirm the remaining course rules with the teacher (see `docs/DECISIONS.md`, "Still to decide") | human | `docs/DECISIONS.md`, `docs/PROBLEM.md` | Each rule recorded as a decision |
| T2 | Make `main` the default branch (create it from the setup branch); decide public repository vs. teacher invite; make sure every team member can merge and delete branches | human | GitHub settings | Done on GitHub, noted in the log |
| T3 | Every team member reads `docs/PROBLEM.md` and `data/README.md` (Setup gate) | human | `docs/DECISIONS.md` | Gate signed off |
| T4 | Explore the data (partly done in T11: `models/explore/`; still to do: T1 and T2, age, implausible times): distribution of each leg and transition by category, gender and age; implausible times; pace (min/100 m, km/h, min/km) per leg | agent | `models/explore/`, `figures/explore/` | Markdown summary with figures; no modeling choices made |
| T5 | Sources for the constants the congestion measure still needs: the interaction distance $\delta$ at a mass swim start (see `docs/plan/congestion-measure.md`), and density standards if the team keeps density caps (`working-plan.md`). Subject searches only (Rule 1) | agent | `docs/plan/congestion-options.md` | Sources and values, for the team to choose |
| T6 | Options for how to measure road-closure time (which segments, from when to when, rolling vs. whole-course closure, cutoffs for slow athletes) | agent | `docs/plan/road-closure-options.md` | Options with consequences, for the team to choose |
| T7 | Draft the plan from `docs/plan/requirements.md` once T5 and T6 are decided | agent + team | `docs/plan/` | Plan gate signed off |
| T8 | Adapt the previous project's `paper/build_paper.py` (ask the team for the file: sessions here cannot reach that repository); make the paper outline | agent | `paper/` | One command builds `.md`, `.docx`, `.pdf` |
| T9 | Add the teacher extension when it is released: text to `docs/PROBLEM.md`, rows to `docs/plan/requirements.md` | human + agent | `docs/` | Extension recorded and in the requirements table |

## Claimed

| # | Task | Who | Since | Files | Reserved |
|---|---|---|---|---|---|

## Done

| # | Task | Log entry |
|---|---|---|
| T0 | Repository setup: rules, problem text, data, shared records, plan skeleton | 2026-12-14, setup |
| T11 | Record the congestion measure and time-distribution discussion (`docs/plan/congestion-measure.md`, `docs/plan/time-distributions.md`) and the exploration behind it (`models/explore/`). Reserved A3–A9 | 2026-12-16, congestion and distributions |

## Open questions (for the team)

0. **Two draft plans disagree.** `docs/plan/working-plan.md` (branch `claude/project-thread-fvzyh4`,
   task T10) minimizes closure time plus a weighted congestion penalty with density caps;
   `docs/plan/congestion-measure.md` (T11) minimizes crowding $\int\int\rho^2$ with road closure as a
   constraint only. Keep one, then record the decision.

1. The data have 3,217 finishers; the race expects about 2,000. Do we resample the data down to
   2,000, scale the category mix, or both?
2. How many pros and premier athletes do we expect? The data have 13 pros and 67 premier.
3. Divisions (who gets awards) and waves (who starts together) are separate choices. Do we want
   waves built from divisions, or allowed to cut across them?
