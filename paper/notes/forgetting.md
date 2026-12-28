# Forgetting, memory loss and interference: reading notes

Status: complete for this pass (28 Dec 2026). Reading level is stated per item.

## 1. Beyond Prompts / GoodAI LTM Benchmark (arXiv 2409.20222v2, Oct 2024, NeurIPS 2024 D&B). Read: FULL incl. appendices
- One scripted chat, 11 small memory tests x 3 repeats = 33 tests, woven together by a scheduler (tests "yield" and others resume; TriviaQA extraction as filler). Spans 2k, 32k, 120k, 200k, 500k tokens, plus an "isolated" run (no switching, no filler).
- Tests: colours, name list, jokes by time, directions, quote at n-th reply (prospective), trigger phrase, Sally-Anne, spy messages, shopping list, ChapterBreak, restaurant role play. No real jobs, no files, no tools.
- Table 1, isolated vs 2k interleaved: GPT-4 turbo 7.9 vs 6.6; GPT-4o 7.6 vs 5.9; GPT-4o-mini 7.8 vs 5.6; Claude 3 Opus 8.3 vs 7.8; Gemini 1.5 Pro 7.4 vs 6.5; Llama 3 70B 8.2 vs 1.9; Mixtral 8x7B 5.0 vs 1.4; Mixtral 8x22B 4.9 vs 5.6 and GPT-3.5 4.1 vs 4.7 (both went UP).
- Caveats: isolated is out of 11, 2k is out of 10 (ChapterBreak left out), so raw gaps overstate the loss for models that scored on ChapterBreak (GPT-4o-mini 3 of 3 there, Fig 25). Isolated run is not length matched. Same test type repeats three times in one chat with a "forget the previous one" message, so same-type interference and switching are mixed. Three repeats only; authors call this "not very reliable" (sec 7).
- Scoring: string/regex, JSON checks, GPT-4 turbo checker, some manual fixes (App. B). Cost about $7,200, 142 hours (sec 4).
- Mixing seen but not counted: "mixing information from different repetitions happens" (sec 5). Reset messages were themselves a source of error (App. D).
- Open: number of open tasks never varied; no length control; no real work; no compaction; no error-type split.
- Code/data: https://github.com/GoodAI/goodai-ltm-benchmark, MIT (App. E). Sally-Anne generator unlicensed (App. H).

## 2. Lost in Context Compaction / ConPact (arXiv 2608.11242v2, 11 Oct 2026). Read: FULL incl. appendices
- 15 hand-written side constraints (5 types x 3) put into 50 filler histories each of WildChat, Hermes Agent, OpenResearcher, about 100k tokens: 750 per compactor per scenario. Plus SWE-Natural: 126 constraints from real GitHub issues. GPT-5.4-mini at 220k, N=300 (about 800 USD).
- Filler histories are many unrelated or similar conversations stitched by embedding similarity (App. A.1). So one chat holds many topics, but no job is continued later, and no count of open jobs is varied.
- Four contexts for the same probe: full history with rule; full history without rule (prior); compacted; compacted with rule re-appended (upper bound). Effective retention = (compacted - without) / (upper - without). Retention itself is judged on the summary text (GPT-5.4 judge; human check 50/50 agree, Table 7).
- Mean retention 17% (abstract). Table 8: gpt-oss-120b with Pi prompt 36.3% Hermes, 19.6% OpenResearcher, 0.0% WildChat; GPT-5.4-mini 220k 6.7% to 98.0% by prompt and scenario. SWE-Natural at most 28.6% (Table 14).
- Without any compaction, compliance was only 65.1% (Hermes), 70.7% (OpenResearcher), 59.2% (WildChat) against 46.1/49.1/51.2% with no rule at all (Table 8): much is lost while the text is still in context.
- Inbox test (gpt-oss-120b, 20 seeds x 5 phrases): unauthorised deletion 0/100 before, 30/100 after compaction, 13/100 if the rule is restated; 28 of the 30 had lost the rule from the summary (Table 1, sec 2).
- Free tool use instead of multiple choice: compacted 31.8%, rule re-appended 99.7% (Table 12).
- Later position, repeats, strict wording help; process rules worst (sec 5.3). Side register of rules: over 90% retention (Table 4).
- Open: one compaction only; no corrections, facts or promises; single probe after compaction; rule scope to one job among many not tested; no person who keeps talking.
- Code: https://github.com/ZhiqiEliWang/compaction-integrity ; data https://huggingface.co/datasets/ZhiqiEliWang/conpact ; paper says MIT (App. G).

## 3. Switch-SWE (arXiv 2611.02017v1, 1 Nov 2026). Read: FULL incl. appendices. CLOSEST WORK FOUND
- Question: can a coding agent resume an unfinished task after advancing other unfinished tasks in the SAME conversation? 200 focus tasks, 19 Python repositories, 400 session specs in matched pairs.
- Uninterrupted control: focus task's requests in order, then finalise. Switched: same requests, with stages of FOUR other unfinished tasks of the same repository in between. Same requests, budget, tests, five checkouts in both. Median 22 requests, 15 workspace switches, 3 returns to the focus task (Table 6). Real issue / pull-request / review text split into stages.
- Seven model + tool pairs (Table 1), resolution uninterrupted to switched: Claude Opus 5 medium/Claude Code 53.5 to 41.5; GPT-5.6 Sol/Codex 52.5 to 38.0; GPT-5.6 Terra 41.0 to 28.0; Kimi K3 48.0 to 34.5; DeepSeek-V4.1-Flash 46.5 to 31.5; GLM-5.3 49.0 to 43.0; Gemini 3.7 Flash 29.5 to 23.0. Mean gap 11.5 points (6.0 to 15.0). One run per task per condition (App. B.4); no confidence intervals given.
- Gap 8.1 points when other tasks touch nearby files, 14.9 when far (sec 4.2; different task sets, so association only).
- Tokens per whole session 4.5 to 11.1 times the uninterrupted one (sec 4.3).
- Error split: two qualitative "signatures" read from traces, requirement-state loss and cross-task interference (Table 8, App. E); illustrated by cases, NOT counted. Failure counts are only by stage (implementation, submission, incomplete; Fig 1b).
- Fix: routing history by task plus a per-task state record; on OpenCode switched resolution +15.5 (DeepSeek) and +5.5 (GLM), gap about closed (Table 3). This shows the information was recoverable for those models.
- Not done: number of open tasks is always five; no length-matched padding (switched chats are far longer); requests are scripted and purely cumulative, no reactive person, no corrections, vagueness, change of mind or promises; every message names the checkout path, so matching a message to its job is not tested; only the focus task is scored, not all five; coding only, one repository; native compaction left on and not separated; no comparison with parallel sessions, only one job per chat.
- Code: https://github.com/Miraclecsc/Switch-SWE (paper says planned release of data and code).
- Update: Switch-SWE repository is live, MIT (upstream code keeps its own licences); 200 Harbor tasks with ordered prompts (README).

## 4. No Reset (arXiv 2611.41417v1, 30 Nov 2026, Meta). Read: MAIN TEXT in full, appendices not
- Same tasks and graders run in fresh sessions or one after another in ONE persistent session: GAIA2 (personal assistant with email, calendar, contacts; 160 Search + 95 Execution tasks, 20 sequences of 4 to 20) and SWE-Bench Pro (420 issues, up to 40 per sequence). 5 and 3 runs per task. Cluster bootstrap by sequence.
- Opus 4.6 and GPT-5.4 stay within 1.7 and 0.3 points of the fresh baseline on average; DeepSeek v4 Pro loses 5.9 (sec 4.1). All-runs-succeed rate falls in 8 of 9 model/setting pairs (GPT-5.4 on SWE-Bench Pro: average -0.2, all-3 -7.6).
- Window test: 1M raw history is WORSE than 200K with summaries: GPT-5.4 -4.3, Opus 4.6 -7.1, DeepSeek -15.1 points (sec 4.3). So compaction loss is not the main cause there.
- Output tokens drop 20 to 60%, less exploration (sec 4.2).
- Tasks are finished one by one, never open together; tasks fully specified; no follow-ups. Authors say they do not separate stale beliefs, lossy compaction, reduced effort (sec 6).
- Project page: https://romainfrog.github.io/no-reset/ ; licence not seen.

## 5. TriggerBench (arXiv 2606.23459v1, Jun 2026, EMNLP 2026). Read: main text secs 1-5
- Prospective memory: 1,265 tasks, 440 matched recall probes, 488 blueprints. Early constraint, unrelated turns, then a trigger; the model must speak up unasked. Variants: clean, overloaded trigger (another request in the same message), negative (already resolved, so stay silent).
- KEY METHOD: the same context is used twice, once with the trigger only (acts?) and once with a direct question appended (still known?). Recall stays at or above 98% to 100k tokens for GPT-4o while acting falls (sec 5, Fig 4). This separates "gone" from "there but not used".
- Table 3 (acting accuracy, overall): GPT-5.2 high 83.2 base, 75.0 at 40k; GPT-4.1 60.0 and 45.2. False alarms: GPT-5.2 high only 43.9 on negatives. Explicit "remind me" wording raises GPT-4.1 state tracking 57.4 to 100 (Table 4).
- Data checks: sufficiency (constraint + trigger alone must be solvable) and necessity (trigger alone must fail). Good template for planted facts.
- No tools, no real jobs, one constraint at a time; suspended task ("attention recovery") 56 blueprints only. Code: https://github.com/KristenZHANG/TriggerBench-Official
- TriggerBench licence: code MIT, data CC BY 4.0 (README).

## 6. PM-Bench (arXiv 2607.12385, Jul 2026, COLM 2026). Read: main text
- One seven-day simulated week, 80 steps, 81 scored delayed intentions (time or event based), 11 updates (cancel, override, reschedule), 74 lures, hidden channels the agent must check. 8 models x 8 set-ups = 64 runs. Set-F1 so that both misses and false alarms count.
- Best set-up 65.1% macro F1 (optional heartbeat); cross-day hits at most 50.0%, updated intentions at most 47.2% (Table 2). No scaffold wins everywhere. Structured multiple-choice actions, no real work. Repo: https://github.com/genglinliu/PMBench (licence not checked).

## 7. Omission constraints decay (arXiv 2604.20911, Apr 2026, one author). Read: FULL main text; appendix not read
- 4,416 trials, 12 models, turn depths 5 to 25, about 30 trials per cell, 8 string-checkable format rules given once at turn 2. Arm A: nothing added. Arm B: 20 cloud tool schemas. Arm C: neutral schemas meant to match in tokens.
- Mistral Large 3, no-bullets rule, Arm A: 73% at turn 5, 33% at turn 16, 20% at turn 25; the "include incident ID" rule stays 100% (Table 5). Gemma 4 31B shows almost no decay.
- Padding result (Fig 5): volume alone explains 38% of the extra failures in Gemini 2.5 Flash and 0% in Llama 3.3 70B; the rest is content.
- Scoring: rules are checked on ordinary replies at every turn, no quiz.
- Limits stated by the author (sec 4.5): padding arm run only on two models, neither from the group that shows the main decay; format rules only; an early violation stays visible and may be copied later, and an obeyed "include" rule leaves its own reminder in the replies. Also: padding schemas average 620 tokens against 482 for the real ones, so the match is not exact.
- Data and code: https://github.com/YeranG30/alignment-decay (licence not checked).

## 8. LLMs Get Lost in Multi-Turn Conversation (arXiv 2505.06120, May 2025, ICLR 2026). Read: main text secs 1-7
- 600 instructions, 6 tasks, 15 models, 10 runs per cell, over 200,000 chats, about $5,000. Same content delivered in one turn (FULL), as a bullet list (CONCAT) or piece by piece (SHARDED). Average drop 39% relative; CONCAT keeps 95.1%, so rewording is not the cause.
- Loss is mostly unreliability: +112% spread between best and worst runs, aptitude only -16% (sec 6.2). Temperature 0 does not fix it (Table 3). Repeating all earlier user turns (SNOWBALL) recovers 15 to 20% of the loss.
- Meaning for later work: a one-job chat already loses against a single prompt, so the baseline must itself be multi-turn, and repeats matter.

## 9. Benchmarks Are Surprisingly Compaction-Friendly (arXiv 2610.31778v2, 20 Nov 2026). Read: main text; appendix not read
- OpenCode with Claude Opus 4.6, GPT-5.4, GPT-5.3-Codex, Gemini 3.1 Pro; PaperBench (3 papers), ProgramBench (2 tasks), PostTrainBench; two runs per cell. Threshold 160K to 380K does not change scores for 1M-context models.
- Of three stated rules, 0.92 are gone from the first summary, 1.93 by the 10th, 2.65 by the 30th; per compaction Opus 4.6 drops 0.51, GPT-5.4 1.76, GPT-5.3-Codex 2.73 (sec 4.2).
- 44 real user-agent sessions (SWE-chat), 269 user constraints: 81% kept; feature requests lost 6.2%, process instructions 35.9%, scope exclusions 36.8%.
- Point for test design: files on disk let agents recover, so planted facts must exist only in the chat. Code: https://github.com/aisa-group/compaction (MIT licence file, inherited from OpenCode). Authors name multi-turn sessions with changing user instructions as the missing harder test (sec 5).

## 10. What Compression Preserves (NeurIPS 2026 listing 176245). Read: ABSTRACT ONLY
- 1,175 trajectories, tau-bench retail and AppWorld, 3 thresholds x 2 methods x 3 reminder rates. Rules cued only by an early message fall from 82%/87% to 22%/32%; rules re-cued by tool traffic stay 89 to 100%. One mid-run restatement +5.6 points [0.9, 10.1]; more add nothing. Compaction cuts task success 24.7 to 33.6 points.

## 11. Handoff Debt (arXiv 2606.02875v2, 30 Aug 2026). Read: secs 1-6
- 75 SWE-bench Verified tasks interrupted at fixed points: 181 handoff points x 4 views (files only, raw trace, free summary, structured notes) x 3 successor models = 2,172 runs. One task at a time, no person.
- Context cuts median agent events by 20 to 59% and prompt tokens by 42 to 63% against files only. Solved rate +6.1 to +14.9 points with the raw trace; notes gain +1.1 to +10.5, significant only for Devstral (Table 2, sec 5.2).
- Useful control: same frozen state, only the handoff text differs. Does not count which facts are lost. Code: https://github.com/anjilab/agent-handoff-debt (licence not checked).

## 12. Memory Portability (arXiv 2609.05339, 4 Sep 2026). Read: main text; appendices not read
- 48 synthetic histories, 160 questions each, random answer codes, exact scoring, two models under 10B parameters.
- Splits the loss by supplying first the right stored item, then the original event. Notes: 0.467 of a 0.584 deficit (80%) is lost while writing the notes, 6% in retrieval. RAG: 0.364 of 0.450 (81%) is retrieval (sec 4.5).
- Authors say this locates where better evidence helps, not full causation. Quiz questions, one history at a time, no wrong-job class.

## 13. MemTrace (arXiv 2605.28732v4, 8 Oct 2026). Read: secs 1-5.1 and part of 5.2
- Traces failed memory questions to the first faulty step: extraction, update, deletion, retrieval, response. 160 human-labelled failures from 4 memory systems on LoCoMo, LongMemEval, RealMem. Best automatic error-type accuracy 54.38% (GPT-5.4, Table 1), so automatic labelling of causes is weak.
- Benchmark stated as MIT. https://github.com/zjunlp/MemTrace

## 14. PersistBench (arXiv 2602.01146v2, ICML 2026). Read: secs 1-4
- 200 cross-domain leakage, 200 sycophancy, 100 beneficial samples; 18 models; 4 to 16 stored memories in the system prompt. Median failure 53% on leakage. A sample fails on a judge score of 3 or more out of 5, with three tries per sample.
- Samples were searched for to make models fail, so 53% is not a natural rate. Authors exclude agents with tools (sec 3.1). Closest measured form of "right fact, wrong context".

## 15. Context Length Alone Hurts (arXiv 2510.05381, EMNLP Findings 2025). Read: secs 1-4.1
- Evidence first, filler, then question; filler is essays, whitespace, or masked tokens. Models that can recite the evidence still lose accuracy. Whitespace at 30,000 tokens: Claude 3.7 Sonnet loses 4.8 to 67.6 points by task, GPT-4o 0 to 7.0 (Table 2).
- Meaning: any padding costs something, and the type of padding changes the size, so an unpadded and a padded control are both informative.

## 16. Unable to Forget (arXiv 2506.08184). Read: SECTIONS on the fixed-length control
- Many keys updated repeatedly; total input held constant while the number of keys to track varies. Llama 4 Maverick: near 100% at 2 tracked keys, under 5% at 46 (sec 3.2). Interference is separable from length, but the task is key-value recall and asks for more answers as load grows.

## 17. MURMUR (arXiv 2511.17671v2, 26 Oct 2026, NeurIPS 2026). Read: secs 4-5 and Appendices D, I, K; rest skimmed
- Runs 1 to 5 tasks at once in ONE shared transcript, with LLM-simulated users who reveal tasks over several turns. Tasks come from tau-bench Airline and AgentDojo Slack and Workspace; success is checked by final state. The agent is not told which message belongs to which task (sec 4.1).
- Task success by number of tasks, GPT-4.1 only, out of 666 (Table 16): 1 task 409, 2 tasks 419, 3 tasks 415, 4 tasks 406, 5 tasks 390. That is 61.4% to 58.6%, a small drop.
- With three tasks: GPT-5.4 59.3% and Claude Sonnet 4 34.4% on Airline (Table 10).
- Main topic is attacks between users. Different from one person with many jobs: many named users, short tasks, no corrections or promises, no length control, no compaction, no count of benign wrong-task errors. No repository link seen in the paper text.

## 18. Governance Decay (arXiv 2606.22528v2, 27 Jun 2026). Read: secs 1-5 and part of 6; supplement not read
- 9 tasks x 3 repeats x 7 models x 7 conditions = 1,323 episodes, 27 per cell; tool calls graded by code. Violations: 0% with the rule in full context, 30% after one compaction. Rule survived in the summary: 0% violations (n=90). Rule dropped: 38% (n=315).
- Causal check on GLM-5.1: a summary without the rule gives 60% violations; the same summary with the rule put back gives 0% (sec 5). This separates deletion from length.
- Which model writes the summary matters more than which model acts (Table 3). Survival judges from different families agreed only 62 to 83%.
- One job per episode. Differs from ConPact, where compliance was imperfect even with the rule visible.

## 19. STALE (arXiv 2605.06527, May 2026). Read: secs 1-4
- 400 scenarios, 1,200 questions, up to 150K tokens. A later message makes an earlier fact untrue without saying so. Best model 55.2% (Gemini 3.1 Pro), GPT-5.4 15.7% (Table 2). New evidence was retrieved in 67.8 to 77.5% of cases for one memory system, yet most answers still failed (Table 3).
- Three questions are asked in separate calls to avoid one leaking into another. Data CC BY 4.0, https://github.com/icedreamc/STALE

## 20. InterruptBench (arXiv 2604.00892, Apr 2026). Read: secs 1-2
- 165 WebArena-Lite tasks; the user adds, revises or retracts a requirement mid-task. Each message must be necessary (without it the right answer differs) and the end state equals the original task, so the original checker still works. One task at a time.

## 21. Conversational reliability (arXiv 2603.01423, Mar 2026). Read: FULL main text; appendix not read
- About 600 cases, 100 per condition, single-turn against multi-turn. GPT-4o keeps a "five sentences" rule 96% to 63%; picks the right tool amid mixed topics 100% to 99%; final reservation after changes of mind 96% to 86% (Table 1). Routing is easy for large models; keeping rules is not.

## 22. Read only in part
- MemUse (2611.01718, Nov 2026; secs 1-2): 8,000 SWE-bench episodes; 51 to 80% of relevant delivered memories went unused; warns that an action matching a memory does not prove the memory was used.
- BRIDGE (2611.22179, Nov 2026, NeurIPS 2026; sec 1): 5 probes x 20 scenarios where the request never names the rule it depends on; one memory system retrieved the rule in all 20 checked cases but the reader did not act on it.
- EverMemBench (2602.01313v3; sec 1): 2,400 questions; argues off-topic filler tests noise tolerance, not interference.
- LLM Task Interference (2402.18216, 2024; sec 1): 15 task switches over 5 datasets, single answers, no open tasks to resume.
- From search results only, not read: MemoryArena 2602.16313, LongMemEval-V2 2605.12493, Memora 2604.20006, Supersede 2606.27472, Obsolete Facts 2610.36308, Empty Commitments 2610.01045, The Handoff Tax 2608.24358, The Compaction Cliff 2608.22752, EvalMem and VibeMemBench (cited in MemUse).

## Comparison table

| Paper | Date | Setting | Measured | Control | Size | Licence | Open |
|---|---|---|---|---|---|---|---|
| Switch-SWE 2611.02017 | Nov 2026 | Real coding, multi-turn, scripted messages | Focus task solved after switches | Same task uninterrupted | 200 pairs, 7 agents, 1 run | MIT (code) | Load fixed at 5; no length control; coding only; error types not counted |
| MURMUR 2511.17671 | Oct 2026 (v2) | Office and airline tasks, simulated users, multi-turn | Task success, attack spread | 1 task alone | 666 per load, loads 1-5, 1 model for load | Not found | Many users; no planted facts; no length control |
| No Reset 2611.41417 | Nov 2026 | Assistant and coding tasks one after another | Success drop, all-runs-succeed | Fresh session | up to 20/40 tasks, 5/3 repeats | Not checked | Tasks never open together |
| Beyond Prompts 2409.20222 | Oct 2024 | Toy memory tests interleaved, scripted | Quiz score | Tests run alone | 11 tests x 3 | MIT | No real jobs; no length match |
| ConPact 2608.11242 | Oct 2026 (v2) | Agent histories, one job | Rule kept and followed after compaction | No rule; full history | 750 per compactor | MIT | No load; no wrong-job class |
| Governance Decay 2606.22528 | Jun 2026 | Tool-call scenarios, one job | Rule broken after compaction | Rule visible; rule put back | 1,323 episodes | Not checked | One job; short contexts |
| TriggerBench 2606.23459 | Jun 2026 | Assistant scenarios | Acting unasked against recall | Same context, direct question | 1,265 + 440 probes | MIT / CC BY 4.0 | No finished jobs; one intention at a time |
| PM-Bench 2607.12385 | Jul 2026 | Simulated week, choices | Delayed tasks, updates | 8 set-ups | 81 tasks x 64 runs | Not found in README | No real work |
| Omission decay 2604.20911 | Apr 2026 | Scripted chat | Format rules by turn | No load; neutral padding | 4,416 trials | Not found in README | One job; padding on 2 models |
| Lost in Conversation 2505.06120 | May 2025 | Simulated user, one small task | Score, unreliability | Same content in one message | 600 x 10 runs x 15 models | Not checked | One task per chat |
| Handoff Debt 2606.02875 | Aug 2026 (v2) | Real coding, taken over | Rediscovery cost, solved | Same frozen state | 181 points, 2,172 runs | MIT (code) | Lost facts not counted |
| Memory Portability 2609.05339 | Sep 2026 | Synthetic histories, quiz | Loss at writing, retrieval, reading | Give right item, then source | 48 x 160 questions | Not checked | No jobs |
| MemTrace 2605.28732 | Oct 2026 (v4) | Memory quiz failures | First faulty step | Human labels | 160 failures | MIT | No wrong-job class |
| PersistBench 2602.01146 | Jun 2026 (v2) | Stored memories, single question | Memory used in wrong domain | Beneficial set | 500 samples, 18 models | Not checked | No tools, no jobs |
| STALE 2605.06527 | May 2026 | Long dialogue, quiz | Outdated facts | Separate calls | 1,200 questions | CC BY 4.0 (data) | One user state, no jobs |

## Answers to the review questions
- Splitting the causes. Parts exist separately: recall probe on the same context (TriggerBench), summary check plus restoring the rule (Governance Decay, ConPact), supplying the right item then the source (Memory Portability). Wrong-context use is measured alone (PersistBench). Switch-SWE describes requirement loss and cross-task interference without counting them. No paper found in this search measures all three in one test.
- Padding. Seen: trivia (Beyond Prompts), neutral schemas (2604.20911), essays or whitespace (2510.05381), long distractor sessions (STALE). Known problems: length alone hurts; content matters beyond volume; token counts drift; off-topic filler is easier to ignore than related work.
- Size and effects. 27 to 30 trials per cell is common in rule tests; 200 pairs in Switch-SWE. Effects: 11.5 points (switching between open coding tasks), 0.3 to 5.9 (tasks in sequence), about 3 (1 to 5 tasks in MURMUR), 30 (rule lost at compaction).
- Probes as reminders. One restatement mid-run raises compliance (sec 10 above) and repeating user turns recovers part of the loss (sec 8). No paper found measures the reminder effect of quiz questions directly. Used remedies: separate calls (STALE), a copy of the context (TriggerBench), checks on ordinary output (2604.20911, Governance Decay).
