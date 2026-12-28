# Handoff

**Updated:** 28 December 2026, New York time. Replace this page at every checkpoint; its history is in git.

## Where we are
- **Planning.** No model has been run, nothing has been bought, no code of the framework exists.
- The goal, the checkpoints and the first stage ($75) are **proposed, not approved**. The layout of this repository is approved.
- Two independent reviewers back the plan. The checkpoints were written after that; two other reviewers read them three times, the last time with the new part on "one thing at a time". Their critical points are worked in; a last confirmation is awaited.

## Next step
1. The owner decides on the goal and on Stage 1 (checkpoints 1 to 3).
2. After a yes in the owner's own words: set `plan/goal-v1.md` to "approved", `plan/rules-v1.md` and all ten checkpoint pages to "locked", each with the date, add the decision to the log, push.
3. Then build step 1 of the design. Steps 1 to 8 are free and lead to checkpoint 1.

Until then: reading, notes and free calculations only.

## Open questions for the owner
1. Goal and Stage 1, up to $75?
2. Where may private job cards be kept? Needed before build step 6: this repository is public and the machine can be wiped.
3. Which models? Proposed: the six in the design. The three open ones are fixed with the goal (one may be replaced only at checkpoint 2), the frontier ones at checkpoint 9.
4. "One thing at a time" (the owner's idea of 28 December): part of the benchmark on last messages for about $17 more on open models (proposed; $10 to $26 more on each frontier model, once, if wanted), or a sixth benchmark of its own for about $16 on open models and $29 to $77 on each frontier model?
5. 3 and 6 open jobs only on open models? On frontier models they cost about $28 to $75 more each. Decided at checkpoint 9.
6. Venue: the NeurIPS 2027 track for evaluations and datasets (proposed; dates not posted), or the Agents in the Wild workshop at ICLR 2027 (due 1 February; the text must be mainly written by people)?
7. Who labels messages besides the owner? One person's labels are thin evidence.

## What not to do
- Launch, buy, rent or call a model. "Looks good" about another project is not a yes for this one.
- Write job cards or test values into this repository.
- Pool open and frontier models into one test after seeing the open result.
- Use the gap seen in checkpoint 3 to choose jobs, models or thresholds.

## Traps
- **The odds rest on assumed noise.** Checkpoint 3 replaces it.
- **An earlier pass mark for the night was 5 jobs.** A free simulation showed that it could not be reached, so it became 3 before any run. Only two of twelve settings reach 3.
- **Simulated drops must be exact.** An earlier version gave 5.4 to 5.8 points instead of 5 and made the odds look better. `level()` in `work/planning/many_models.py` fixes this.
- **Ten jobs share a chat.** An interval that ignores this raises false alarms from 3% to between 7% and 9%.
- **Old paths:** journal lines before 01:15 on 28 December name `planning/`, `notes/`, `PLAN.md` and `DESIGN.md`. These are now `work/planning/`, `paper/notes/`, `plan/old/` and `plan/design.md`.
- `power.py`, `power_items.py`, `verdicts.py`, `handoff.py` and `last_message.py` belong to an earlier plan with two models. `cost.py` and `budget.py` still feed `menu.py`.
- The Runpod address refused the login from this machine. It is not needed: the plan rents nothing.

## What still runs
Nothing: no paid run, no rented machine, no scheduled task.

## Access, by name only
| What | Name | State |
|---|---|---|
| Models, through one router | `OPENROUTER_API_KEY` | not set up; the owner opens the account and adds the key in the environment settings |
| This repository | working branch `claude/plan-reading` | push works |
| Manuscripts repository of the owner | | read only until the owner approves the finished text |
