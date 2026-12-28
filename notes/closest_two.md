# Closest work on many jobs at once: AOS-Bench and CorpGen

Read 27 December 2026, both in FULL (AOS-Bench main text and limits, selected appendix parts; CorpGen main text and appendix A.1).

## AOS-Bench (arXiv 2610.33178 v2, 27 Oct 2026)

- Link: https://arxiv.org/abs/2610.33178. Code: https://github.com/AOS-Bench/AOS-Bench (MIT). Task licences are those of the source tests.
- Jobs: command-line tasks from Terminal-Bench, SkillsBench, TerminalWorld, WildClawBench, CompileBench, CompileAgent, ParEval and others. 60 distinct tasks, 26 streams, 280 job slots (Figure 3).
- Two loads: medium is 10 tasks (10 workloads, arrivals over 20 minutes, 150-minute limit); heavy is 20 tasks (5 workloads, 60 minutes, 240-minute limit).
- Control: the SAME tasks run one at a time, matched by task. This is a one-session-per-job control, but with no person: an instruction, a release time and a checker, nothing else.
- Score: mean reward per task from each task's own checker. Intervals from a bootstrap over workloads (4,000 resamples).
- Results (Table 2), one at a time -> stream:
  - Medium (10): Claude Opus 5 81.5 -> 79.7 (-1.8, interval -10.7 to 6.1); Kimi-K3 74.3 -> 68.1 (-6.3, interval includes zero); GPT-5.6-sol -14.5; GLM-5.3 -21.1; DeepSeek-V4-Pro -25.1.
  - Heavy (20): losses of 13.0 to 22.7 points, all intervals below zero, but only five workloads.
- So "every system did worse" holds for all five systems in raw score, but at ten tasks two of the five losses cannot be told from zero.
- Most of the loss is work never started, unfinished at the time limit, or finished after a memory overrun. Tasks completed normally cost at most 1.3 points net on heavy (Section 3.2).
- A fixed rule (two tasks at a time) came within four points of the best agent-managed policy (Table 3).
- Identical repeats can differ hugely: one system finished 30, 6 and 30 of 30 tasks (Section 4.3).
- Stated limits (Section 5): no deadlines, priorities or dependencies; first in, first out release; the two settings differ in more than scheduling; ten and five clusters are "too few for a calibrated interval".
- Open for us: no follow-ups, corrections, changes of mind or vague messages; no forgetting measure; no count of the person's messages; no session cap; no night.

## CorpGen (arXiv 2602.14229 v1, 15 Feb 2026)

- Link: https://arxiv.org/abs/2602.14229.
- Jobs: 46 office tasks from OSWorld Office, joined into one session at 25, 50, 75 and 100 percent load (12 to 46 tasks), run through screen control.
- Result (Table 3): completion for three plain agents fell from 8.3 to 4.3, 16.7 to 8.7 and 25.0 to 14.1 percent. With the authors' added structure it was 16.7, 13.0, 14.3 and 16.3 percent across the four loads for one agent, so it did not keep falling.
- No control with each task alone: the comparison is between loads, and the task mix changes with load.
- No person in the loop. Completion is near the floor, so mix-ups and forgetting cannot be separated from inability.
- The check of the judge used 11 task runs (Appendix A.1): judging the finished files agreed with people far more (about 90 percent) than judging the run log (about 40 percent).
- Names "memory interference" between tasks as a cause, with an example, but does not measure it on its own.

## What we take from both

- Keep the same-job control, cluster the statistics by conversation, and use more conversations than five to ten.
- Expect a small gap in finished work at ten jobs for a strong model (0 to 15 points), so a small first stage cannot measure it.
- Score finished files with code. Do not judge from logs alone.
- Compare with a simple fixed rule, not only with the agent's own management.
