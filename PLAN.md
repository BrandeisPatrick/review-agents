# Plan: one framework, five benchmarks

**Proposed on 28 December 2026. Not approved yet. Nothing has been run.** How to build it is in [DESIGN.md](DESIGN.md). Every figure on cost and odds is an estimate from the free scripts in `planning/`, with assumed noise.

## On one page

| | |
|---|---|
| **Question** | What gets worse, and by how much, when one agent in one chat holds up to ten open jobs for one person: the work, its memory, its reports, its handoffs? |
| **What we do** | Build one open framework that works like an always-on assistant. Run five benchmarks in it on frontier and open models, through their APIs. A short review of existing tests opens the paper |
| **Data** | 30 made-up jobs of ten kinds, 180 messages, 180 planted facts and rules, 48 simulated nights. About 1,640 job runs |
| **Methods** | Each job runs alone, alone but "padded" (its chat is filled to the length the job would live through in a ten-job chat), and with ten jobs open. Code scores the work; two models we do not test read the messages |
| **Budget** | Stage 1 about $59, cap $75. All six models about $561, open models only about $143, before the 5.5% card fee. No rented machines |
| **Target** | Is more forgotten with ten jobs open than with one, at equal length? A real 10-point rise should be found 9 times in 10 |
| **Reviewers** | Two independent reviewers at the plan, first results, main claims and final text |
| **Needed** | The owner's decision on the goal and Stage 1 |

## Why this is still open
- One fixed set-up around many models exists: Scale's private [PSI Bench](https://labs.scale.com/psi-bench) (17 December 2026, 18 models, 85 tasks). It is not open, and we found no run with several jobs open.
- Several jobs in one chat against each job alone exists in parts: [Switch-SWE](https://arxiv.org/abs/2611.02017) (coding), [ClonAct](https://arxiv.org/abs/2611.26346), [MiniMax Code](https://arxiv.org/abs/2612.13801) (3 or 5 tasks, one run each), [Beyond Prompts](https://arxiv.org/abs/2409.20222) (memory quizzes).
- **What we found nowhere** (45 frameworks and 85 tests, 28 December 2026): an open project in which one person keeps many real jobs open in one chat, code scores each job, time is simulated, live sessions are capped and any model plugs in; and a test of forgetting by the number of open jobs at equal length.
- A framework alone will not carry a paper. The paper leads with the finding. Details: `notes/closest_work.md`, `notes/frameworks.md`, `notes/novelty_many_jobs.md`.

## The five benchmarks

| Benchmark | Question | Compared with |
|---|---|---|
| 1. Ten jobs at once | Is the work as good as with one chat per job? Where does it break (3, 6 or 10 jobs, open models only)? | The same job alone |
| 2. Forgetting (**lead result**) | Are facts, corrections and promises still followed? | The same job, padded to equal length |
| 3. Clear last messages | Does the last message make sense to someone who reads nothing else? | The same job, padded |
| 4. Proper handoffs | Does it ask when it must, go ahead when it can, and pass on what the next one needs? | The same job, padded |
| 5. Overnight sessions | Can it share 5 slots among 20 scripted jobs while the person sleeps? The company cap is 10 in total | First come first served with parking; the best possible plan |

Each has its own score. There is no total. Benchmarks 1 to 4 use the same chats.

**The person** is scripted from a hidden card per job, the same for every model and condition. Six messages a job: request, detail, correction, change of mind, vague follow-up, last request that needs the earlier items. It cannot invent requests.

**The ten kinds of job:** two changes to one Go tool, a fix in a TypeScript project, inbox work, an invoice check, a weekly close (the routine), an offer letter, a comparison of two staff lists, a calendar with changing limits, a meeting agreed with another person's agent over A2A. Fresh versions of tasks from open sources; licences in `notes/job_sources.md`.

## Models

| Tested | Kind | Stage 1 | Stage 2 |
|---|---|---|---|
| DeepSeek V4.1 Flash | open weights, MIT | $3 | $26 |
| Qwen4-35B-A3B | open weights, Apache-2.0 | $2 | $17 |
| Mistral 5 Flash | open weights, modified MIT | $6 | $45 |
| Gemini Helium | frontier maker, mid price, half-price slow lane | $7 | $61 |
| Claude Sonnet 5.6 | frontier maker, mid price | $17 | $158 |
| GPT-6.2 Sol | frontier maker, mid price | $17 | $158 |

Add $3 (Stage 1) to test the readers and $41 (Stage 2) for the framework checks. Prices of more models: run `python3 planning/menu.py`. All are called through one router with a fixed host and version; the key is `OPENROUTER_API_KEY`, which the owner adds in the environment settings.
**Never tested, because they judge or play a part:** Kimi K3.1 Pro and GLM-5.4 (readers), GLM-5.3-Flash (picks card lines). A model should not judge itself or a model from the same maker. **One exception:** the outside check with AssistantEval keeps its own graders, an OpenAI and a Google model. That run shows only that the framework works there; no conclusion is drawn from its scores.

## Rules fixed in advance
- **Lead test, run once:** planted items without a look-alike, ten jobs open against padded, averaged over the chosen models with equal weight, 5% level. Only steps the agent reached; a job counts as forgotten if neither its name nor any of its values is left in the summary or the notes file. The interval counts jobs and whole chats. If no rise is found: "no 10-point rise" only if the count with unreached steps agrees, otherwise "jobs were dropped; forgetting unclear". Repeated leaving out one model at a time.
- **As good:** the 95% interval for ten jobs minus alone, in checks passed, lies above −10 points. **Worse:** not as good, and the whole interval lies below zero. **Cannot tell:** anything else. Checked in this order.
- **Breaking point:** the smallest of 3, 6 and 10 jobs where the job does worse than padded and the estimated loss is 10 points or more.
- Everything except the lead test is an estimate with a 95% interval, labelled exploratory. Overnight results are read only as an average over models.
- The list of models is fixed before Stage 2. If frontier models are added after the open results are seen, the open models carry the lead test.
- Results speak of a model **in this framework**, with the chat kept under 100,000 tokens and summaries of at most 8,000. In another set-up the order of models can change.

## What the numbers can show

| Models | Rise of 5 points found | Rise of 10 points found | Average known to within | One model known to within |
|---|---|---|---|---|
| Six | 47% to 86% | 93% to 100% | 4 to 6 points | 7 to 13 |
| Three open | 34% to 71% | 83% to 99% | 4 to 7 points | 7 to 10 |

It is not a ranking of close models: two models differ clearly only if their scores are about 8 to 11 points apart, or their losses under load about 13 to 18.

**Noise assumed in these odds** (log-odds, in `planning/many_models.py`): jobs 0.6, single runs 0.5, whole chats 0.4 or 0.7, models 0.6, extra harm to some jobs 0.3 and to some models 0.3. Items followed when padded: 90% or 75%. Stage 1 replaces these guesses.

## Stages

**Stage 1, about $59 with the card fee, cap $75.** Ten jobs, one of each kind. Each step is paid for only if the one before it went well.
1. Free: checkers, scripted person, overnight baselines.
2. Every model does the ten jobs alone (open models twice); readers and picker are tested. About $21.
3. One repair round, about $16 if everything is run again.
4. Ten jobs open: two chats on each open model, one on each frontier model (Sonnet and Sol last). Padded jobs: five on each open model, one on each frontier model. One night on each open model. About $38.

**Stage 1 must pass all of these**
- Checkers pass their tests, and the best overnight plan beats parking by at least 3 jobs on average (both free). In the free simulation two of twelve settings do; DESIGN.md uses one of them.
- The same code runs all six models; only the adapter differs.
- Jobs done alone are finished to between 35% and 90% on average, for frontier and for open models separately.
- At least 60% of planted items are followed when a job is done alone, in both groups.
- Each ten-job chat is shortened at least three times, and padded chats match what a job lives through in a ten-job chat: about 41 of the 60 turns, 490,000 of the 720,000 tokens and five of the eight shortenings.
- The person makes at most one fault in 150 replies. The picker gets at least 95 of 100 right. The readers catch 90% of 100 faulty messages and wrongly flag at most 3% of 100 good ones.
- Real cost is known; Stage 2 is priced again and its odds worked out again.

**Range:** $50 if models write little, $59 estimate, $69 if they write as much as in the closest study, $85 if one re-read in ten is not cached, $97 for both. So the repair fits only at the estimate. Code stops at $75; what is then missing is reported, and the owner is asked.

If a mark still fails after the repair: stop and tell the owner. If over 95% of items are followed both padded and with ten jobs open: ask before going on.

**Stage 2, each step with its own yes.** Open models ($129 for three): 30 jobs, twice alone, three times with ten open, twice padded, once with 3 and 6 open, 10 nights, the switches, the outside checks. Each frontier model ($61 to $158): once alone, twice with ten open, once padded, 5 nights.

**Range for all six:** $479 if models write little, $561 estimate, $921 if they write as much as in the closest study and one re-read in ten is not cached. At 50 calls a job instead of 30: $756 to $1,432.

## Proposed goal text
Goes into `GOAL.md` only when the owner approves it.

- **Question.** When one agent in one chat holds up to ten open jobs for one person, what gets worse, by how much and why: finished work, memory, last messages, handoffs? And can it share a capped number of sessions among 20 scripted jobs overnight? Answered on average over the models, and for each model with its uncertainty.
- **Paper.** One benchmark paper for an academic audience (researchers who build or test agents): an open, generic framework, five benchmarks inside it, results for frontier and open models, and a short coded review of existing tests. The bar is a conference paper, or a workshop talk or spotlight. The five benchmarks stay unless the owner agrees to drop one.
- **Framework.** It works like an always-on personal assistant: one main chat, helpers, notes, shortening, a simulated clock, a session limit, approval, work tools and another person's agent. It is the same for every model, and the chat is shortened at 100,000 tokens, with summaries of at most 8,000. Two open models also run without shortening. Results speak of a model in this framework. A new benchmark or model can be added without changing the core. Existing open parts are used where they fit.
- **Benchmarks.** (1) Ten jobs in one chat against one chat per job. (2) Forgetting across jobs. (3) Last messages that make sense alone. (4) Proper handoffs. (5) Overnight sessions under a cap. Each has its own score; there is no total.
- **Fixed rule.** Every chat is a continuous conversation over many turns, with a person who follows up, corrects, changes their mind, is vague and adds jobs.
- **Scope.** Models through their APIs. Frontier models from several makers and open models; the owner picks the list before Stage 2. No product is evaluated, and no app name stands beside a score. No help desks. Made-up people and data. The models that judge or play a part are not among those tested, except the graders of the one outside test.
- **Success.** One lead test (averaged over the chosen models, is more forgotten with ten jobs open than with one, at equal length, among steps the agent reached; "no 10-point rise" only if the count with unreached steps agrees) and estimates for the other four benchmarks are run and reported by rules fixed in advance, whatever the result. "As good" means the 95% interval rules out a loss of more than 10 points in finished work, corrections included. The same core runs every model and one outside test unchanged.
- **Stop.** After one repair, jobs done alone are still outside 35% to 90% on average for the frontier or the open models, or fewer than 60% of planted items are followed alone; the same core cannot run the models; the scripted person fails its check; a spending cap is reached; a new paper or open project already answers the question.
- **Budget.** Stage 1 up to $75 in API costs, card fee included. Rented GPUs $0. Each later step needs a new yes. Expected for the whole study, before the card fee of 5.5%: about $143 with open models only, about $561 with all six, up to about $920 if models write more and caching works less well, and more if jobs take 50 calls instead of 30.
- **Review.** Two independent critics at the plan, first results, main claims and final text.
- **Venue.** The NeurIPS 2027 track for evaluations and datasets, or the Agents in the Wild workshop at ICLR 2027 if the owner writes and analyses the paper personally.

## Open decisions of the owner
1. Goal and Stage 1, up to $75?
2. Which models? Proposed: the six above, chosen for good after Stage 1.
3. One router key for all models.
4. 3 and 6 open jobs only on open models (on frontier models about $28 to $75 more each)?
5. Venue: NeurIPS 2027 track for evaluations and datasets (proposed; dates not posted), or the Agents in the Wild workshop at ICLR 2027 (1 February, text must be mainly written by people)?
6. Who labels messages besides the owner? One person's labels are thin evidence for a paper of this kind.
7. Where private job cards are kept, before any are written (build step 6). This repository is public and the machine can be wiped. Proposed: one private store that the owner names.

## Main risks
- Someone opens or publishes the same thing first. Search again before each claim.
- The framework's own shortening causes the forgetting. Two open models also run without any shortening; other parts are switched off one at a time.
- Few jobs and models for this kind of paper. Claims rest on averages only.
- Costs run over because re-read text is not cached. The first chats measure it; the cap is in code.
- Jobs too easy for frontier models and too hard for open ones. One repair round, then stop.
