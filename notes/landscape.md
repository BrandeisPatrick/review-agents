# Landscape of tests relevant to personal agents (working notes)

Status: done, 28 December 2026 (UTC). How each item was read is marked FULL / SECTIONS / ABSTRACT / SUMMARY PAGE.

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

## 1d. PSIVal (Meta, 11 December 2026) (read: FULL page; no paper found)
- https://research.meta.ai/blog/psival . 37 scenarios lasting one to three simulated months; one goal per scenario ("multi-goal scenarios" is listed as an open problem); event clock that moves with the agent's inference time and skips quiet periods; many simulated people with their own channels.
- One utility score joins task completion, attention cost, compute cost and hard trust limits; an agentic grader sees the whole world. Best model 27.6% average, 5.4% in all five runs; $0.25 to $23 per run; up to 38 context compactions.
- Also tests a compute cap: weekly budgets of $5, $10 or $25, with the agent offline until the reset when the budget is gone. This is the nearest thing found to a usage cap in a personal-agent test, but it is one agent pacing itself, not one that shares slots among sessions.
- Private ("strictly held out").

## 1e. Other tests close to several open jobs
- AsyncTool, https://arxiv.org/abs/2605.27995 (v3, 31 Aug 2026; SECTIONS): several tool-use tasks given at once, with simulated tool delay; the agent should use waiting time for the other task. No person after the first message.
- ORGWorld, https://arxiv.org/abs/2612.04464 (2 Dec 2026; SECTIONS): 56 simulated nine-hour workdays with 15 scripted colleagues. In a 10-environment ablation the pass rate on incoming requests was 42.2% alone and 30.6% when a second, coordination track was also active; coordination itself did not change (48.9% against 48.3%) (Table 6).
- ChainWorld, https://arxiv.org/abs/2606.21654 (v2, 19 Aug 2026; SECTIONS): 347 chains of 2 to 4 desktop tasks, all in one prompt or shown one at a time; best chain completion 31%. Its comparison with single tasks is "not a subset matched comparison".
- OptionWorld, https://arxiv.org/abs/2610.28491 (v1, 20 Oct 2026; SECTIONS 1, 3, App. B-C): eight 60-day simulated lives with 24 hidden matters each (192 in all), so many matters are open at the same time. All share small daily limits: four sources read, one contact, one confirmation request, one outside commitment per day (Table 6). Six systems, three runs; best success 61.6%, the others 23.6% to 48.3% (Table 2). Key facts were still in the model's last input in 35.5% of failed cases. There is no conversation (a fresh window each day), no version with each matter alone, and no cap on sessions. Code MIT, data CC BY 4.0. It is the nearest test found of sharing a small allowance across many open personal matters.
- mu-Bench, https://arxiv.org/abs/2611.34920 (v1, 25 Nov 2026; abstract, Sections 1-2): 800 voice cases with several simulated people in one shared channel. It scores "Attribution" (whose request a turn belongs to) and "Threading" (keeping, updating and resuming open requests) apart from task success. This is the closest score found to matching a message to its job, but for several people speaking, not one person with several jobs.
- ATOD, https://aclanthology.org/2026.aacl-long.109/ (AACL-IJCNLP 2026; ABSTRACT): 1,000 synthetic dialogues with several goals open at once, dependencies and goal status. It scores tracking of goals in finished dialogues, not work done by an agent.

## 2. The table

`landscape.csv` has 85 tests, one row each. Column meanings:

- `how_read`: FULL; SECTIONS; ABSTRACT; or ABSTRACT + KEYWORDS (abstract, then the passages of the full text found by keyword search). "Second reader" means that another note in this folder holds the full reading.
- `most_jobs_open_at_once`: jobs that are unfinished at the same time, not jobs done one after another.
- `one_continuing_chat`: yes when one run stays in one session that receives more messages; no for a single request or for separate sessions.
- `person_follows_up_or_corrects`: scripted means fixed messages; reactive means a model answers what the agent did. Simulated colleagues are not counted as the person.
- "not checked" means that nobody looked. "none found" means that a keyword search of the full text found nothing, which is weaker than reading it.

## 3. What the table shows

### Counts for each column

| Column | Count of rows (sum 85) |
|---|---|
| most jobs open at once | one 56; two or more 22; no jobs (memory questions) 7 |
| one continuing chat | no 41; yes 40; not checked 4 |
| person follows up or corrects | none 39; reactive 24; scripted 21; not checked 1 |
| same jobs also run alone | n/a 54; no 18; yes 6; partial 4; not checked 3 |
| person's messages counted | n/a 37; none found 32; not checked 7; no 5; yes 4 |
| forgetting measured | none found 37; used in work 16; none 15; recall quiz 9; not checked 8 |
| session or usage cap | none found 61; no 15; not checked 5; yes 2; partial 2 |
| checker | code 32; AI judge 20; both 20; not checked 12; people 1 |
| AI judge checked against people | n/a 31; yes 24; none found 15; not checked 14; no 1 |
| licence of code | MIT 29; not checked 27; Apache-2.0 17; no licence file 4; CC BY-NC 4.0 2; private 1; framework only: Apache-2.0 1; custom, bars Anthropic 1; none stated 1; planned release 1; Apple licence 1 |
| licence of data | not checked 50; MIT 12; Apache-2.0 4; CC BY 4.0 4; CC BY-NC 4.0 3; private 2; custom, bars Anthropic 1; none stated 1; CC BY-SA in paper, CC BY 4.0 on data card 1; MIT default pool 1; none stated on the data card 1; CC BY 1; source tests keep their own 1; planned release 1; Apple licence 1; no licence file 1 |
| first public date | 2026 61; 2024 15; 2025 9 |
| how read | ABSTRACT + KEYWORDS 62; SECTIONS 11; ABSTRACT 5; FULL 5; FULL PAGE 2 |

Of the 40 tests that use an AI judge, 22 report a check against people.

### Tests with two or more jobs open

22 of 85 rows. Of these, 14 keep one continuing chat, 9 have a person who follows up, and 4 also run the same jobs alone (4 more do so in part). 5 rows have all three: Beyond Prompts (LTM benchmark), MURMUR (Cross-User Poisoning), Switch-SWE, Joi-Bench-Task, Context as a Resource (ClonAct sets). Each differs from one person with many real jobs of mixed kinds:

- Beyond Prompts uses memory quizzes, not jobs.
- MURMUR has several people with one task each.
- Joi-Bench-Task uses short spoken requests, and its baseline is the same scenario without the change.
- Switch-SWE has coding jobs only, with fixed messages and no changed requirement.
- The ClonAct sets run the jobs alone for ten coding pairs only.

### Ten abilities

"Often" is more than ten rows, "seldom" is one to ten rows, "never" is no row. The tests named are those where the ability was seen; a test read by keyword may hold more.

| Ability | How often | Where |
|---|---|---|
| Several jobs open at once | often (22), but 5 with chat, person and alone runs together | see above |
| Matching a message to its job | seldom | mu-Bench scores it, for several speakers. MURMUR and ClonAct need it but do not score it apart. No row scores it for one person with several jobs |
| Corrections and changes of mind | often as follow-ups (45 rows have a person who writes again); a changed wish is the subject in fewer | InterruptBench, SWE-Together, UserSWE, EvoCode-Bench, SovereignPA-Bench, DuplexGUI, Joi-Bench-Task, ClonAct |
| Forgetting across jobs | seldom | quizzes in Beyond Prompts; resuming a paused task in DuplexGUI. Forgetting inside one job is common (16 rows use it in work, 9 ask questions) |
| Promises kept | seldom | PM-Bench, TriggerBench, Empty Commitments, PSI Bench |
| Reporting in time | seldom | PSI Bench (some acts must be reported afterwards), Joi-Bench-Task (what was already told) |
| Asking before acting | seldom | MasDrift, SovereignPA-Bench, DelegationBench, PSI Bench, PSIVal |
| Session caps and scheduling | never for a cap on sessions; seldom for a cap on use | PSIVal (weekly money), OptionWorld (daily actions); in part AOS-Bench and Proactivity-Gym |
| Overnight work | never found as a score | - |
| Handoffs | seldom | HSC-Bench; helpers in Async-RBench; other people's agents in ConVerse, WeClawArena, CalBench |

Pointers: AOS-Bench, CorpGen, Switch-SWE, ClonAct, MURMUR and No Reset are described in `closest_work.md`; memory tests in `forgetting.md`; simulated people and judges in `simulated_people_and_judges.md`.

## 4. Other reviews of the same field

- PAEval, https://paeval.com (topics, methodology and benchmarks pages read): a living survey on memory, proactivity and goals. It gives no search counts, and has no topic for several jobs at once.
- Always-On Personal Intelligence, https://always-on-intelligence.github.io/ (page read): a roadmap that lists 340 works.
- Survey on Evaluation of LLM-based Agents, https://arxiv.org/abs/2503.16416 (ABSTRACT).
- Toward Personalized LLM-Powered Agents, https://arxiv.org/abs/2602.22680 (ABSTRACT).
- Work Agents, https://arxiv.org/abs/2610.35845 (ABSTRACT).
- Two reviews in a Springer journal, https://doi.org/10.1007/s10462-026-11678-4 and https://doi.org/10.1007/s10462-026-11571-0 (seen in search results only; not opened).
- https://personalagentbench.com/benchmarks (page read): a buyer's guide that lists tests of products by name.

## 5. Search method

One reader, 28 December 2026, 01:39 to 02:04 UTC. This is a scoping search in PRISMA style, not a full systematic review.

| Step | Count |
|---|---|
| arXiv API queries (submitted 1 Jan 2023 to 31 Dec 2026, by relevance, first 100 hits each) | 96 |
| Records returned, with repeats | 3200 |
| Unique records | 2533 |
| Web searches | 24 |
| arXiv papers examined one by one (from the queries, web search, PAEval's list and reference lists) | 130 |
| Tabulated: from arXiv | 81 |
| Tabulated: from other pages (PSI Bench, PSIVal, PersonalAgentEval, ATOD) | 4 |
| Tabulated in all | 85 |
| Examined but not tabulated | 49 |

Screening: titles and abstracts were filtered by keywords, and the titles that passed were read. Two filters were used on the records available at that time (before the last queries had finished): personal, assistant or long-running agents from 1 September 2026 (209 records), and several jobs, queues or budgets from 1 June 2025 (285 records).

Kept: a test with a task set and a score that touches at least one of the ten abilities, or a base test of coding, office, email, app or computer work. Left out: surveys, schedulers and methods without a test, training environments, and tests that repeat an ability already covered by several rows. The last reason is a judgement, so the table is a sample and its counts are not shares of the whole field.

Limits: one screener and no second check; only the first 100 hits of each query; no systematic search of ACL Anthology, OpenReview or Semantic Scholar; private tests of companies are missing unless they have a public page.

### Not verified

- 62 rows rest on the abstract and keyword passages, 5 on the abstract only.
- Licence of data is "not checked" for 50 rows, licence of code for 27. Check both before any reuse.
- Exact numbers of jobs open at once are missing where the cell says "number not checked".

### Examined, not tabulated

- WebArena: A Realistic Web Environment for Building Autonomous Agents (https://arxiv.org/abs/2307.13854, 2023-07-25)
- GAIA: a benchmark for General AI Assistants (https://arxiv.org/abs/2311.12983, 2023-11-21)
- AssistantBench: Can Web Agents Solve Realistic and Time-Consuming Tasks? (https://arxiv.org/abs/2407.15711, 2024-07-22)
- Proactive Agent: Shifting LLM Agents from Reactive Responses to Active Assistance (https://arxiv.org/abs/2410.12361, 2024-10-16)
- Vending-Bench: A Benchmark for Long-Term Coherence of Autonomous Agents (https://arxiv.org/abs/2502.15840, 2025-02-20)
- Survey on Evaluation of LLM-based Agents (https://arxiv.org/abs/2503.16416, 2025-03-20)
- Know Me, Respond to Me: Benchmarking LLMs for Dynamic User Profiling and Personalized Responses at Scale (https://arxiv.org/abs/2504.14225, 2025-04-19)
- $C^3$-Bench: The Things Real Disturbing LLM based Agent in Multi-Tasking (https://arxiv.org/abs/2505.18746, 2025-05-24)
- PersonaLens: A Benchmark for Personalization Evaluation in Conversational AI Assistants (https://arxiv.org/abs/2506.09902, 2025-06-11)
- ARE: Scaling Up Agent Environments and Evaluations (https://arxiv.org/abs/2509.17158, 2025-09-21)
- C-World: A Computer Use Agent Environment Creator (https://arxiv.org/abs/2601.06328, 2026-01-09)
- ProAgentBench: Evaluating LLM Agents for Proactive Assistance with Real-World Data (https://arxiv.org/abs/2602.04482, 2026-02-04)
- ProactiveMobile: A Comprehensive Benchmark for Boosting Proactive Intelligence on Mobile Devices (https://arxiv.org/abs/2602.21858, 2026-02-25)
- Toward Personalized LLM-Powered Agents: Foundations, Evaluation, and Future Directions (https://arxiv.org/abs/2602.22680, 2026-02-26)
- HiveMind: OS-Inspired Scheduling for Concurrent LLM Agent Workloads (https://arxiv.org/abs/2604.17111, 2026-04-18)
- LongMemEval-V2: Evaluating Long-Term Agent Memory Toward Experienced Colleagues (https://arxiv.org/abs/2605.12493, 2026-05-12)
- ContextEcho: A Benchmark for Persona Drift in Long Agentic-Coding Sessions (https://arxiv.org/abs/2605.24279, 2026-05-22)
- Ask Now, Use Later: Benchmarking the Proactivity Gap in Long-Lived LLM Agents (https://arxiv.org/abs/2605.28108, 2026-05-27)
- LongDS-Bench: On the Failure of Long-Horizon Agentic Data Analysis (https://arxiv.org/abs/2605.30434, 2026-05-28)
- Beyond Compaction: Structured Context Eviction for Long-Horizon Agents (https://arxiv.org/abs/2606.11213, 2026-05-01)
- SovereignNegotiation-Bench: Evaluating User-Owned Personal Agents In Delegated Bargaining Under Privacy, Consent, Evidence, And Institutional Pressure (https://arxiv.org/abs/2607.02814, 2026-07-02)
- LLMs Get Lost in Evolving User Intent (https://arxiv.org/abs/2607.20734, 2026-07-22)
- Toward User-Conditioned Evaluation of Personal LLM Agents under Temporal Interventions (https://arxiv.org/abs/2607.21635, 2026-07-20)
- Beyond Sequential Interaction: Benchmarking Parallel Execution and Coordination for GUI Agents (https://arxiv.org/abs/2607.22689, 2026-07-17)
- MerchantBench: Benchmarking LLM Agents for Long-Term Coherence in E-Commerce Operations (https://arxiv.org/abs/2607.28956, 2026-07-31)
- PAST-Bench: Benchmarking the Foundations of Recursive Self-Improvement in Personal Agents (https://arxiv.org/abs/2608.04003, 2026-08-04)
- PersonaMem-v3: Toward Omni-Platform Personal Intelligence for Holistic User Understanding, Recommendation, and Agentic Tasks (https://arxiv.org/abs/2608.21381, 2026-07-16)
- The Unreliable Progress Bar: Can LLM Agents Reliably Report Task Progress Throughout Execution? (https://arxiv.org/abs/2609.08589, 2026-09-08)
- Do Not Restart: Residual Completion for Stateful Agent Handoffs (https://arxiv.org/abs/2609.13800, 2026-09-12)
- SCLATE: a Substrate for Continual-Learning Agent Training and Evaluation (https://arxiv.org/abs/2609.32391, 2026-09-26)
- OverAct: Measuring and Mitigating Proactive Over-Authorization in LLM Tool-Calling Agents (https://arxiv.org/abs/2610.01508, 2026-10-01)
- SWE-Journey: Towards More Realistic Evaluation of Coding Assistants through Long-Horizon, Multi-Turn Interaction (https://arxiv.org/abs/2610.11559, 2026-10-08)
- Proactive Agentic Orchestration (https://arxiv.org/abs/2610.13485, 2026-10-09)
- When Should AI Chime In? Benchmarking Timely Contribution of Proactive Agents in Multi-Party Chat (https://arxiv.org/abs/2610.25896, 2026-10-19)
- SWE-DIVE: Multi-Turn Coding Agent Evaluation with Dynamic User Simulation (https://arxiv.org/abs/2610.30047, 2026-10-21)
- Why Bother Me Again? Benchmarking Personal Agent Memory for Interaction Preferences (https://arxiv.org/abs/2610.30485, 2026-10-21)
- Work Agents: Systems, Capabilities, and Optimization (https://arxiv.org/abs/2610.35845, 2026-10-26)
- AutoVend: Benchmarking LLM Agents on Long-Horizon Autonomous Vending Operations (https://arxiv.org/abs/2610.36980, 2026-10-27)
- HALO: Human-Grounded Granular Evaluation of Proactive Agents (https://arxiv.org/abs/2610.39086, 2026-10-29)
- Unfinished-Bench: Measuring Rule Violations by Persistent Agents in Realistic Work Environments (https://arxiv.org/abs/2611.17460, 2026-11-12)
- SWE-WhatIf: Simulating Real Users of Coding Agents from Recorded Session (https://arxiv.org/abs/2611.21095, 2026-11-16)
- EvoLink-Bench: A Benchmark for Evaluating Self-Evolving Agents in Long-Horizon Interdependent Task Streams (https://arxiv.org/abs/2611.34400, 2026-11-25)
- Wait... what was I doing? How Context Compaction Methods Shape a Coding Agent's Task Continuity (https://arxiv.org/abs/2611.38421, 2026-11-28)
- You Don't Need Long Context, You Need the Record (https://arxiv.org/abs/2611.39334, 2026-11-29)
- Planning Ahead Under Rate Limits: Rolling-Horizon CP-SAT Scheduling for Heterogeneous LLM Agent Fleets (https://arxiv.org/abs/2611.40366, 2026-11-30)
- HandsOffBench: Can Agents Autonomously Complete Everyday Projects from Start to Finish? (https://arxiv.org/abs/2612.01122, 2026-12-01)
- $ρ$-bench: Evaluating Goal-Directed Initiative in Role-Based Agents (https://arxiv.org/abs/2612.03181, 2026-12-02)
- What Survives Preregistered Testing in Multi-Agent Handoffs? (https://arxiv.org/abs/2612.04274, 2026-12-02)
- DejaVuBench: Do Agents Learn from Experience over Ultra-Long Horizons? (https://arxiv.org/abs/2612.10884, 2026-12-07)

### arXiv queries (time in UTC, total hits, records taken)

- 2026-12-28T01:40 | `abs:"personal agent" AND abs:benchmark` | 60 | 60
- 2026-12-28T01:40 | `abs:"personal agents" AND abs:benchmark` | 60 | 60
- 2026-12-28T01:40 | `abs:"personal assistant" AND abs:benchmark AND abs:agent` | 61 | 61
- 2026-12-28T01:40 | `abs:"always-on" AND abs:agent AND abs:benchmark` | 190 | 100
- 2026-12-28T01:40 | `abs:"OpenClaw" AND abs:benchmark` | 95 | 95
- 2026-12-28T01:41 | `abs:"proactive" AND abs:agent AND abs:benchmark` | 297 | 100
- 2026-12-28T01:41 | `abs:"multi-session" AND abs:agent AND abs:benchmark` | 66 | 66
- 2026-12-28T01:41 | `abs:"long-term memory" AND abs:agent AND abs:benchmark` | 212 | 100
- 2026-12-28T01:41 | `abs:"asynchronous" AND abs:agent AND abs:benchmark` | 169 | 100
- 2026-12-28T01:41 | `abs:"interruption" AND abs:agent AND abs:benchmark` | 87 | 87
- 2026-12-28T01:41 | `abs:"concurrent" AND abs:tasks AND abs:"LLM agents" AND abs:benchmark` | 12 | 12
- 2026-12-28T01:41 | `abs:"multiple tasks" AND abs:interleaved AND abs:LLM` | 3 | 3
- 2026-12-28T01:41 | `abs:"multitasking" AND abs:LLM AND abs:agent` | 15 | 15
- 2026-12-28T01:41 | `abs:"parallel tasks" AND abs:agent AND abs:benchmark` | 4 | 4
- 2026-12-28T01:41 | `abs:"task switching" AND abs:"language models"` | 13 | 13
- 2026-12-28T01:41 | `abs:"simulated user" AND abs:agent AND abs:benchmark` | 64 | 64
- 2026-12-28T01:42 | `abs:"user simulator" AND abs:agent AND abs:benchmark` | 80 | 80
- 2026-12-28T01:42 | `abs:"changing requirements" AND abs:agent` | 26 | 26
- 2026-12-28T01:43 | `abs:"user corrections" AND abs:agent` | 12 | 12
- 2026-12-28T01:43 | `abs:"goal shift" AND abs:agent AND abs:benchmark` | 2 | 2
- 2026-12-28T01:43 | `abs:"office" AND abs:agent AND abs:benchmark AND abs:tasks` | 46 | 46
- 2026-12-28T01:44 | `abs:"digital worker" AND abs:benchmark` | 3 | 3
- 2026-12-28T01:44 | `abs:"computer use" AND abs:benchmark AND abs:agent` | 243 | 100
- 2026-12-28T01:44 | `abs:"mobile" AND abs:"GUI agent" AND abs:benchmark` | 124 | 100
- 2026-12-28T01:44 | `abs:"email" AND abs:agent AND abs:benchmark AND abs:LLM` | 35 | 35
- 2026-12-28T01:44 | `abs:"calendar" AND abs:agent AND abs:benchmark` | 43 | 43
- 2026-12-28T01:44 | `abs:"personalization" AND abs:agent AND abs:benchmark` | 722 | 100
- 2026-12-28T01:45 | `abs:"authorization" AND abs:"LLM agents" AND abs:benchmark` | 119 | 100
- 2026-12-28T01:45 | `abs:"unauthorized" AND abs:agent AND abs:benchmark` | 87 | 87
- 2026-12-28T01:45 | `abs:"ask for clarification" AND abs:agent AND abs:benchmark` | 11 | 11
- 2026-12-28T01:45 | `abs:"privacy" AND abs:"personal" AND abs:agent AND abs:benchmark` | 78 | 78
- 2026-12-28T01:47 | `abs:"notification" AND abs:agent AND abs:LLM` | 14 | 14
- 2026-12-28T01:47 | `abs:"agent-to-agent" AND abs:benchmark` | 239 | 100
- 2026-12-28T01:47 | `abs:"A2A" AND abs:benchmark` | 47 | 47
- 2026-12-28T01:47 | `abs:"prospective memory" AND abs:LLM` | 7 | 7
- 2026-12-28T01:47 | `abs:"commitments" AND abs:"LLM agents"` | 194 | 100
- 2026-12-28T01:47 | `abs:"scheduling" AND abs:"agent sessions"` | 9 | 9
- 2026-12-28T01:47 | `abs:"handoff" AND abs:agent AND abs:benchmark` | 68 | 68
- 2026-12-28T01:48 | `abs:"long-horizon" AND abs:agent AND abs:benchmark AND abs:"days"` | 38 | 38
- 2026-12-28T01:48 | `abs:"context compaction" AND abs:agent` | 50 | 50
- 2026-12-28T01:48 | `abs:"long-running" AND abs:agents AND abs:benchmark` | 69 | 69
- 2026-12-28T01:48 | `abs:"workspace" AND abs:agent AND abs:benchmark AND abs:"productivity"` | 19 | 19
- 2026-12-28T01:48 | `abs:"tool" AND abs:"multi-turn" AND abs:user AND abs:benchmark AND abs:agent` | 93 | 93
- 2026-12-28T01:48 | `abs:"life" AND abs:assistant AND abs:benchmark AND abs:"long-horizon"` | 5 | 5
- 2026-12-28T01:51 | `abs:"survey" AND abs:"personal agents" AND abs:evaluation` | 3 | 3
- 2026-12-28T01:51 | `ti:survey AND abs:"LLM agents" AND abs:evaluation AND abs:benchmarks` | 8 | 8
- 2026-12-28T01:51 | `ti:survey AND abs:"personal assistant"` | 3 | 3
- 2026-12-28T01:51 | `ti:survey AND abs:"proactive" AND abs:agents` | 11 | 11
- 2026-12-28T01:51 | `ti:survey AND abs:"memory" AND abs:"LLM agents" AND abs:benchmark` | 5 | 5
- 2026-12-28T01:51 | `abs:"context switching" AND abs:LLM AND abs:conversation` | 5 | 5
- 2026-12-28T01:51 | `abs:"interleaved" AND abs:conversation AND abs:tasks AND abs:LLM` | 17 | 17
- 2026-12-28T01:51 | `abs:"multiple goals" AND abs:dialogue AND abs:benchmark` | 0 | 0
- 2026-12-28T01:51 | `abs:"concurrent goals"` | 2 | 2
- 2026-12-28T01:51 | `abs:"concurrent requests" AND abs:agent AND abs:benchmark` | 3 | 3
- 2026-12-28T01:52 | `abs:"tasks arrive" AND abs:agent` | 32 | 32
- 2026-12-28T01:52 | `abs:"cross-task" AND abs:interference AND abs:agent` | 10 | 10
- 2026-12-28T01:52 | `abs:"context pollution" AND abs:agent` | 13 | 13
- 2026-12-28T01:53 | `abs:"queue" AND abs:"LLM agent" AND abs:tasks AND abs:benchmark` | 3 | 3
- 2026-12-28T01:53 | `abs:"multi-task" AND abs:"single session" AND abs:agent` | 0 | 0
- 2026-12-28T01:53 | `abs:"attention management" AND abs:agent` | 2 | 2
- 2026-12-28T01:53 | `abs:"human attention" AND abs:"coding agents"` | 2 | 2
- 2026-12-28T01:53 | `abs:"parallel" AND abs:"coding agents" AND abs:sessions` | 12 | 12
- 2026-12-28T01:53 | `abs:"orchestrat" AND abs:"long-running" AND abs:"sessions"` | 0 | 0
- 2026-12-28T01:54 | `abs:"deadline" AND abs:"LLM agent" AND abs:benchmark` | 9 | 9
- 2026-12-28T01:54 | `abs:"mid-task" AND abs:user AND abs:agent AND abs:benchmark` | 6 | 6
- 2026-12-28T01:54 | `abs:"interruptible" AND abs:agent` | 289 | 100
- 2026-12-28T01:56 | `abs:"follow-up" AND abs:"multi-turn" AND abs:agent AND abs:benchmark AND abs:state` | 4 | 4
- 2026-12-28T01:56 | `abs:"underspecified" AND abs:agent AND abs:benchmark` | 102 | 100
- 2026-12-28T01:56 | `abs:"false completion"` | 14 | 14
- 2026-12-28T01:56 | `abs:"status report" AND abs:agent` | 3 | 3
- 2026-12-28T01:57 | `abs:"honest reporting" AND abs:agent` | 4 | 4
- 2026-12-28T01:57 | `abs:"wake" AND abs:"personal" AND abs:agent` | 7 | 7
- 2026-12-28T01:57 | `abs:"simulated days" AND abs:agent` | 14 | 14
- 2026-12-28T01:57 | `abs:"persistent" AND abs:"assistant" AND abs:benchmark AND abs:"weeks"` | 2 | 2
- 2026-12-28T01:57 | `abs:"multi-party" AND abs:agent AND abs:benchmark` | 38 | 38
- 2026-12-28T01:57 | `abs:"delegation" AND abs:"personal" AND abs:agent AND abs:benchmark` | 19 | 19
- 2026-12-28T01:57 | `abs:"cross-app" AND abs:agent AND abs:benchmark` | 8 | 8
- 2026-12-28T01:58 | `abs:"daily life" AND abs:agent AND abs:benchmark AND abs:tool` | 4 | 4
- 2026-12-28T01:58 | `abs:"workplace" AND abs:agent AND abs:benchmark` | 38 | 38
- 2026-12-28T01:58 | `abs:"professional tasks" AND abs:benchmark AND abs:agent` | 14 | 14
- 2026-12-28T01:58 | `abs:"stateful" AND abs:agent AND abs:benchmark AND abs:services` | 177 | 100
- 2026-12-28T01:58 | `abs:"instruction" AND abs:"forgetting" AND abs:"long" AND abs:agent AND abs:constraints` | 0 | 0
- 2026-12-28T01:58 | `abs:"smart home" AND abs:LLM AND abs:benchmark` | 19 | 19
- 2026-12-28T01:58 | `abs:"group chat" AND abs:agent AND abs:benchmark` | 10 | 10
- 2026-12-28T01:58 | `abs:"interleaved" AND abs:"conversational" AND abs:memory` | 21 | 21
- 2026-12-28T01:58 | `abs:"multiple tasks" AND abs:"one conversation" AND abs:agent` | 0 | 0
- 2026-12-28T01:58 | `abs:"unfinished tasks" AND abs:agent` | 7 | 7
- 2026-12-28T01:58 | `abs:"topic" AND abs:"interleaved" AND abs:LLM AND abs:dialogue` | 3 | 3
- 2026-12-28T01:59 | `abs:"task switching" AND abs:agents AND abs:LLM` | 4 | 4
- 2026-12-28T01:59 | `abs:"open loops" AND abs:assistant` | 20 | 20
- 2026-12-28T01:59 | `abs:"commitments" AND abs:"LLM agents" AND abs:benchmark` | 80 | 80
- 2026-12-28T01:59 | `abs:"single conversation" AND abs:"multiple" AND abs:agents AND abs:tasks` | 0 | 0
- 2026-12-28T01:59 | `abs:"message" AND abs:"routing" AND abs:"tasks" AND abs:assistant AND abs:benchmark` | 1 | 1
- 2026-12-28T01:59 | `abs:"fresh session" AND abs:agent` | 15 | 15
- 2026-12-28T01:59 | `abs:"overnight" AND abs:agent` | 12 | 12
- 2026-12-28T02:03 | `abs:"triage" AND abs:"LLM agent" AND abs:benchmark` | 11 | 11

### Web searches (time in UTC)

- 2026-12-28T01:42 | benchmark LLM agent multiple concurrent user tasks one conversation interleaved jobs personal assistant 2026 arXiv
- 2026-12-28T01:42 | benchmark personal agent manages many threads at once task switching cross-task interference single session vs separate sessions LLM
- 2026-12-28T01:42 | benchmark agent orchestrator managing multiple agent sessions concurrency limit scheduling overnight human attention evaluation 2026
- 2026-12-28T01:42 | "concurrent" OR "simultaneous" user requests benchmark for always-on personal assistant agents OpenClaw multi-task workload arXiv late 2026
- 2026-12-28T01:42 | evaluating assistant that juggles several long-running tasks at once, new requests arrive while others are open, multi-turn simulated user, cross-task contamination benchmark
- 2026-12-28T01:42 | benchmark message routing to correct task thread LLM assistant topic entanglement multiple threads dialogue disentanglement agent 2026
- 2026-12-28T01:42 | benchmark agent promises commitments follow-through overdue report back prospective memory LLM agent 2026 arXiv
- 2026-12-28T01:42 | benchmark AI assistant "ask before acting" approval permission personal agent email calendar purchases 2026 benchmark unauthorized actions simulated user
- 2026-12-28T01:42 | benchmark LLM agent handoff notes resume work after context reset session handoff information loss evaluation 2026
- 2026-12-28T01:42 | agent-to-agent A2A benchmark personal agents negotiate schedule meeting on behalf of different users privacy 2026
- 2026-12-28T01:42 | persistent agent task sequence one context vs reset per task benchmark accumulated context degrades performance "No Reset" agents
- 2026-12-28T01:42 | office worker day-in-the-life benchmark AI agent inbox interruptions multiple tasks priorities deadlines simulated workday 2026
- 2026-12-28T01:42 | email agent benchmark 2026 inbox management LLM tasks simulated mailbox
- 2026-12-28T01:42 | multi-turn coding agent benchmark simulated user follow-up corrections changing requirements sessions 2026
- 2026-12-28T01:43 | Vending-Bench successor long-running agent benchmark months simulated business scheduling many projects at once 2026
- 2026-12-28T01:43 | OSWorld 2.0 OR "OSWorld-Verified" successor computer use benchmark long-horizon user history 2026 tasks human baseline
- 2026-12-28T01:43 | multi-session user returns with corrections "changes mind" assistant agent benchmark state-tracking personal tasks tau-bench family tau3 2026
- 2026-12-28T01:44 | benchmark agent decides which sessions to run under concurrency cap slots scheduler LLM manager many coding agents simulated clock evaluation arXiv 2026
- 2026-12-28T01:44 | benchmark overnight unattended agent work while user asleep morning report personal agent evaluation "overnight" LLM agents 2026
- 2026-12-28T01:44 | ChainWorld composing OSWorld tasks sequences multi-turn benchmark Siu 2026
- 2026-12-28T01:45 | systematic review benchmarks personal AI agents evaluation survey 2026 taxonomy proactive memory personal assistant benchmarks gap
- 2026-12-28T01:46 | arXiv benchmark coding agent long session many unrelated tasks same conversation vs new session accuracy drop context carryover 2026
- 2026-12-28T01:49 | benchmark LLM assistant several user requests in progress same chat thread, follow-up message refers to earlier task, route message to correct task, 2026 arXiv
- 2026-12-28T01:49 | benchmark LLM agent manages limited number of parallel coding agent sessions, queue, stuck sessions, simulated clock, scheduling evaluation 2026
