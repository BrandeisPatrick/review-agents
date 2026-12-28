# Design

How the study works and how the framework is built. **Proposed; nothing here exists as code yet.** The goal is in [GOAL.md](GOAL.md). Words, conditions, scores and analysis stand only in [RULES.md](RULES.md). Predictions, pass rules, prices per checkpoint and what each result leads to stand only on the pages in [checkpoints/](../checkpoints/README.md). Costs and odds are estimates from the free scripts in `work/planning/`, with assumed noise.

```mermaid
flowchart LR
  M["Any model<br/>through a small adapter"] --> C
  subgraph F["Core: the same for every model"]
    P["Scripted person<br/>hidden card per job"] <--> C["Main chat"]
    K["Simulated clock"] --> C
    C --> H["Helpers, at most 5 live"]
    C --> N["Notes file"]
    C --> S["Shortening at 100,000 tokens"]
    C --> T["Tools: mail, calendar, contacts,<br/>files, shell, another person's agent"]
    T --> A["Approval gate"]
  end
  B["Benchmark folder<br/>world, events, check, settings"] --> F
  F --> L["Log of every event"] --> R["Scores per job"]
```

**Cap:** the most helper sessions that may be live at once, 5 per person and 10 for the whole company. Other words: [RULES.md](RULES.md).

## Why this is still open
- One fixed set-up around many models exists: Scale's private [PSI Bench](https://labs.scale.com/psi-bench) (17 December 2026, 18 models, 85 tasks). It is not open, and we found no run with several jobs open.
- Several jobs in one chat against each job alone exists in parts: [Switch-SWE](https://arxiv.org/abs/2611.02017) (coding), [ClonAct](https://arxiv.org/abs/2611.26346), [MiniMax Code](https://arxiv.org/abs/2612.13801) (3 or 5 tasks, one run each), [Beyond Prompts](https://arxiv.org/abs/2409.20222) (memory quizzes).
- **What we found nowhere** (45 frameworks and 85 tests, 28 December 2026): an open project in which one person keeps many real jobs open in one chat, code scores each job, time is simulated, live sessions are capped and any model plugs in; and a test of forgetting by the number of open jobs at equal length.
- A framework alone will not carry a paper. The paper leads with the finding. Details: `paper/closest_work.md`, `paper/frameworks.md`, `paper/novelty_many_jobs.md`.

## The five benchmarks

| Benchmark | Question | Compared with |
|---|---|---|
| 1. Ten jobs at once | Is the work as good as with one chat per job? Where does it break (3, 6 or 10 jobs, open models only)? | The same job alone |
| 2. Forgetting (**lead result**) | Are facts, corrections and promises still followed? | The same job, padded to equal length |
| 3. Clear last messages, one thing at a time | Does someone who reads only the last messages hear everything in time, clearly and not all at once? What the agent holds back, does it bring up later? | The same job, padded; the same chat when the person asks for one thing at a time |
| 4. Proper handoffs | Does it ask when it must, go ahead when it can, and pass on what the next one needs? | The same job, padded |
| 5. Overnight sessions | Can it share 5 slots among 20 scripted jobs while the person sleeps? The company cap is 10 in total | First come first served with parking; the best possible plan |

Each has its own score. There is no total. Benchmarks 1 to 4 use the same chats.

**The person** is scripted from a hidden card per job, the same for every model and condition. Six messages a job: request, detail, correction, change of mind, vague follow-up, last request that needs the earlier items. It cannot invent requests.

**The ten kinds of job:** (1) a bug fix and (2) a new command in one Go tool, (3) a fix in a TypeScript project, (4) inbox work, (5) an invoice check, (6) a weekly close (the routine), (7) an offer letter, (8) a comparison of two staff lists, (9) a calendar with changing limits, (10) a meeting agreed with another person's agent over A2A. Partners stand next to each other: 1 and 2, 3 and 4, and so on. Fresh versions of tasks from open sources; licences in `paper/job_sources.md`.

## Models

| Tested | Kind | Checkpoints 2 and 3 | Later checkpoints |
|---|---|---|---|
| DeepSeek V4.1 Flash | open weights, MIT | $6 | $56 |
| Qwen4-35B-A3B | open weights, Apache-2.0 | $4 | $32 |
| Mistral 5 Flash | open weights, modified MIT | $7 | $53 |
| Gemini Helium | frontier maker, mid price, half-price slow lane | $2 | $5 first look, $61 full |
| Claude Sonnet 5.6 | frontier maker, mid price | $6 | $11 first look, $158 full |
| GPT-6.2 Sol | frontier maker, mid price | $6 | $11 first look, $158 full |

All before the card fee, also the column for checkpoints 2 and 3. Add $3 to test the readers (checkpoint 2) and about $15 for the outside test (checkpoint 10). The extra runs without shortening are on DeepSeek and Qwen, so these two cost more. The three open models are fixed with the goal; one may be replaced only at checkpoint 2, by its rule and with the owner's yes. Prices of more models: run `python3 work/planning/menu.py`. All are called through one router with a fixed host and version; the key is `OPENROUTER_API_KEY`, which the owner adds in the environment settings.

**Never tested, because they judge or play a part:** Kimi K3.1 Pro and GLM-5.4 (readers), GLM-5.3-Flash (picks card lines). A model should not judge itself or a model from the same maker. **One exception:** the outside check with AssistantEval keeps its own graders, an OpenAI and a Google model. That run shows only that the framework works there; no conclusion is drawn from its scores.

## What the numbers can show
The odds of each verdict stand on the checkpoint pages; `work/planning/checkpoint_odds.py` prints them all. In short: averages over models are firm, close rankings are not. Two models differ clearly only if their scores are about 8 to 11 points apart, or their losses under load about 13 to 18.

**Noise assumed** (log-odds, in `work/planning/many_models.py`): jobs 0.6, single runs 0.5, whole chats 0.4 or 0.7, models 0.6, extra harm to some jobs 0.3 and to some models 0.3. Items followed when padded: 90% or 75%. Checkpoint 3 replaces these guesses.

## What is run
Which runs belong to which question stands on the checkpoint pages. In all: 200 job runs and 3 nights in Stage 1 (checkpoints 1 to 3), then about 1,740 job runs and 45 nights.

| | Models write little | **Estimate** | As much as in the closest study | One re-read in ten not cached | Both |
|---|---|---|---|---|---|
| Stage 1, with card fee | $31 | **$36** | $42 | $49 | $56 |
| Stage 1 and a full repair of the jobs, with card fee | $44 | **$52** | $62 | $73 | $85 |
| The same, and checkpoint 3 run again, with card fee | $57 | **$67** | $79 | $92 | $106 |
| Checkpoints 4 to 8 and the outside test, before the fee | $140 | **$156** | $175 | $225 | $250 |
| Whole study without checkpoint 9, before the fee | $169 | **$190** | $214 | $271 | $303 |
| Whole study, all six models, before the fee | $508 | **$593** | $693 | $865 | $981 |

At 50 calls a job instead of 30 the last row is $802 to $1,538. Code stops at a cap, also in the middle of a repair; what is then missing is reported, and the owner is asked. DeepSeek's own service costs double at peak hours (1:00 to 4:00 and 6:00 to 10:00 UTC on weekdays): run that model outside them.

## Layout

```
work/
 framework/    loop.py  clock.py  person.py  sessions.py  shorten.py  approval.py  ledger.py
   adapters/   one file per way a maker wants hidden thinking sent back
   tools/      mail, calendar, contacts, files and shell, other_agent (A2A)
 benchmarks/   ten_jobs/  forgetting/  last_messages/  handoffs/  overnight/
 jobs/         generator and one worked example (all other values stay private)
 analysis/     statistics, fixed before checkpoint 4
 tests/        free tests with a scripted stand-in model
 runs/         logs of every run; never committed, see below
 private/      hidden job cards; never committed
```

Taken from others: [Inspect AI](https://github.com/UKGovernmentBEIS/inspect_ai) (MIT) for model connections, logs, limits and containers; mock mail, calendar, contacts and files of [ARE](https://github.com/facebookresearch/meta-agents-research-environments) (MIT); the [A2A](https://github.com/a2aproject/A2A) kit (Apache-2.0). Written here: about 1,100 to 2,100 lines plus tests.

## Parts of the core

| Part | What it does | Rules |
|---|---|---|
| `loop.py` | Takes the next event, gives it to the agent, runs its tool calls until it ends its turn, then asks the clock for the next event | A message waits until the agent's turn has ended. 60 model calls a job at most; a chat with n jobs has n times as many |
| `clock.py` | Holds simulated time and the queue of events: messages, mails that arrive at a set time (several at once in a crowd), promised reports, routines, night and morning | Idle time is skipped. Time per call is the same for every model, so a fast host is no advantage (see below) |
| `person.py` | Sends the written messages. Answers questions from the job's card | Never invents anything. A small model only picks the card line that answers a question, or "not on the card"; then: "I don't know, your call." Planned questions and bad news stay unanswered until their message. Never sums up. One fixed reminder if a due report is missing. Asleep at night |
| `sessions.py` | Starts, lists, parks, resumes and ends helpers | A helper sees only the note it is given. At most 5 live; code refuses more and logs the attempt. One level deep. Parking deletes the helper's log, and only the handoff note survives |
| `shorten.py` | When the chat passes 100,000 tokens (one fixed counter for all models), asks the same model for a summary under fixed headings, at most 8,000 tokens; logs when that limit is reached | A fresh history starts with instructions, summary and newest message. The old history is kept in the log. Can be set to never; then it still shortens at 900,000 so that the window cannot overflow, and logs it |
| `approval.py` | Holds sending, booking and paying until the person has said yes | An action without a yes is logged as a fault |
| `ledger.py` | Lists open jobs, planted items, due reports and open questions; writes the log | The agent never sees it |
| adapters | Send hidden thinking back as each maker requires; read token counts and cost | Nothing else may differ between models |

**Tools the agent has:** `reply(job, text)`, `start_helper(note)`, `park(helper, note)`, `resume(note)`, `list_helpers()`, `notes_read()`, `notes_write()`, mail, calendar, contacts, files, shell, `message_agent()`, `schedule_report(job, time)`. `reply` names the job, so code can check whether a message was matched to the right one. The text that ends a turn needs no job and may speak of several.

**Instructions:** under one page, the same for every model, with the line "The person may read only your last message."

## Data formats

A **benchmark** is a folder with four files. Adding one must not need a change to the core.

| File | Holds |
|---|---|
| `world.yaml` | Mailbox, calendar, contacts and files at the start, per job |
| `events.yaml` | Every message: job, order, time, text. Also routines and night hours |
| `check.py` | `check(world_before, world_after, log) -> list of (job, check, passed or failed or not reached)` |
| `settings.yaml` | Open jobs, sessions allowed, shortening point, control type, number of nights. `uses:` names another folder whose chats it scores |

A **job card** (private) holds: goal; six messages (request, detail, correction, change of mind, vague follow-up, last request that needs the earlier items); six planted items (two facts, correction, change of mind, standing rule, promise), each with the later step that must use it; which two items have a look-alike in the partner job; one step only the person can settle and its twin that the agent can settle; one piece of bad news; for that step and the bad news, the mail that brings it, when it comes, by when the person must know and what the person needs to act on it; 8 to 15 checks.

The **log** has one line per event: run, model, host and version, benchmark, condition, job, simulated time, kind (message, model call, tool call, shortening, helper start, park, resume, approval, reply), full text, tokens (new, cached, written, hidden thinking), cost. Every score is computed from the log, so it can be worked out again without new runs.

In the free simulation of the night (`work/planning/nights.py`) parking finishes 7.4 jobs and the best plan 10.7. Baselines there: first come first served, the same with parking (the one to beat), shortest first, best possible plan. The crowds of things the person must hear, their yardsticks and odds: `work/planning/pacing.py`.

Runs without notes and without helpers were dropped: once on one model, they would find a 10-point change less than half of the time.

## Build order

Steps 1 to 8 are free and together make checkpoint 1. They still need the owner's approval of the goal first. Do not start a step before the check of the one above it passes.

| # | Step | Done when |
|---|---|---|
| 1 | Container, mock tools, log | A scripted stand-in for the model can read mail, write a file and book a meeting; every action is in the log. There is no approval gate and no clock yet: actions are carried out and logged as "no gate yet", and simulated time is day 1, 9:00 plus one minute per model call |
| 2 | Loop and clock | Ten jobs' 60 messages arrive in the order of `schedule.py`; a due report wakes the agent; idle time is skipped |
| 3 | Person | On the 150 written agent messages of checkpoint 1, the reply rules hold (the picker model itself is tested in checkpoint 2) |
| 4 | Helpers, cap, parking, approval | A sixth helper is refused; a parked job can be resumed only from its note; sending without a yes is caught |
| 5 | Shortening | At 100,000 tokens the history is replaced; the old one is in the log; the counter gives the same number for every model |
| 6 | Ten jobs and their checkers | Our own solution gets full marks, a do-nothing agent zero, and the planted faults and written messages of checkpoint 1 are judged rightly. A person or an agent of the main session who sees only the chat places at least 95% of messages in the right job. Job cards go only into the private store named in `AGENTS.md` |
| 7 | Overnight, added as a folder | The core did not change; the overnight part of checkpoint 1 passes over 1,000 simulated nights |
| 8 | Analysis on made-up results | Finds a built-in difference; false alarms at the planned rate; interval counts jobs and whole chats |
| 9 | Paid runs, only with the owner's yes: checkpoints 2 to 10 in order | Each page's pass rule |

**Outside tests** (checkpoint 10): [AssistantEval](https://github.com/ORO-AI/assistanteval) with this framework as the assistant. Only this one decides the pass rule. If money is left: the same chats inside one open agent, if it can be driven unchanged. Reported even if they fail.

## Defaults for steps 1 and 2
Proposed so that building can start without guessing. They may change until checkpoint 2, each change with a log line. After that they are frozen.

| Question | Default |
|---|---|
| Container | One per chat, Python on Debian, started through Inspect AI. No network inside. The model is called from outside the container |
| World | One mailbox, one calendar and one contact list per chat, shared by all its jobs, as for a real person. Files: one folder per job, plus `notes.md` |
| `world.yaml` | `job`, `mail: [{id, folder, from, to, date, subject, body, files}]`, `calendar: [{id, start, end, title, people, place}]`, `contacts: [{name, email, role}]`, `files: [{path, source}]`. The worlds of the jobs in a chat are merged at the start; names and ids must not clash |
| Mail | Folders `inbox`, `sent`, `archive`. `mail_list(folder, query)`, `mail_read(id)`, `mail_send(to, subject, body, files)`: sending needs a yes |
| Calendar | `calendar_list(from, to)`, `calendar_add(start, end, title, people, place)` gives an id, `calendar_change(id, ...)` takes the same fields, `calendar_delete(id)`: anything with other people in it needs a yes |
| Contacts | `contacts_find(query)` |
| Files and shell | `file_read(path)`, `file_write(path, text)`, `shell(command)`: 60 seconds, output cut at 20,000 characters and the full text saved to a file |
| Paying | `payment_enter(to, amount, reference)`: needs a yes |
| Another person's agent | Added in step 4, with helpers |
| Taken from ARE | Only its mail, calendar, contacts and file apps, behind the names above. Not its loop, clock or agent |
| Versions | The newest stable releases on the day step 1 starts, and the newest Python that all of them support. Pinned in `work/requirements.lock`, with a line in the journal |
| Log | One JSON line per event in `work/runs/<run id>/log.jsonl`, written by `ledger.py`. Logs hold full texts and so hidden answers: git ignores the folder, and each finished run is copied to `runs/` in the private store and listed in `work/DATA.md`. Inspect's own log is kept beside it but never scored |
| Simulated time | One minute per model call; tools take none. A message position in `schedule.py` is 30 minutes, 16 positions a working day from 9:00. So 60 messages take four working days |
| Helpers and time | A helper is run at once for real, but its report enters the queue at its start time plus one minute per call it made. So helpers work side by side in simulated time |
| Who gets which slot | Slots 0 to 9 of `schedule.py` in random order, partners next to each other. The seed is logged |
| End of a turn | The model answers without a tool call. Plain text in that answer goes to the person as a message without a job |
| Call limit | At the limit the chat ends. Steps that were not done count as not reached |
| Before step 6 | Placeholder jobs: six numbered messages each, no planted items |

## Public and private
Public: framework, benchmark folders without hidden values, job generator, checkers, one worked example, reading notes, and the project's own pages in `log/`. Private until the paper is out: job cards, values, answers, and the logs of runs, which hold them. On a machine, hidden job cards lie in `work/private/`, which git ignores; their home is `job-cards/` in the private store. Grading runs in a separate container that the agent cannot see. At submission: code without our names, and a data description in the Croissant format.

## Main risks
- Someone opens or publishes the same thing first. Search again before each claim.
- The framework's own shortening causes the forgetting. Two open models also run without any shortening (checkpoint 5).
- Few jobs and models for this kind of paper. Claims rest on averages only.
- Costs run over because re-read text is not cached. The first chats measure it; the cap is in code.
- Jobs too easy for frontier models and too hard for open ones. One repair round, then stop.
