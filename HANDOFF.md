# Handoff

**Updated:** 28 December 2026, 17:11 New York time. Replace this page at every checkpoint; its history is in git.

## Where we are
- **Planning is finished; the owner's decision is open.** No model has been run, nothing has been bought, no code of the framework exists.
- The goal, the checkpoints and the first stage ($75) are **proposed, not approved**. The layout of this repository is approved, and it is public by the owner's choice.
- Two independent reviewers back the plan. The checkpoints were written after that; two other reviewers read them four times, the last two times with the new part on "one thing at a time". Both back them. **They have not read the small corrections made on the afternoon of 28 December** (cost sums, contradictions, defaults for build step 1; see [decisions](log/decisions.md)); a fresh agent checked those. What was changed after each review stands in the [journal](log/journal.md).
- **The hand-over data set is ready**, private on Hugging Face ([data card](work/DATA.md#data-card-of-the-hand-over-data-set)). It holds other people's open tasks and our clean lists, not study data.
- The owner is handing the project to another agent, who will review it first. The session that wrote this stops here.

## Next step
1. **New agent:** follow "Before you do anything" in [AGENTS.md](AGENTS.md). Then tell the owner in a few plain lines: the goal, the status, the next step and the limits. If the owner asks for a review of the plan, give your findings; change nothing in the goal, rules or checkpoint pages without a line in decisions.
2. The owner decides on the goal and on Stage 1 (checkpoints 1 to 3).
3. After a yes in the owner's own words: set `plan/GOAL.md` to "approved" and quote the words in it, set `plan/RULES.md` and all ten checkpoint pages to "locked", each with the date. Bring the status up to date in `README.md`, on this page and in the first line of `plan/DESIGN.md`. Add the decision to the log, push. A yes to the goal as written also settles decision 2 (inside benchmark 3), unless the owner says otherwise. The goal names two venues on purpose; the choice goes into decisions.
4. Then build step 1 of the [design](plan/DESIGN.md#build-order). Steps 1 to 8 are free and lead to checkpoint 1. For step 6, the ten jobs, start from the starter tasks in the private store: 32 open tasks, at least two for each kind of job, with what each one lacks ([data card](work/DATA.md#data-card-of-the-hand-over-data-set)).

Until then: reading, notes and free calculations only.

## Open decisions of the owner, with our advice
| # | Decision | Advice | Needed |
|---|---|---|---|
| 1 | Goal and Stage 1, up to $75? | Yes. Expected $36; $52 if the jobs need repair; $67 if the ten-job comparison must be run again too | Now |
| 2 | "One thing at a time" (the owner's idea of 28 December): inside the benchmark on last messages, or a sixth benchmark? | Inside: about $17 more on open models. A sixth costs about $16 on open models and $29 to $77 on each frontier model. Both checkpoint reviewers agree | With 1 |
| 3 | May a Claude key that already exists in the owner's environment be used if Claude does not work well through the router? | Yes, only for that case. It was never read. Its name stands in the `README.md` of the private store | Before checkpoint 2, which runs Claude Sonnet alone (about $6) |
| 4 | Venue | The NeurIPS 2027 track for evaluations and datasets; its dates are not posted. The Agents in the Wild workshop at ICLR 2027 is due 1 February and wants text written mainly by people | Now, if the workshop is wanted; else after Stage 1 |
| 5 | Who labels messages besides the owner? | One co-author who marks the same messages and steps as the owner, about 4 hours by our guess. One person's labels are thin evidence. No checkpoint page counts on it | Best before checkpoint 3, where the owner's first checks are |
| 6 | Which frontier models get the full runs, and 3 and 6 open jobs too? | All three. Checkpoint 2 already runs them alone (about $15 with the card fee, part of Stage 1); 3 and 6 jobs only on open models (about $28 to $75 more for each frontier model) | Checkpoint 9 |

The three open models are fixed with the goal; one may be replaced only at checkpoint 2.

## What not to do
- Launch, buy, rent or call a model. "Looks good" about another project is not a yes for this one.
- Write job cards or test values into this repository, or open a second repository for them. They go into the private store.
- Show a reviewer the reports of an earlier reviewer.
- Pool open and frontier models into one test after seeing the open result.
- Use the gap seen in checkpoint 3 to choose jobs, models or thresholds.

## Traps
- **Costs before and after the card fee.** Totals for Stage 1 include the 5.5% fee; prices for each model and everything after Stage 1 do not. The tables in the design say which is which; `work/planning/menu.py` prints them all.
- **The odds rest on assumed noise.** Checkpoint 3 replaces it.
- **An earlier pass mark for the night was 5 jobs.** A free simulation showed that it could not be reached, so it became 3 before any run. Only two of twelve settings reach 3.
- **Simulated drops must be exact.** An earlier version gave 5.4 to 5.8 points instead of 5 and made the odds look better. `level()` in `work/planning/many_models.py` fixes this.
- **The coding tasks of SWE-Together do not bring their tests.** `test.sh` looks for tests by name, and most of them stand only in the reference solution. Our coding jobs need tests of their own.
- **Ten jobs share a chat.** An interval that ignores this raises false alarms from 3% to between 7% and 9%.
- **Old paths in the log.** Lines before 01:15 on 28 December name `planning/`, `notes/`, `PLAN.md` and `DESIGN.md`; lines until 15:50 that day name `plan/goal-v1.md`, `plan/rules-v1.md`, `plan/design.md`, `plan/old/` and `paper/notes/`. Now: `work/planning/`, `paper/`, `plan/GOAL.md`, `plan/RULES.md`, `plan/DESIGN.md`. The replaced plan and five unused scripts were deleted; they are in the git history before that afternoon.
- `cost.py` and `budget.py` hold prices of an earlier plan when run alone. `menu.py` uses their token counts and has the current costs.
- The Runpod address refused the login from this machine. It is not needed: the plan rents nothing.

## What still runs
Nothing: no paid run, no rented machine, no scheduled task.

## Access, by name only
| What | Name | State |
|---|---|---|
| Models, through one router | `OPENROUTER_API_KEY` | not set up; the owner opens the account and adds the key in the environment settings |
| Private files | Hugging Face data set `review-agents-private` in the owner's account, which has the same name as on GitHub; if the machine does not sign in by itself, `HF_TOKEN` with write access | private; writing works. Holds the hand-over data set |
| This repository | `main` is the default branch and shows the plan. Work on `claude/plan-reading` or a branch of your own | push works; `main` changes only on the owner's yes. On 28 December the owner allowed one kind of update: data card, handoff notes and logs |
| Manuscripts repository of the owner | `manuscripts` | read only until the owner approves the finished text |
