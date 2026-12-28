# Closest work on many jobs at once

Read 27 December 2026. AOS-Bench, CorpGen, Switch-SWE and ClonAct: main text in FULL, appendices in part. MURMUR and No Reset: SECTIONS (setting, method, main results).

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

## Switch-SWE (arXiv 2611.02017 v1, 1 Nov 2026): the closest test found

- Link: https://arxiv.org/abs/2611.02017. Code: https://github.com/Miraclecsc/Switch-SWE.
- Jobs: 200 real coding tasks from 19 Python repositories, each in stages taken from issues and review comments.
- Two matched sessions per task: alone, or in ONE continuous chat with stages of four other unfinished tasks from the same repository in between. Same requests, same checker. Only the one focus task is scored.
- Result (Table 1): alone minus switched is 11.5 points on average over seven agents, from 6.0 (GLM-5.3) to 15.0 (DeepSeek-V4.1-Flash); Claude Opus 5 at medium effort 53.5 -> 41.5 (-12.0).
- One run per task and condition. The far group (other directories) loses more (14.9) than the near group (8.1).
- A router that keeps only the active task's history, plus a short state note per task, closes most of the gap (Table 3).
- Switching used 4.5 to 11.1 times the tokens of the task alone (Table 2), work on the other tasks included.
- Differs from our question: requests are fixed in advance; every request carries the repository name and folder, so there is no message to match; nobody changes their mind, is vague or asks for a promise; coding only; no helpers, no report timing, no count of the person's messages, no equal-length control, wrong-task errors described but not counted.

## ClonAct, "Context as a Resource" (arXiv 2611.26346 v1, 19 Nov 2026): as close as Switch-SWE

- Link: https://arxiv.org/abs/2611.26346. Read in full; details in `novelty_many_jobs.md`.
- Same starting point as ours: people open sessions by hand, so an always-on personal agent should hold the work behind one window.
- Jobs: 150 short episodes (45 office, 55 coding, 50 mixed), 30 pairs of small app errands, and three streams of 20 jobs. Checked by code. Messages carry no job label, and some change the request.
- Compares ways to run ONE window (Table 1, DeepSeek-V4.1-Flash): one flat chat 66.0 percent, with helpers 68.7, agent team 60.0, router 72.0, the authors' own 74.7.
- Control with a job on its own: only for ten coding pairs. No control for office, mixed or stream sets.
- Differs: no quality curve by number of open jobs, no planted facts with a length control, scripted messages with no person who reacts, no count of the person's messages, no session cap or night. Mostly one run each.

## VendorOnboarding (arXiv 2612.11030 v1, 7 Dec 2026): closest to the forgetting question

- Link: https://arxiv.org/abs/2612.11030. Code: https://github.com/R0k1e/vendor-onboarding (MIT, as reported in `novelty_many_jobs.md`). Read: main text in full, appendix not read.
- One agent, one session, 14 simulated business days of supplier, payment and risk cases by email under one written policy; about 100 cases open by day 14.
- Sets two loads separately: "depth" (how much of a case's history an action needs) and "breadth" (how many cases are open). The incoming mail is fixed in advance, so every run sees the same events and each required action has an exact reference.
- Table 1: Claude Sonnet 5 is right on 69.5 to 80.5 percent of required actions and Claude Opus 5 on 80.7 to 99.2 percent, depending on the harness; $18.84 to $36.19 a run on Sonnet 5, with 543,000 to 937,000 output tokens.
- Table 2: for one model (GPT-5.6 Terra, one harness, one run a cell) required actions never sent rise from 3.6 to 84.4 percent with load.
- Failures are traced to four links: keep, carry, decide, emit. 12.8 percent of the failures of the other three models sit in records or programs the agents wrote themselves.
- Shortening the chat daily ended the missed actions but left wrong values (Section 4.1).
- Easy steps: given one case and one event, the weakest model gets 119 of 120 rules right. This is a check of single steps, not a run of each case in its own chat.
- Differs: one kind of job; no matched run of each case alone; no equal-length control; values taken from another case are not reported as a category in the main text; mail does not react to the agent.
- Lesson for us: keep each job's history constant while the number of open jobs changes, and add "wrong in the agent's own notes" as a cause.

## ORGWorld (arXiv 2612.04464 v1, 2 Dec 2026)

- Link: https://arxiv.org/abs/2612.04464. Read: abstract, Section 1, Table 6 and its text, conclusion.
- 56 simulated office days with 15 scripted colleagues and two tracks of work at once. On 10 of the days, six models also ran each track alone, three times.
- Table 6: the routine track passes 42.2 percent alone and 30.6 percent together; the coordination track 48.9 and 48.3 percent. The largest drop is one model (MiniMax-M3); the authors say a drop remains without it.
- Differs: two tracks, not a growing number of jobs; colleagues follow fixed scripts; nobody corrects or changes their mind; forgetting is not measured.

## MURMUR (arXiv 2511.17671 v2, 26 Oct 2026, NeurIPS 2026)

- Link: https://arxiv.org/abs/2511.17671.
- One to five airline, chat or office tasks interleaved in one transcript, with simulated users (GPT-4.1-mini). The agent must infer which task a message belongs to. Checked by final state.
- Main topic is security: one user's instruction applied to another user's task. Success without an attack "remains stable through moderate concurrency but drops slightly" for GPT-4.1 (Section 5.2).
- Differs: many people, one job each, short tasks; not one person with many jobs.

## No Reset (arXiv 2611.41417 v1, 30 Nov 2026)

- Link: https://arxiv.org/abs/2611.41417.
- Up to 20 GAIA2 tasks or 40 SWE-Bench Pro tasks one AFTER another in one session, compared with a fresh session for each. Opus 4.6 and GPT-5.4 stay within 1.7 and 0.3 points of the fresh sessions on average; DeepSeek v4 Pro loses 5.9.
- Differs: tasks are never open at the same time and nobody follows up.

## What we take from these

- Keep the same-job control, cluster the statistics by conversation, and use more conversations than five to ten.
- Expect a small gap in finished work at ten jobs for a strong model (0 to 15 points), so a small first stage cannot measure it.
- Score finished files with code. Do not judge from logs alone.
- Compare with a simple fixed rule, not only with the agent's own management.

## Added 28 December 2026
- [MiniMax Code](https://arxiv.org/abs/2612.13801) (8 Dec 2026; section 4.3 and table 9 read). 24 coding and office tasks in separate sessions, through one coordinator chat, or batched in one shared chat, at 3 and 5 tasks at a time, with a fixed simulated user. Shared chat against own sessions on the same model: 15 and 15 of 16 pass-or-fail tasks at three, 13 and 15 at five. Also turns what the person must read into minutes. One run per setting. No equal-length control, no planted items, nothing on forgetting.
- [Trainee-Bench](https://arxiv.org/abs/2601.08173) (Jan 2026; load section read). Two to six office tasks at once. Gemini 3 Flash passed 50% with two and 36% with six; Claude Sonnet 4 and GPT-5.1 showed no clear link with load. Tasks are not also run alone.
- [JarvisBench](https://arxiv.org/abs/2608.14870) (Aug 2026; abstract and set-up read). An assistant above working agents, with one stream of work or two to three linked ones: can it answer the user about ongoing work, and does it ask when the user's judgment is needed? Unrelated jobs are not grouped.
- [Claw-Anything](https://arxiv.org/abs/2605.26086) (May 2026), [ClawMark](https://arxiv.org/abs/2604.23781) (Apr 2026) and [LifeArcBench](https://arxiv.org/abs/2612.26010) (Dec 2026; 12 models, 600 episodes, one shared set-up): many models in one fixed set-up, one task at a time. Abstracts and parts only.
- [PSI Bench](https://labs.scale.com/psi-bench), read again: shortens at 75% of each model's window (806,904, 744,445 and 845,416 tokens for Claude, GPT and Gemini), and all three recalled every planted fact afterwards. Set-up and model interact: GPT-6.3 Astra 52% in Codex and 67% in theirs, GPT-6.1 Terra 27% and 23%, Opus 5.5 28% in Claude Code and 36% in theirs.
