# Decisions

Only add at the end, never edit. "Owner" means in the owner's own words. "Agent" means decided by the leading agent within its limits. Dates are New York time. Decisions before 28 December 01:15 were collected here from the journal.

| Date | Who | Decision | Why |
|---|---|---|---|
| 2026-12-27 | Owner | Every test is a continuous conversation over many turns, never one prompt | Fixed rule of the project |
| 2026-12-27 | Owner | Three main ideas stay in one paper: ten jobs at once, forgetting, overnight sessions | |
| 2026-12-27 | Agent | Forgetting is compared with a padded chat of equal length, not with a short one | Otherwise length alone could explain it |
| 2026-12-27 | Owner | Clear last messages are part of the evaluation | |
| 2026-12-27 | Owner | Proper handoffs are one more benchmark | |
| 2026-12-28 | Owner | A benchmark paper: one generic framework, several benchmarks in it, frontier and open models through their APIs. Products are not evaluated | |
| 2026-12-28 | Agent | Six models proposed, three frontier and three open; readers and picker come from other makers | A model should not judge itself |
| 2026-12-28 | Owner | This repository holds plan, instructions, design and progress. Nothing is launched | Any agent must be able to pick up the work |
| 2026-12-28 | Owner | Shared layout and drift rules for all research repositories approved. The goal and the $75 for Stage 1 are **not** approved | |
| 2026-12-28 | Agent | Proposed: the open models carry the lead test, frontier models repeat it with a verdict of their own | They are bought only after the open result is seen, so one pooled test would allow stopping when it looks good |
| 2026-12-28 | Agent | Ten checkpoints proposed for this paper, each with its rule set in advance; all are locked together at approval | A later rule must not be fitted to an earlier result |
| 2026-12-28 | Agent | After independent review: frontier models meet ten-job chats only at checkpoint 9. Stage 1 falls from about $59 to $36; the cap stays $75 | The control should be proven on cheap models first, and the repair round now fits under the cap |
| 2026-12-28 | Agent | After independent review: added a test of pasted against lived work, a second round without shortening, other correct solutions and real transcripts as checker tests, and a page for last messages and handoffs. Dropped the runs without notes and without helpers | The first four close gaps in the lead claim; the dropped runs were too few to show anything |
| 2026-12-28 | Owner | One more aspect: does the agent learn not to report everything at once, but bring things up one by one while it keeps track of the rest? | So that the person is not overwhelmed |
| 2026-12-28 | Agent | Proposed: this becomes part of benchmark 3 (last messages), not a sixth benchmark. "Told in time" and "at once" are shown together. A thing that can wait may be held back; it is a fault only if it is not told in time | It uses the same chats, and the old score would have punished an agent for holding back on purpose. The owner decides |
| 2026-12-28 | Agent | After independent review: words, conditions, scores and analysis moved into one locked file, `plan/rules-v1.md`. The three open models are named in the goal | These rules could have been changed after a result without the drift check noticing |
| 2026-12-28 | Agent | After independent review: after a rise the paper claims "doing ten jobs at once"; "having ten jobs open" only if pasted minus padded is above zero as well | The old wording favoured the stronger claim when the check was unclear |
| 2026-12-28 | Owner | All research repositories are public, old notes are deleted, all have the same clean format, and the research skill is included | |
| 2026-12-28 | Agent | Format taken from the layout in the skill: `plan/GOAL.md` and `plan/DESIGN.md`, no folders inside folders except under `work/`. `plan/RULES.md` stays as one extra page. A new goal version goes into `GOAL.md` and the old one is kept as `GOAL-v1.md` | One format for all projects; the rules of scoring are too long for the goal page |
| 2026-12-28 | Owner | One repository for each research project, no separate private one; private data and models go to private storage on Hugging Face. All projects are prepared for handoff to other agents | This settles where hidden job cards go |
| 2026-12-28 | Agent | Goal text, expected costs corrected: about $190 instead of $176 without checkpoint 9 (the frontier models' runs of checkpoint 2 were left out), and a third figure for Stage 1, $67, if both repairs are needed. The cap of $75 stays | Found by a pick-up test; the old sums were too low |
| 2026-12-28 | Agent | Rules and checkpoint 6, contradictions removed before any lock: the limit of 60 calls may be raised once at checkpoint 3, as that page already said; the person's last message of a day is at 16:30, as in the schedule; why 2 of the 5 slots are closed at first. Defaults for build step 1 filled in. No pass rule changed | Two pages said different things |
| 2026-12-28 | Agent | Goal text: the first look at the frontier models and their full runs each need a yes of their own, as checkpoint 9 already said | The goal spoke of one yes for both |
| 2026-12-28 | Owner | A `main` branch is made from the current plan and becomes the default. This approves no goal, stage, run or spending | All research repositories show their plan in the same place |
| 2026-12-28 | Owner | A curated data set for the next agent goes to the private Hugging Face store. All research projects may update their main or default branch with the data card, handoff notes and logs once their data set is ready: nothing private, nothing deleted, no runs, no spending | So the next agent starts from clean material. This approves no goal, stage or run |
| 2026-12-28 | Agent | In the data set, real people's messages are marked "pattern only", recordings of their sessions are left out, and names are removed. Where two notes differ on a licence, the stricter one counts | The study uses made-up people only |
