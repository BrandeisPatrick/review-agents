# Log

Dates are New York time.

## 2026-12-27

- 20:36 Start. Nothing built yet. Allowed before approval: reading, searching and checks that a tool starts. No model runs, benchmarks or new data.
- 20:37 Checks: Docker 29.10.2 starts and runs `hello-world`. Python 3.13.18, 4 CPUs, 15 GB memory, about 60 GB free disk. arXiv, OpenReview and Hugging Face answer. The Runpod REST address answered 502 twice (to retry).
- 20:39 Literature search starts. Notes go to `notes/`, one file per topic. Search date for all notes: 27 to 28 December 2026.
- 20:41 Read AOS-Bench and CorpGen in full (`notes/closest_work.md`). At ten jobs, two of AOS-Bench's five systems show no clear loss.
- 20:41 Claude prices checked on the live pricing page: Sonnet 5.6 $2 in, $10 out, $0.10 cache read; Opus 5.6 $4, $20, $0.20 per million tokens.
- 20:41 `planning/cost.py`: the first guess of $40 (Sonnet) and $85 (Opus) for 10 jobs, 2 sides, 2 repeats, 50 calls a job is about right ($38 and $75 at middle settings).
- 20:41 `planning/power.py`: 10 jobs with 2 repeats is two long chats and cannot support a general statement about the gap.
- 20:47 The starting belief "no test compares real jobs in one conversation with one session each" is FALSE as worded. Switch-SWE (Nov 2026) does it for coding with fixed requests; MURMUR does it for many users with short tasks. The claim must be narrowed (`notes/closest_work.md`, `notes/forgetting.md`).
- 20:54 Five reading notes finished: forgetting, simulated people and judges, products and A2A, sessions over time, job sources. Second close test found: ClonAct (19 Nov 2026), which starts from the same idea of one window for all jobs.
- 20:58 Venue rules read. The AgentWild workshop requires papers to be "primarily human-authored". TMLR stopped taking surveys on 1 September 2026; arXiv wants reviews accepted elsewhere first.
- 20:58 Cost and power recalculated for the likely design (`planning/budget.py`, `power.py`, `power_items.py`). About $49 for a first stage of 10 jobs on Sonnet; about $233 to $345 for 20 jobs with 4 to 6 repeats. All noise values are assumptions until a first stage is run.
- 20:58 Runpod retried: login refused (401) on one address, server error (502) on the other. Not usable yet.
- 21:01 Correction: the times first written in this log were guesses and ran up to 30 minutes fast. They now follow the commit and file times.
- 21:04 Novelty search finished (47 queries). Two late finds read: VendorOnboarding (7 Dec 2026) already links errors to the number of open cases for one kind of email job, and ORGWorld (2 Dec 2026) runs two tracks alone and together. Only the combination of our conditions was not found.
- 21:04 Budget range widened: at the output per call seen in VendorOnboarding, stage 1 would cost about $84 instead of $49 and stage 2 about $394 instead of $241.
- 21:06 Map of existing tests finished: 85 tests in `notes/landscape.csv`, from 2,533 unique arXiv records and 24 web searches. 22 have two or more jobs open at once, 4 count the person's messages or effort, none caps the number of sessions. Most rows rest on the abstract and a keyword search.
- 21:06 All eight reading tasks are done. Plan drafting starts; the plan and review notes stay outside this public repository.
- 21:15 Study sizes recalculated after review (`planning/budget.py`, `planning/verdicts.py`): stage 1 about $49 on Sonnet (range $42 to $76); the equal-length control costs more than first thought.
- 21:21 Schedule fixed so that all ten jobs are open for half of the messages (`planning/schedule.py`); costs recalculated: stage 1 about $51 on Sonnet, stage 2 about $315 on Sonnet and $70 on Haiku. Added how costs grow if jobs take 40 or 50 calls.
- 21:23 Overnight test: a free simulation (`planning/nights.py`) shows perfect scheduling gains about 3 jobs of 20 over first come, first served with parking. The planned pass mark of 5 could not be reached, so it is now 3, set before any run. Paid stages now go one model at a time.
- 21:24 Plan reviewed three times by two independent critics; both back it. Sent to the owner for a decision. Nothing runs until they approve.
- 23:39 The owner asked for one more scoring rule: the last message of a turn must make sense to someone who reads nothing else. Read the closest papers (`notes/last_messages.md`) and worked out cost and power (`planning/last_message.py`). Plan only; nothing was run.
- 23:55 Two new reviewers read the plan with the last-message rule. Both asked for changes: count what is hidden under later replies, compare at equal length, test the readers on messages with known gaps, and cite closer work. Changed the design, cost and odds (`planning/last_message.py`, `notes/last_messages.md`) and sent it back to them. Nothing was run.
- 00:01 The owner asked for proper handoffs as one more thing to measure. Read the closest tests (`notes/handoffs.md`), designed a check that needs no new runs (`planning/handoff.py`) and priced the plan again (`planning/budget.py`): needless questions are now found by code, so two AI judges are no longer needed. Both reviewers get the combined plan. Nothing was run.
- 00:07 Both new reviewers back the plan with last messages and handoffs. Main fix from their readings: an item the agent has to ask for again counts as forgotten. Plan page updated for the owner. Nothing runs until they approve.
- 00:30 The owner widened the goal: a benchmark paper with one generic framework, several benchmarks inside it, and frontier and open models tested through their APIs. The products themselves are not evaluated. Read what exists: about 45 frameworks and benchmarks (`notes/frameworks.md`), 36 models with prices and licences (`notes/models.md`), and the public description of Grok Bot (`notes/products_and_a2a.md`). No open project does all of it; Scale's private PSI Bench already put 18 models into one always-on set-up.
- 00:30 New planning scripts: `planning/menu.py` (cost of each benchmark set per model) and `planning/many_models.py` (odds when results are averaged over models). Draft design: 30 jobs, three open and three frontier models, about $553 in all or $137 for the open models alone. Under assumed noise a 10-point rise in forgetting is found 96% to 100% of the time. Nothing was run.
- 00:35 Plan rewritten around one framework with five benchmarks and six models; two new reviewers are reading it. Added odds for last messages, handoffs and 3 or 6 open jobs to `planning/many_models.py`, and the least version of a first stage to `planning/menu.py`. Nothing was run.
