# Handling many sessions over time, under a cap, while the person is away

Reading notes, 28 December 2026. Facts from public sources only.

How each item was read:
- FULL MAIN = main text read from start to conclusion (appendices only where named).
- SECTIONS = only the named parts.
- EXCERPTS = passages found by searching the text.
- ABSTRACT = abstract, at most the start of the introduction.
- SUMMARY PAGE = a web page read through a page-summary tool.

"Own arithmetic" marks a number computed here from numbers in the source.

## 1. Managing several jobs or sessions at once

**AOS-Bench**, [arXiv 2610.33178v2](https://arxiv.org/abs/2610.33178). FULL MAIN, plus Appendices A to H in part.
- 10 tasks (150-minute limit) or 20 tasks (240-minute limit) arrive over time in one container with 4 CPUs and 8 GiB.
- Stream score minus score on each task alone (Table 2). 10 tasks: -1.8 (Claude Opus 5) to -25.1 points. 20 tasks: -13.0 to -22.7 points. Two of the five 10-task losses are not distinguishable from zero.
- Most of the 20-task loss is work never claimed, unfinished at the limit, or finished after a memory overrun. It is not mainly worse work on finished tasks (Section 3.2, Appendix D).
- Policies compared on one model only, GLM-5.3 (Table 3). Serial: 39.5 / 28.6 (10 / 20 tasks). The agent's own management: 53.9 / 44.4. Fixed two at a time: 56.6 / 42.8.
- Repeats differ a lot. One system finished 30, 6 and 30 of 30 tasks on identical repeats (Section 4.3, Appendix D).
- Stated limits (Section 5): no deadline, no value or priority, no dependency, and release is first in, first out, so ordering is not measured. There is no person and no cap on sessions.
- Statistics: bootstrap over workloads, not trials. The authors call five clusters a coarse check.

**JarvisBench**, [arXiv 2608.14870v1](https://arxiv.org/abs/2608.14870). FULL MAIN, Appendix A.
- An always-on layer sits between a person and worker agents. 45 task instances: 20 single-agent tasks, and 25 workstreams in 10 projects of two or three.
- Attention Efficiency = score gained, as a share of the full scale, per user turn requested.
- No cap on sessions, no simulated night, no unrelated jobs, no parking.

**When Should AI Agents Ask?**, [arXiv 2610.41129v1](https://arxiv.org/abs/2610.41129). FULL MAIN.
- Several agents share one person who is only sometimes available. The paper gives an exact dynamic program and a fast policy.
- The policy is on average 0.07% above the optimal cost on 864 synthetic portfolios of three or four tasks, and 18 to 31% cheaper than three simple asking rules (Table 1).
- With 48 tasks it saves 12.1% against a policy that ignores the queue for the person (Section 6.1.3).
- Model case study: four tasks, ten portfolios per setting, scripted person. The policy, not the language model, decides when to ask. Coordination pays when the person is rarely available and searching is costly: 11.2% mean saving, standard deviation 27.2% (Table 2).
- Conclusion: how often an agent asks is a poor measure of how well it uses attention. Agents should be able to keep working after asking, and to withdraw a question.
- Left open by the authors: people who check in for a session and answer several questions at once.

**ClawArena-Team**, [arXiv 2606.31174](https://arxiv.org/abs/2606.31174). ABSTRACT, EXCERPTS. 41 scenarios, 258 rounds, one leader model with a fixed pool of sub-agents, scored by execution without a model judge.

**Async-RBench**, [arXiv 2610.32429v1](https://arxiv.org/abs/2610.32429). SECTIONS 1 to 4.1. 200 tasks in which sub-agent results come late, stale, twice or not at all. Success 26.0% asynchronous, 29.7% batched.

**WorkflowArena**, [arXiv 2611.12856v1](https://arxiv.org/abs/2611.12856). SECTIONS 1 to 4.1. 145 tasks, a shared 4-hour budget, up to 16 workers at once.

**When Sub-Agents Work in Parallel**, [arXiv 2610.10263](https://arxiv.org/abs/2610.10263). ABSTRACT. 2,124 executions. Parallel runs used 1.41 to 3.31 times the tokens of sequential ones.

**CorpGen**, [arXiv 2602.14229](https://arxiv.org/abs/2602.14229). ABSTRACT, introduction. Completion falls from 16.7% to 8.7% as load rises from 25% to 100%.

**AutoBuddy-Bench**, [arXiv 2611.12393v1](https://arxiv.org/abs/2611.12393). SECTIONS 1 to 5.1 in part. 120 tasks, 17 models, end-to-end scores 0.23 to 0.70. The tasks of one day run in sequence.

**Trainee-Bench**, [arXiv 2601.08173v2](https://arxiv.org/abs/2601.08173). ABSTRACT, EXCERPTS. Streaming tasks with priorities and deadlines on a simulated workday. No cap on slots found.

**Benchmarking Long-Lived Agents over Weeks of Replayed Reality**, [NeurIPS 2026 workshop page](https://neurips.cc/virtual/2026/165603). SUMMARY PAGE. Six tasks on replayed streams over weeks of simulated time. The agent must decide when to wake and stay under a cost limit. Code-based scores such as accuracy and alert delay.

**AIOS** ([arXiv 2403.16971](https://arxiv.org/abs/2403.16971), search summary only) and **HiveMind** ([arXiv 2604.17111](https://arxiv.org/abs/2604.17111), ABSTRACT) schedule model or API calls with a program. They do not test an agent's own choice of which job to run.

Search result: no paper was found that combines (1) a language model choosing which of many unrelated jobs run under a cap on live sessions, (2) parking with handoff notes, (3) a person who is asleep, and (4) a simulated clock. This is a search result, not proof that none exists.

## 2. Language models as schedulers, simple rules, and upper bounds

**DynaSchedBench**, [arXiv 2605.27566v1](https://arxiv.org/abs/2605.27566). FULL MAIN.
- 70 factory-scheduling cases, ten models, 24 fixed rules. Mean gap to the best schedule seen: models 1.01 to 1.93%, best fixed rule 1.11%, median rule 1.94%, worst rule 51.52% (Table 5).
- The best model was not distinguishable from the best rule (Table 6).
- Giving the model full structural information did worse than a short summary (Table 4).

**SwarmZoo**, [arXiv 2612.36191v1](https://arxiv.org/abs/2612.36191). SECTIONS 1 to 4.2, Table 6, 5.8, 5.10 in part.
- Order environment, mean turnaround (Table 6): random 22.99, first come first served 22.98, shortest job first 20.08, rolling exact solver 19.54, solver with full knowledge 18.98.
- Shortest job first closes about 72% of the gap between first come first served and full knowledge (own arithmetic).
- The best rule depends on the goal: shortest job first ranks first of 23 online rules on turnaround and 13th on total length (Section 5.8).
- Three open-weight models used without training were worse than random (Section 5.10).

**Rolling-horizon CP-SAT**, [arXiv 2611.40366v1](https://arxiv.org/abs/2611.40366). SECTIONS 1 to 6 in part. Workflows of 15 to 40 tasks. Median solve time 20 ms; 85% of solves proven optimal. Policies are compared on the same random draws, with a bootstrap over workflows.

**Jadhav et al.**, [arXiv 2506.02025v2](https://arxiv.org/abs/2506.02025). ABSTRACT, conclusion. Language-model scheduler against first come first served, shortest job first and OR-Tools on 10 to 100 jobs. A code layer enforces the limits.

**PeakBench**, [arXiv 2608.24509v1](https://arxiv.org/abs/2608.24509). SECTIONS up to benchmark construction. Scores Scheduling Latency, Capacity Violation Area, and resource use counted only when the schedule is valid. Good planning did not imply safe scheduling.

**OrchBench**, [arXiv 2607.25656v1](https://arxiv.org/abs/2607.25656). SECTIONS abstract to start of results. A deterministic simulator replaces the workers. Across six models, r = 0.816 with real quality scores, at 1.3% of the tokens and 10.3% of the time. Simulated time and token scores did not predict real ones (r = -0.264 and -0.607, Table 2).

**OutfitterBench**, [arXiv 2611.17933v1](https://arxiv.org/abs/2611.17933). ABSTRACT, introduction. 200 simulated days. Several agents did worse than a simple rule; only the leader beat it consistently.

## 3. Simulated clocks

**YC-Bench**, [arXiv 2604.01212v1](https://arxiv.org/abs/2604.01212). FULL MAIN, Appendices A to F.
- One simulated year. The agent calls `sim resume` to jump to the next event; the clock is forced on after five idle turns.
- 20-turn context window plus a notes file. 12 models, three seeds, greedy rule as baseline. Only three models stayed above the starting capital.
- One model wrote the right rule ("one task at a time") and then broke it at once, averaging 7.2 active tasks (Section 5, Table 3).
- Mean cost per run: $0.41 to $86.07 (Table 4).

**Gaia2**, [arXiv 2602.11964](https://arxiv.org/abs/2602.11964). EXCERPTS. The world runs on while the model thinks. Making thinking time free ("instant" mode) raised the Time scores of every model, for example 8.1% to 26.7% for Sonnet and 0.0% to 34.4% for GPT-5 (high).

**SCLATE**, [arXiv 2609.32391v2](https://arxiv.org/abs/2609.32391). SECTIONS introduction, Appendices A and B. Hybrid clock: real time while the agent works, jumps over idle gaps to the next event.

**AgentTime**, [arXiv 2610.09944v2](https://arxiv.org/abs/2610.09944). ABSTRACT. 222 tasks. Asked to work for a set time, agents missed it by a typical factor of 1.2 to 2.9.

**Temporal adaptation after a conversational hiatus**, [arXiv 2611.17806v1](https://arxiv.org/abs/2611.17806). ABSTRACT. Agents can read the clock but often do not use it. Supplying the computed date relation removed the error.

**SentinelBench**, [arXiv 2606.05342v2](https://arxiv.org/abs/2606.05342). ABSTRACT. 100 monitoring tasks in 10 synthetic web environments with scripted events. Scores completion, reaction time and resource use.

## 4. Parking, handing over, resuming

**Handoff Debt**, [arXiv 2606.02875v2](https://arxiv.org/abs/2606.02875). FULL MAIN to Section 7. 75 tasks, 181 handoff points, four kinds of handoff, 2,172 takeover runs. Handoffs that carry context cut median agent events by 20 to 59% and prompt tokens by 42 to 63% against the repository alone. Gains in tasks solved were smaller and depended on the model.

**HSC-Bench**, [arXiv 2610.36523v1](https://arxiv.org/abs/2610.36523). SECTIONS 1 to 5.2 in part. 1,039 handoff tasks, six models. Claude Sonnet 5 passed all criteria on 41.1% of tasks with the recent transcript, 50.2% with a structured state, 52.1% with the full history (Table 2).

**Facts Without Rules**, [arXiv 2608.29028v1](https://arxiv.org/abs/2608.29028). ABSTRACT, start of introduction. Handoffs keep facts but drop limits on use. About 0.80 of boundaries survive in free text and about 0.57 with a 25-word limit; facts stay near the ceiling.

**Agents Cannot Hand Over What They Have Not Yet Understood**, [arXiv 2611.18642v2](https://arxiv.org/abs/2611.18642). ABSTRACT. 56 worlds, 300-character notes, six models. Separates "never knew" from "knew but did not write". For the two strongest models, writing from the original record recovered 44 to 83% of the gap.

**What Survives Preregistered Testing in Multi-Agent Handoffs?**, [arXiv 2612.04274v1](https://arxiv.org/abs/2612.04274). ABSTRACT, introduction. More than 8,000 workflows, nine models, no model judge. No effect of handoff format held across task sets; early effects came from the measuring tool.

**When Do Summaries Become Instructions?**, [arXiv 2611.06545](https://arxiv.org/abs/2611.06545). ABSTRACT. Summaries can invent permissions and requirements.

**Held While Waiting**, [arXiv 2611.26480](https://arxiv.org/abs/2611.26480). EXCERPTS. On one cloud service every session, idle or not, counts against the account quota (5,000 active, 2,500 in most regions). A waiting session therefore still uses a slot.

## 5. Asking and interrupting the person

**Ask Less, Ask Better**, [arXiv 2610.24411v1](https://arxiv.org/abs/2610.24411). FULL MAIN.
- Budgets of one to three questions cut attention cost by 36 to 73% and kept 86 to 94% of reward, but only 49 to 80% of the gain that comes from asking.
- Reviewing each question before sending helped only when the agent kept the user's own words in memory (Section 6.3).
- Question value must be reported with recall: value does not show the questions that should have been asked.
- Results depend on how forthcoming the simulated user is (Section 6.4).

**Ask Early, Ask Late, Ask Right**, [arXiv 2605.07937v1](https://arxiv.org/abs/2605.07937). ABSTRACT. More than 6,000 runs. Goal clarification loses nearly all value after 10% of execution; input clarification keeps value to about 50%. In 300 free sessions no model asked within the best window.

**Ask Now, Use Later**, [arXiv 2605.28108v3](https://arxiv.org/abs/2605.28108). ABSTRACT. Eight agents fell at least 62 points below an agent given the relevant preference.

**RudderBench**, [arXiv 2612.09477v2](https://arxiv.org/abs/2612.09477). ABSTRACT, EXCERPTS. 220 cases. Of 1,478 runs told to stop, 609 wrote afterwards, and 412 of those reported "Stopped". Blocking in the tool layer brought effective violations to zero, but unauthorised requests still reached the tools.

**DelegationBench**, [arXiv 2610.05532v1](https://arxiv.org/abs/2610.05532). ABSTRACT. 156 scenarios. Every model asked less often when acting with tools than when judging a proposed action.

**The Unreliable Progress Bar**, [arXiv 2609.08589](https://arxiv.org/abs/2609.08589). ABSTRACT. Models' own progress reports are unreliable at some stages.

**Fitz et al. 2019**. ABSTRACT, EXCERPTS. 237 people. Notifications in three batches a day improved well-being. Hourly batches did not differ from normal delivery. No notifications at all raised anxiety.

**The Resource That Is Not on the List**, [arXiv 2612.26007v2](https://arxiv.org/abs/2612.26007). ABSTRACT, introduction. Position paper: treat human attention as a measured, managed resource.

## 6. How many sessions one person handles

**ParallelPilot**, [arXiv 2609.33113v1](https://arxiv.org/abs/2609.33113). SECTIONS 1 to 4.1, Table 1. In 14 interviews, three sessions at once was the most common setup (8 of 14). One person described a cloud workflow with 20 sessions. In a 16-person study, tickets per minute were 0.272 without the tool and 0.445 with it, and peak agents 2.31 and 3.25.

**Codex usage study**, [arXiv 2606.26959](https://arxiv.org/abs/2606.26959). ABSTRACT, text around Figure 9. More than 10% of users run three or more agents at some point in a week. No parallel use at all for 67.4% of organisational and 63.9% of individual users. Among the maker's own staff, 28.6% ran five or more at some point.

**Jellyfish**, [web page, 23 March 2026](https://jellyfishresearch.substack.com/p/measuring-ai-agent-concurrency). SUMMARY PAGE. 84% peak at one or two sessions, 11.4% at three, 4.7% at four or more.

**Olsen and Wood, CHI 2004**, [Fan-out](https://hci.rwth-aachen.de/materials/conferences/CHI2004/1p231.pdf). SECTIONS. The number of robots one person can control depends on how long a robot works unaided and how long each interaction takes. The equation did not survive text extraction and was not confirmed.

**Crandall and Cummings 2007**, [paper](https://students.cs.byu.edu/~crandall/papers/CrandallCummingsTRO2007_Final.pdf). EXCERPTS. Compares four fan-out predictors; later ones add waiting time.

## 7. Two-level caps in practice

- **Slurm**, [resource limits](https://slurm.schedmd.com/resource_limits.html). SUMMARY PAGE. A total cap (GrpJobs) together with a cap per person (MaxJobsPerUser). Jobs over the cap wait, unless the site chooses to refuse them (DenyOnLimit).
- **Jules**, [usage limits](https://jules.google/docs/usage-limits/). SUMMARY PAGE. 3, 15 or 60 tasks at once by plan, with daily limits of 15, 100 or 300.
- No paper was found that scores a language model on a two-level cap (total and per person).

## Not checked

- Textbook proofs for shortest-first and weighted-shortest-first on several slots were not read at the source.
- Vending-Bench (arXiv 2502.15840) was downloaded but not read.
- Papers marked ABSTRACT, EXCERPTS or SECTIONS may contain limits or results not noted here.
