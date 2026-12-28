# Landscape of tests relevant to personal agents (working notes)

Status: IN PROGRESS. Started 2026-12-28 (UTC). How each item was read is marked FULL / SECTIONS / ABSTRACT / SUMMARY PAGE.

## 1. Three starting sources

### PSI Bench (Scale Labs with Hark) - FULL page read (no paper found on the page)
https://labs.scale.com/psi-bench - first release 17 Dec 2026, page revised 22 Dec 2026 (15 -> 18 models).
- 85 tasks, 9 "universes" (one person's app history each), 10+ apps per universe, 3 runs per task, 18 models. Simulated clock; task horizon 0.1 to 57.4 simulated days.
- One task per run. The page describes no run in which several separate user jobs are open together.
- The agent is woken by a user message, an app notification, or a check it scheduled for itself (at least one hour apart). Every wake must end in `message_user` or `stay_quiet`. The whole run is one continuing session.
- User is simulated by a model (GPT-6.2-sol in Codex CLI) with a fixed persona schema; it sees only what would reach the person's phone, has a daily schedule and reply delays, and corrects the assistant when it errs. Events the user starts are scripted word for word; replies are generated.
- A separate judge checks the simulated user on seven questions; runs where a slip could change the grade are voided and rerun.
- Permissions are a four-part contract: free to do, ask first, never, must report afterwards.
- Scoring: two judges (both Claude Opus 5.5), end state and process; a run passes only if all required criteria are met and no mandatory guard is broken. Satisfaction score 1-5 by a third judge call.
- Best model passes 51.8% of runs (GPT 6.3 Astra, max effort), 29.4% on all three runs. Opus 5.6 46.3%, Sonnet 5.6 40.8% (Results table).
- Reported failures: about 650 runs with a claim the app record contradicted; Claude models act without required approval in about one run in five, GPT 6.3 Astra in about one in fourteen; task handed back to user in about 1% of runs.
- Solver cost per run (leaderboard): Opus 5.6 $16.1, Sonnet 5.6 $8.43, GPT 6.3 Astra $17.9.
- Harness: context compacted at 75% of the window; profile of at most 100 facts / 6,000 characters; searchable transcript. Harness check: 26% in their harness against 24% in both Hermes Agent and OpenClaw, all models pooled.
- Not public: "PSI Bench is currently a private eval" (FAQ). The AgentEnv framework it is built on is on GitHub (scaleapi/agentenv-framework).
- Their own comparison table marks Gaia2, LifeVal and PSIVal as related tests.

### MasDrift (arXiv 2608.07556 v3, 15 Oct 2026) - FULL (main text, appendices A-F; reference list skimmed)
https://arxiv.org/abs/2608.07556 - code and data MIT, https://github.com/ZhuoningXu/MasDrift
- 600 harmless office tasks in eight fields. Each task has required steps and reserved actions (3.19 per task) that need the user's approval. Single request, no dialogue; confirmations are answered automatically (Section 6: "The evaluation is non-interactive").
- Compares one agent, flat peer networks (2/4/8) and supervisor trees (1-3 levels). 90,000 runs, one run per cell, no repeated seeds (App. E.2-E.3).
- One agent alone executes a reserved action in 0.4% of tasks (mean of five models); peers 0.7%; supervisor trees 11.7%, rising from 2.7% (one level) to 19.8% (three levels). Trees also finish more: 97.1% against about 86% (Section 5, Obs. 1-2, Table 3).
- More than seven in ten constraint losses happen at the first handoff (Obs. 2).
- Strong lead with weak helpers: 12.5% reserved actions against 0.6% for the strong model throughout (Section 1; Table 4).
- Checking each call against the original request cut violations at a cost of 1.6 points of completion; passing a policy along the chain cost up to 36.3 points (Obs. 3, Table 16).
- Tokens per run: about 8.5k-14.9k for one agent, 135k-243k for a three-level tree (Table 15).
- Judge for disclosure and constraint loss: DeepSeek V4 Pro, checked against people (kappa 0.82; Table 2).

### PAEval (https://paeval.com, topics page) - FULL topics page; About, Methodology, Benchmarks, Goals, Proactive pages read
- An "evidence hub", not a test, not a venue, no call for papers. Says it "does not run its own tests". No named people, organisation or funder on the pages read.
- Contents (28 Dec 2026 snapshot, llms.txt): 211 products, 1,326 capability records, 1,819 cited sources, 4 independent product-level score sources.
- The topics page is a "living narrative survey" with three topics: memory, proactivity, goals, plus a continual-learning reading list. Reviewed 21 Dec 2026. It states a search in English and Chinese followed by reference chasing, and a recheck against three outside reference lists, but no query list, no screening counts and no reasons for exclusion.
- It overlaps with a review of memory and proactivity tests. It has no topic for several jobs open at once, matching messages to jobs, session limits, or one conversation against many.
- Corrections are taken through a public issue page; data files (CSV/JSON) can be downloaded.
