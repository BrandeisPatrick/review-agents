# Job sources: open tests and data that ten jobs could come from

Read on 27 and 28 December 2026. The full table (51 sources: licence of code and of data, size, checker, tools, latest Claude score, fit) is in `job_sources.csv`.

How each item was read: FULL, SECTIONS, ABSTRACT, SUMMARY PAGE (web page read through a summarising tool), REPO (files in the public repository), CARD (dataset card or hub record), SEARCH (search result only, not opened; treat as unconfirmed). "Own count" means counted for these notes from released files.

## 1. How hard are the open tests for current models?

**Contamination.** Anthropic's [system card for Claude Opus 5.6 and Sonnet 5.6](https://assets.claude.com/7996e9381a207d0a7254bfc3aa6d8a39cb4f5fa9.pdf) (SECTIONS 8.1, 8.5, 8.14):

- SWE-bench and DeepSWE were retired "due to benchmark contamination and memorization issues".
- Terminal-Bench 4.1: full solutions to 12 of 66 tasks, and strong hints for 7 more, were found in training data. The card judges the effect on the score to be about a point or less.
- The knowledge cutoff of both models is October 2026. The newest dated open coding tasks found (SWE-bench-Live MultiLang: 68 Rust and 13 JavaScript items from July 2026, own count) are older than that.

**Average scores near the 50 to 85% range:**

| Test | Opus 5.6 | Sonnet 5.6 | Earlier models | Source |
|---|---|---|---|---|
| Terminal-Bench 4.1, 66 tasks, 10 trials each | 73.0% | 67.9% | Opus 5.5 69.2%, Sonnet 5.5 68.8% | system card |
| AutomationBench 1.5 private set, all of five runs right | 63% | 50% | Opus 5.5 27%, Sonnet 5.5 35% | system card |
| PSI Bench, 85 private tasks, pass@1 | 46.3% | 40.8% | Opus 5.5 32.6%, Sonnet 5.5 31.4% | [project page](https://labs.scale.com/psi-bench), SUMMARY PAGE |
| SWE-rebench, 100 problems | - | - | Opus 5.5 (high) 68.3% | [leaderboard](https://swe-rebench.com/leaderboard), SUMMARY PAGE |
| RealClawBench, 281 tasks | - | - | Opus 4.7 65.8%, Sonnet 4.6 55.3% | [2606.03889](https://arxiv.org/abs/2606.03889), SECTIONS |
| SWE-Together, 109 tasks, AI judge | - | - | Opus 4.8 63%, Opus 4.6 58% | [2606.29957](https://arxiv.org/abs/2606.29957), SECTIONS |

**The averages hide tasks that always pass or always fail** (own counts from released runs):

| Released runs | Tasks | Never passed | Always passed | In between |
|---|---|---|---|---|
| AOS-Bench, Claude Opus 5 with Claude Code, each task alone, after the paper's exclusions | 67 | 16 | 33 | 18 |
| SkillsBench, Claude Opus 4.8, no skills | 55 of 87 with data | 22 | 25 | 8 |

Limit of these counts: most tasks have about 3 runs. A task with a true pass rate of 70% passes three times out of three about a third of the time, so the "in between" group is under-counted.

**Length and tokens** (own count, 267 AOS-Bench runs of Opus 5, before exclusions): 35 of 78 task variants have a median of 20 to 60 steps. For those, the median run read 0.74 million input tokens in total (sum over calls, cached or not) and wrote 16,000. For the 32 variants above 60 steps, the medians are 3.7 million and 58,000.

**Terminal tasks in between, with 20 to 60 median steps** (pass share, runs): tb2-circuit-fibsqrt (.67, 3), tb2-gcode-to-text (.67, 3), tb2-llm-inference-batching-scheduler (.67, 3), tb2-fix-ocaml-gc (.50, 6), tb2-regex-chess-4 (.33, 3), skillsbench-energy-ac-optimal-power-flow (.33, 3), skillsbench-syzkaller-ppdev-syzlang (.33, 3), tb2-regex-chess-3 (.50, 2), wildclawbench real_image_category (mean score .12, 3).

**Office tasks in SkillsBench, Opus 4.8, no skills** (own count, 1 to 9 runs each): never passed: invoice-fraud-detection, xlsx-recover-data, organize-messy-files, sales-pivot-analysis, enterprise-information-search, financial-modeling-qa. In between: court-form-filling .33, weighted-gdp-calc .67. Always passed: offer-letter-generator, pdf-excel-diff.

**Calendar and message tasks in WildClawBench** (score of Opus 4.8 / Fable 5 / GPT-5.6 Sol): calendar_scheduling 1.0/1.0/1.0; meeting_negotiation .90/.89/.90; chat_escalation_routing .83/.42/.78.

## 2. Open tasks by kind of job

No source below has a full conversation with a goal, follow-up, correction and change of mind plus a check by code, except part of SWE-Together.

| Kind of job | Closest open tasks | Check | What is missing |
|---|---|---|---|
| Coding, bug fix or feature | [SWE-Together](https://github.com/Togetherbench/SWE-Together): 67 of 109 tasks list tests that must turn from fail to pass; every task has ordered real user requests (median 6). 26 of the 67 come from entireio/cli (Go, MIT), 15 from badlogic/pi-mono (TypeScript, MIT), 8 from gemini-voyager (GPL) | tests for 67, AI judge for the official score | tests cover the final patch, not each request; the reference patch itself passes the judge only about 78% of the time |
| Coding, recent | [SWE-bench-Live MultiLang](https://huggingface.co/datasets/SWE-bench-Live/MultiLang), July 2026 Rust and JavaScript items | tests | one instruction only |
| Coding, terminal | [Terminal-Bench 3/4](https://github.com/harbor-framework/terminal-bench-3): session-window-debug, wal-recovery-ordering, react-lead-form, data-anonymization | tests | one instruction; react-lead-form took 109 to 145 steps |
| Spreadsheet | [SkillsBench](https://github.com/benchflow-ai/skillsbench): invoice-fraud-detection, xlsx-recover-data, sales-pivot-analysis; toolathlon-gym-harbor Excel tasks | code | one instruction |
| Document | SkillsBench: offer-letter-generator, court-form-filling | code | one instruction |
| Data comparison or analysis | SkillsBench: pdf-excel-diff, weighted-gdp-calc | code | one instruction |
| Email | [AutomationBench](https://github.com/zapier/AutomationBench) mock mail and sheets; for example finance.budget_reallocation, hr.offer_approval_chain | code on final state | one instruction |
| Calendar | WildClawBench calendar_scheduling (30 events, 15 requests, best-solution check); AutomationBench hr.interview_panel_coordination, operations.time_off_request_conflicts | code | near top score alone; no changing constraints |
| Routine that repeats | Terminal-Bench 3 intrastat-meldung (month-end close from a written procedure) and freight-dispatch-shift; Claw-Eval month_end_reconciliation and weekly_meeting_tracking (partly rubric-scored) | code or rubric | one period only, except freight-dispatch-shift |
| Another person's agent | WildClawBench meeting_negotiation (several mail rounds); [A2A protocol](https://github.com/a2aproject/A2A) code, Apache-2.0 | code | no open test found in which two people's agents arrange something over A2A |
| Many small jobs | AutomationBench 30 public and 200 simple tasks; [toolathlon-gym-harbor](https://huggingface.co/datasets/apurvaga/toolathlon-gym-harbor) 503 tasks; short TerminalWorld and CompileBench tasks | code | no Claude scores found for toolathlon-gym-harbor |

[ClawMark](https://github.com/evolvent-ai/ClawMark) (100 tasks) is the closest scoring pattern: 1 to 3 or more working days, data that changes between days, and 10 to 25 code checks a task with no AI judge; Sonnet 4.6 averages 0.758. It is licensed for non-commercial use only and needs outside Notion and Google accounts.

Ready mock services: AutomationBench (47 apps in one state object, plain Python, MIT), Claw-Eval (about 20 small servers, MIT), Claw-Anything (35 servers, MIT).

## 3. Lessons on graders from AOS-Bench (FULL)

- Ten tasks gave false zeros because the grader ran inside the agent's container and could not start.
- Three tasks were graded on the same output file, so they could not all pass in one shared machine.
- Tests shipped with the tasks were visible to the agent; its bundled tests were read in 111 trials.
- Five to ten independent task streams were too few for well-calibrated intervals.

## 4. Licences: what may be put in a public repository

| May be shared, keeping notices | Share with care | Do not share |
|---|---|---|
| AutomationBench, AOS-Bench, WildClawBench, Claw-Eval, WorkBench (MIT) | SWE-Together, SWE-rebench, SWE-bench-Live: each upstream repository keeps its own licence | Enron and EnronQA: real people's mail, no licence |
| Terminal-Bench, TerminalWorld, OfficeBench, toolathlon-gym-harbor (Apache-2.0); keep the canary strings and check for a LICENSE.md inside single tasks | SkillsBench: leave out the pdf, xlsx and pptx skill folders, which are marked "All rights reserved" | ShellBench: card says no licence is assigned |
| Gaia2 data, SWE-rebench data (CC-BY-4.0, name the source) | SpreadsheetBench v1: CC-BY-SA, share-alike | GDPval and SWE-bench Pro data: no licence field on the card |
| | AppWorld: protected parts may be passed on only in encrypted form | APEX-Agents, LMSYS-Chat-1M, ShareChat: gated or unlicensed |
| | ClawMark: non-commercial | ASTRA-bench: no derivatives |

Ways other projects protect answers: canary strings (Terminal-Bench, GDPval), encrypted bundles (AppWorld), a private scoring set beside a public sample (AutomationBench, AA-CalendarBench), and a separate grading container (Terminal-Bench 3, toolathlon-gym-harbor, SWE-bench Pro V2).

## 5. Real logs of people working with assistants

| Source | Licence and access | Size | Numbers it gives | Limits |
|---|---|---|---|---|
| [SWE-chat](https://arxiv.org/abs/2604.20779) (SECTIONS) | ODC-BY, automatic access form | about 18,000 sessions, 589 users, 47 GB | users push back after about 46% of prompts; they interrupt or push back on about half of turns; the agent asks a question on about 3%; sessions: expert nitpicker 39.2%, vague requester 32.7%, mind changer 6.7%, other 21.4% | people who chose to log public repositories; personal data was removed by tools |
| SWE-Together (own count) | Apache-2.0 | 943 user requests in 109 tasks | new request 35%, question 28%, correction 12.6%, context 12%, workflow 9%, checking 3% | rewritten from real sessions |
| [Jellyfish post](https://jellyfishresearch.substack.com/p/measuring-ai-agent-concurrency) (SUMMARY PAGE) | data not released | about 19 million rows, 30 days | most sessions of Claude Code open at once: one or two for 84% of users, three for 11.4%, four or more for 4.7%; 6.1% of active time has more than one | Claude Code only; number of users and companies not stated |
| DataClaw exports (CARD) | mostly MIT | one set has 549 sessions in 14 projects | could give switching between projects by time stamp; not computed | few people, self-selected |
| WildChat-4.8M, WildFeedback (CARD) | ODC-BY | 3.2 million and 148,715 conversations | follow-up and dissatisfaction rates; not computed | chat, not jobs; an [EMNLP 2026 paper](https://aclanthology.org/2026.emnlp-main.2699.pdf) warns that WildChat over-represents power users |

No open log was found of one person giving many mixed jobs (code, office, mail) to one assistant in one conversation.

## 6. Not checked or not confirmed

- Pass rates of single tasks for Opus 5.6 or Sonnet 5.6: none found.
- Scores marked SEARCH in the table (Toolathlon, SWE-bench Verified, SpreadsheetBench v2).
- Whether the July to October 2026 SWE-rebench tasks are downloadable; the newest month split seen on the hub is March 2026.
- Licence of RealClawBench data; licence of each upstream repository in SWE-Together beyond the four named (hyperswitch is Apache-2.0).
- Quality of the toolathlon-gym-harbor conversions; no task was run.
