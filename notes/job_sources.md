# Job sources: open tests and data the ten jobs could come from

Status: PARTIAL, being written on 28 December 2026. Reading labels: FULL, SECTIONS, ABSTRACT ONLY, SUMMARY PAGE, REPO (files read in the public repository), CARD (dataset card or API record).

## Early facts (checked at source)

- AOS-Bench (arXiv 2610.33178, FULL): 60 distinct tasks from Terminal-Bench, SkillsBench, TerminalWorld, WildClawBench, CompileBench, CompileAgent, ParEval, One Billion Row Challenge and its own synthetic tasks. Code MIT. 1,774 recorded trials released under MIT (27.8 GB).
- Terminal-Bench 2 and 3/4 repositories: Apache-2.0; every task file carries a canary string asking that it stay out of training data.
- AutomationBench 1.5 (Zapier): MIT; 47 simulated office apps with code checks; 30 public tasks plus 200 simple ones; official score uses a private set.
- SWE-Together (arXiv 2606.29957, SECTIONS): 109 tasks rebuilt from real sessions; score is an AI judge with a frozen rubric, not a code check.
- SWE-chat: open logs of real coding-agent sessions, ODC-BY, gated by an automatic form.
- Anthropic's system card for Claude Opus 5.6 and Sonnet 5.6 (Dec 2026, SECTIONS 8.1, 8.5, 8.14): SWE-bench and DeepSWE are retired there "due to benchmark contamination and memorization issues"; for Terminal-Bench 4.1, full solutions to 12 of 66 tasks were found in training data and strong hints for 7 more. Terminal-Bench 4.1: Opus 5.6 73.0%, Sonnet 5.6 67.9% (10 trials a task). AutomationBench 1.5 private set, all five of five runs right: 63% and 50%.
- Per-task results are close to all-or-nothing. AOS-Bench released runs, Claude Opus 5 alone, 67 task variants after the paper's exclusions: 16 always failed, 33 always passed, 18 in between. SkillsBench released runs, Claude Opus 4.8 without skills, 55 tasks with data: 22 never, 25 always, 8 in between.
