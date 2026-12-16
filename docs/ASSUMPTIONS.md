# Assumptions

Claims about the world the model relies on, numbered A1, A2, … in order. Each has a justification: a
source, a derivation, data in this repository, or the label **unverified** with a sensitivity check.
Reserve a number range in `docs/TASKS.md` before adding entries. Never renumber; to drop one, strike
it through and say why.

| # | Assumption | Justification | Status | Used in |
|---|---|---|---|---|
| A1 | The data set's athletes are representative of the athletes our race will attract, apart from the field size (about 2,000) | The problem gives the data "to assist you in preparing to organize your race" | given by the problem | all |
| A2 | Athletes in our race will race the same legs at the same speeds as in the data, unless a decision changes the distances (Problem Part 2) | Same distances (Olympic, Problem Note 1) | **unverified**: course, weather and wave position may change times | all |
| A3 | Within a leg, each athlete moves at a constant pace | Simplest model consistent with the data, which give only leg totals | **unverified**: pacing varies with hills and fatigue | `docs/plan/time-distributions.md` |
| A4 | Athletes' leg times do not depend on how crowded the course is (times are drawn from the data whatever the schedule) | Needed so that crowding can be computed from the times | **unverified**: crowding slows athletes, which is the effect we are reducing; the model measures crowding but does not feed it back | `docs/plan/congestion-measure.md` |
| A5 | CLY (Clydesdale) and ATH (Athena) athletes race like the open group of their gender | They are open-race categories (Problem Note 2) | **unverified**: check their times against the open groups | `docs/plan/time-distributions.md` |
