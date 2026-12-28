# Open frameworks for testing personal agents

Checked 28 December 2026. Read-only: nothing installed, no model run, no downloaded code run.

**How each was read.** [F] full text. [P] parts of the paper. [A] abstract only. [C] code, docs or licence file in a clone. [R] README only. [W] web page, partly through a summarising tool. [S] search result only. "Not found" means searched for and not seen, not proof that it does not exist.

## Result

No open project was found that combines: many open jobs in one person's chat, a score per job, a simulated clock, a set cap on helper sessions, and any model through its API. Each part exists somewhere. The idea of one fixed always-on agent set-up around many models was published by Scale Labs on 17 December 2026 as [PSI Bench](https://labs.scale.com/psi-bench) (85 tasks, 18 models, three runs each); its set-up and tasks are private.

| Near miss | What it gives | What it does not have |
|---|---|---|
| **AgentEnv Framework**, `always_on` step (Scale AI, Apache-2.0) [C] | Simulated clock over days, wake-ups by event, reply or self-check, a simulated person with waking hours and reply delays, other contacts, code or model graders, many agents | The neutral harness itself is not in the repo. No idea of many open jobs or per-job scores. No cap on helpers at framework level. Messages arrive only at the next wake. No public example task using the step was found. Only a three-email smoke mail server is public. Needs Docker and a gateway |
| **ARE / Gaia2**, with `gaia2-cli` running OpenClaw or Hermes (Meta, MIT) [C] | Mock mail, calendar, chat, contacts, files; clock; event graph; messages that arrive between steps; any model | ARE's own agent has no compaction, no long-term memory and only one-shot helpers. A scenario may have only **one** branch of user-chat events (`scenario.py` line 50 and 587-591). User turns are scripted. In `gaia2-cli` the OpenClaw config allows only the `exec` tool and Hermes only `terminal`, so helpers are off |
| **AssistantEval** (ORO AI, Apache-2.0 code, CC BY 4.0 tasks) [C] | A fixed minimal loop (364 lines) for any OpenAI-compatible model; nine mock services; a rule-bound simulated user; grading from the service log; 34 tasks | One errand per chat. Real clock, not simulated. No helpers, compaction, memory or other agent. A model judge answers some grading questions |
| **ClonAct** (MIT) [F for the front half and experiments, C] | The only open work found with **many interleaved jobs behind one chat, continuous arrivals and code-only checks** (413 verifiers) | It is an architecture with benchmarks. Three hard-coded model routes, needs macOS `sandbox-exec` and one vendor's harness. Wall-clock arrivals, no simulated person, no other agent |

## What to build on

**Base for the framework: Inspect AI** (UK AI Security Institute, MIT, active, v0.3.298). It is a shell for models, logs and scorers, not a personal-agent simulator. Read in its docs and code [C]:

- It has provider modules for the main APIs plus OpenAI-compatible endpoints, logging, limits, checkpointing, code scorers and a plug-in task format.
- `deepagent()` has memory, compaction on by default, and background helpers with an **explicit cap** (default 8, any integer). At the cap, a new helper is refused.
- A message channel lets a person's message enter at the next turn or interrupt the current one. The part a simulated person would post through is marked internal.
- Not found: a simulated clock, a simulated person, mock apps.

**Second source: ARE** (MIT), for its mock apps. Calendar, mail, messaging, contacts, reminders and files are about 4,900 lines. Copy or wrap the apps; do not adopt its agent or scenario rules.

**What we would write ourselves**

| Part | Why it cannot simply be taken | Rough size |
|---|---|---|
| Main loop plus one time-ordered event queue across the main chat and all helpers | The hard part. Helpers in Inspect run in real time. Fair, repeatable arrivals need one rule for how much simulated time each model call and tool call costs | 400-700 lines |
| Simulated person: scripted facts, corrections, changes of mind, away hours | AssistantEval's is 577 lines and AgentEnv's is larger, but neither handles several open jobs | 300-600 |
| Job ledger and per-job code scoring | Not found in a reusable form | 200-400 |
| Adapters for the mock apps, and another person's agent | ARE's agent-to-agent mode is one-shot | 200-400 |
| **Total** | | **about 1,100-2,100 lines, plus tests** |

These sizes are an estimate, set against comparable files (AssistantEval: loop 364, runner 496, user 577, service engine 746; ARE: environment 1,148, notifications 502; Inspect: helper tool 1,063). I give no number of days, because I have no basis for one. Typing this is not the main cost. Tasks, checking that the scorers are right, and model runs are.

The router key also works through Inspect: its docs list an `openrouter` provider with a fixed host and logged cost per call. The mock apps folder of ARE holds mail, calendar, contacts, messaging, reminders and files [C].

An outside test that can drive our set-up: AssistantEval accepts any assistant through `--assistant module:factory` and serves its mock services over REST or MCP. 34 tasks; code Apache-2.0, tasks CC BY 4.0. Its published scores use judges we may not have, so our scores would not be comparable with them.

## Table of candidates

Y = yes, P = partly, N = not found, ? = not checked. Dates are the last commit in the clone read.
Columns: **API** any model by plain API. **Jobs** many jobs open in one chat. **Person** writes again and corrects. **Clock** simulated clock and arrivals. **Help** helper agents. **Cap** limit on live helper sessions. **Mem** memory or shortening. **Mock** mail, calendar, files, shell. **Others** other people's agents. **Code** scoring by code. **Plug** simple way to add a benchmark.

### Frameworks and runners

| Name | Licence (file read) | Last activity | API | Jobs | Person | Clock | Help | Cap | Mem | Mock | Others | Code | Plug | Models tested |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [AgentEnv](https://github.com/scaleapi/agentenv-framework) [C] | Apache-2.0 | 24 Dec 2026 | Y, through wrapped agents | N | Y (model-played) | Y | P, inside wrapped agents | N | P, same | P, smoke mail only | Y | Y, or judge | Y, JSON steps and bundles | None in repo; PSI Bench is built on it |
| [ARE / Gaia2](https://github.com/facebookresearch/meta-agents-research-environments) [C, P] | MIT | 11 Dec 2026 | Y, LiteLLM | N | P, scripted | Y | P, one-shot | N | N | Y | Y | P, hard checks plus soft judge | Y, Python scenarios | GPT-5, Claude 4 Sonnet, Gemini 2.5 Pro, Kimi K2, Grok-4, Llama and others |
| [Inspect AI](https://github.com/UKGovernmentBEIS/inspect_ai) [C] | MIT | 27 Dec 2026 | Y | N | P, live human or own code | N | Y | **Y** | Y | P, shell and files | N | Y | Y, Python task | Toolkit |
| [Harbor](https://github.com/harbor-framework/harbor) (Terminal-Bench) [C] | Apache-2.0 | 22 Dec 2026 | Y, through agents | N | Y, second agent plays the user | N | P, inside agents | N | P, same | P, container | N | Y | Y, task folder | Toolkit |
| [HAL](https://github.com/princeton-pli/hal-harness) [R] | **No licence file found** | 1 Jul 2026, "archived" | Y | N | P, through tau-bench | N | N | N | N | P, through AppWorld | N | Y | Y | 9 models |
| [NeMo Gym](https://github.com/NVIDIA-NeMo/Gym) [R] | Apache-2.0 | 27 Dec 2026 | Y | N | P, tau2 servers [S] | N | P, inside agents | N | P | P | N | Y | Y | Toolkit |
| [NeMo Evaluator](https://github.com/NVIDIA-NeMo/Evaluator) [R] | Apache-2.0 | To be archived 30 Dec 2026 | Y | N | N | N | N | N | N | N | N | Y | Y | Superseded by NeMo Gym |
| [OpenEnv](https://github.com/openenv/OpenEnv) [R] | BSD-3 | 24 Dec 2026 | P, environment side only | N | N | N | N | N | N | P | N | Y | Y | Toolkit |
| [Terrarium](https://github.com/evolvent-ai/Terrarium) [C] | **CC BY-NC 4.0** (non-commercial) | 14 Jul 2026 | Y | N | P, for tau2 only | N, stages set by the task | P, inside agents | N | P | Y | N | Y | Y, very simple Python | Used by VibeLifeBench |
| [ArkSim](https://github.com/arklexai/arksim) [R] | Apache-2.0 | 13 Nov 2026 | Y | N | Y | N | N | N | N | N | N | N, model metrics | Y | Toolkit |
| [pa-eval](https://github.com/hyspacex/personal-agent-eval) [R] | Apache-2.0 | 16 Dec 2026 | N, tests a finished agent | N | P, scripted | Y, by days | N | N | N | Y | N | Y | Y | None; "No adapter in this repo is live-verified yet" |
| [HAS-Framework / HAS-Bench](https://arxiv.org/abs/2607.04329) [P] | No code found | Paper Jul 2026 | Y, LiteLLM | N | Y | N | Y, agents in a graph | N | N | N | P | N, model judges | ? | GPT-4.1, GPT-4.1-mini, Claude Sonnet 4, DeepSeek-V3, Llama-3.1-8B |
| [SCLATE](https://arxiv.org/abs/2609.32391) (Apple) [P] | No code found | Paper Sep 2026 | Y | N | P | Y, hybrid | P | N | Y | P | N | P | Y, 7 ported | 10 models |

### Personal-agent and workload benchmarks

| Name | Licence (file read) | Last activity | API | Jobs | Person | Clock | Help | Cap | Mem | Mock | Others | Code | Models tested |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [PSI Bench](https://labs.scale.com/psi-bench) [W] | **Private** | 22 Dec 2026 | Y, same harness | N | Y | Y | N | N | Y | Y | P | N, two model judges | 18 |
| PSIVal (Meta) [W] | "strictly held out" | 11 Dec 2026 | N, own models | ? | Y | Y | ? | ? | Y | Y | ? | ? | 5 Muse models |
| [AssistantEval](https://github.com/ORO-AI/assistanteval) [C] | Apache-2.0; tasks CC BY 4.0 | 13 Oct 2026 | Y | N | Y, rule-bound | N, real clock | N | N | N | Y | N | P | 9 models and products |
| [Pi-Bench](https://github.com/Simplified-Reasoning/Pi-Bench) [P, R] | Apache-2.0 | 13 Oct 2026 | Y, in nanobot | N | Y | N | N | N | Y, across sessions | Y | N | P | 9 |
| [Claw-Anything](https://github.com/LiberCoders/Claw-Anything) [A, R] | MIT | 31 Jul 2026 | Y | N | N | N, frozen time | N | N | N | Y, 35 services | N | P | best GPT-5.5, 34.5% |
| [WildClawBench](https://github.com/InternLM/WildClawBench) [A, R] | MIT | 18 Dec 2026 | Y, in OpenClaw | N | P | N | P | N | P | Y | N | P | 19 in the paper, 34 on the README badge |
| [PARE](https://github.com/deepakn97/pare) [P, C] | MIT | 20 May 2026 | Y | N | Y, model uses apps | Y, from ARE | N | N | N | Y | N | Y | 7 |
| [Personal Agent Bench](https://personalagentbench.com/how-the-exam-works/) (Zentor) [W] | Grading code private | Oct 2026 | N, products rebuilt on one model | N | Y | Y | N | N | ? | Y | ? | Y, plus a judge for replies | 4 products |
| [PersonalAgentEval](https://personalagenteval.com) [W] | Not stated | 2026 | N, products | N | Y | ? | ? | N | ? | Y | ? | ? | 42 agents |
| [ClonAct](https://github.com/Viacol0916/ClonAct) [F, C] | MIT | 20 Nov 2026 | P, 3 routes | **Y** | P, scripted | P, wall-clock | Y | N, not found | Y | Y | N | **Y** | 3 |
| [AOS-Bench](https://arxiv.org/abs/2610.33178) [P, C] | MIT | 9 Nov 2026 | P, 5 model-harness pairs | **Y**, a queue, not a chat | N | P, real-time releases | Y | P, tests a fixed concurrency of two | P | P, shell | N | **Y** | 5 |
| [ORGWorld](https://arxiv.org/abs/2612.04464) [P] | "plan to release" | Dec 2026 | Y | P, two tracks | P, 15 scripted colleagues | Y | P | N | Y | Y | N | Y | 18 |
| [VendorOnboarding](https://github.com/R0k1e/vendor-onboarding) [P, C] | MIT | 21 Dec 2026 | P, 4 harnesses | Y, many cases | N, suppliers | Y, 14 days | P | N | P | Y, real mail protocol | N | Y | 4 |
| [CorpGen](https://arxiv.org/abs/2602.14229) [P] | No code found | Feb 2026 | P | Y, 45+ tasks | N | Y | Y | N | Y | P, office GUI | N | P | 3 back ends |
| [Async-RBench](https://arxiv.org/abs/2610.32429) [P, W] | Site shows no code link or licence | Oct 2026 | P | N | N | P, scripted release of helper results | Y | N | N | P, coding | N | Y | 9 agents |
| [TheAgentCompany](https://github.com/TheAgentCompany/TheAgentCompany) [P, R] | MIT | 17 Nov 2025 | Y | N | P, colleagues | N | N | N | N | P, GitLab, chat, files | N | P | 12 |
| [tau-bench 2.0](https://github.com/sierra-research/tau2-bench) [P, R] | MIT | 18 Dec 2026 | Y | N | Y | N | N | N | N | N, customer service | N | Y | many |
| [AppWorld](https://github.com/StonyBrookNLP/appworld) [A, R] | Apache-2.0 | 3 Sep 2026 | Y | N | N | N | N | N | N | Y, 9 apps, 457 APIs | N | **Y** | GPT-4o and others |
| [DaymarkBench](https://github.com/lamp-agent/DaymarkBench) [R] | MIT | 26 Dec 2026 | Y | P | N, scripted | Y, 90 days | N | N | P | P | N | Y | local pilots only |

### Open personal-agent runtimes (they are what gets tested, not evaluators)

| Name | Licence | Useful facts read in docs or code [C] |
|---|---|---|
| [OpenClaw](https://github.com/openclaw/openclaw) | MIT | `subagents.maxConcurrent` 8 and `maxChildrenPerAgent` 5 by default; new messages steer the active run by default; compaction, memory and timed jobs. Its "personal agent benchmark pack" is 10 local checks and says it "is not a general model benchmark" |
| [Hermes Agent](https://github.com/NousResearch/hermes-agent) | MIT | `delegation.max_concurrent_children`, default 10 |
| [nanobot](https://github.com/HKUDS/nanobot) | MIT | `max_concurrent_subagents`, default 4; follow-up messages can enter mid-turn |
| [OpenHands](https://github.com/OpenHands/OpenHands) | MIT (first lines read) | Now a control centre for coding agents. README only |

## What papers of this kind had to show

| Paper | Venue | Models | Tasks | Validation | Ablations or extras |
|## What we could not check

- PSI Bench's harness, tasks and per-job behaviour: private. "No many-jobs, no helpers" comes from a text search of its public page.
- Whether AgentEnv's `always_on` step works as documented. The code was read, not run.
- Whether OpenClaw's helpers would work under `gaia2-cli`'s fake clock if switched on. Untested.
- PersonalAgentEval (last part of the page unread), PSIVal details, and whether Async-RBench has released code.
- HAL's licence: no licence file in the clone, and no mention in its README or `pyproject.toml`.
- The venue of tau-bench. A search gave only an indirect ICLR 2025 citation.
- NeurIPS reviewer scores or reviews for any paper above.
- NeMo Gym, OpenEnv, NeMo Evaluator, ArkSim, OpenHands, DaymarkBench and pa-eval: README level only, so an "N" there is weaker.
- Not opened beyond a search result or citation: verifiers (Prime Intellect), AutoBuddy code, VibeLifeBench release, CoworkerBench release, PAUSE code, VitaBench 2.0, Unfinished-Bench, WeClawArena, and Google's health-agent simulator.
- Search coverage: very recent or unindexed repositories may be missing.
