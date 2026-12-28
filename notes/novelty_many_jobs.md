# Many jobs in one conversation: closest existing work

Status: IN PROGRESS (partial notes, 28 Dec 2026)

Question: does any existing test take several real jobs (checked by code or files), hold them open at once in one continuous conversation with a person who follows up, corrects and adds jobs, and compare that with one session per job on the same jobs?

## 1. Switch-SWE (read: FULL)
- https://arxiv.org/abs/2611.02017 , v1, 1 Nov 2026. Code and data: https://github.com/Miraclecsc/Switch-SWE (MIT for original code; upstream sources keep their own licences).
- Jobs: 200 real multi-stage repair tasks from 19 Python repositories, rebuilt from issue, pull-request and review histories.
- At once: 5 (1 focus job + 4 other unfinished jobs from the same repository), each with its own checkout, in "one continuous agent conversation per run".
- Turns: multi-turn. Median 22 requests, 15 workspace switches, 3 returns to the focus job per switched session (Table 6).
- Person: scripted fixed messages, not reactive. Later requests add to earlier ones and never replace them (App. C.3).
- Control: yes. The same focus job, same messages, same order, alone in its own session (Eq. 3).
- Score: hidden tests on the final focus patch only. The four other jobs are not in the score.
- Models: 7 model/harness pairs, each task run once per condition.
- Main number: focus-job resolution falls 11.5 points on average, range 6.0 to 15.0 (Table 1). Claude Opus 5 (medium, Claude Code) 53.5 to 41.5. Unrelated-directory interruptions hurt more (14.9) than nearby ones (8.1) (Sec. 4.2).
- Fix tested: routing history by task plus per-task state notes raises switched score by 5.5 to 15.5 points on two models (Table 3).
- Not covered: every message names the job's folder, so no message-to-job matching; no corrections or changes of mind; one fixed load (5); requests are handled one after another; coding only; no reporting measure; no length-matched padding control.

## 2. "Context as a Resource" / ClonAct (read: FULL)
- https://arxiv.org/abs/2611.26346 , v1, 19 Nov 2026. Code: https://github.com/Viacol0916/ClonAct (licence: see below).
- States the same motivation: users open separate sessions by hand, watching many of them exhausts attention, so an always-on personal agent should sit behind one continuous window (Sec. 1).
- Jobs: real, checked by code only (repository tests, database hashes, app state; no AI judge). Three sets:
  - Synaptic-Bench-150: 150 short episodes from SWE-bench Verified, SWE-Interact, Ambig-SWE, CooperBench, Gaia2, MCPMark; office 45, coding 55, mixed 50 (Table 6).
  - AppWorld-Micro-30: 30 pairs of small app errands.
  - Synaptic-Stream-60: 3 streams, each 20 jobs (3 coding, 11 app writes, 6 look-ups) inside 240 events with chatter, duplicates, 2 tested amendments and 16 status checks.
- At once: mostly 2, up to 5 in one track (H-4); 20 jobs arrive over a few minutes in each stream.
- Turns and person: multi-turn, with side questions, amendments, goal reversals, status checks. All scripted; amendments fire at fixed tool-call counts so every system is interrupted at the same point.
- Messages carry no job label: the system must decide which job a message belongs to.
- Compares ways to run one window: one flat session, session with helper agents, agent team, router with workers, and their own design.
- One-session-per-job control: only partial. An "undisturbed" single-task run exists for the 10 true-conflict coding pairs only (18/20 features, 9/10 pairs; Table 2b). No such control for office, mixed or stream sets, and no person running parallel sessions.
- Main numbers (DeepSeek-V4.1-Flash): 150 episodes: flat session 66.0%, helpers 68.7%, team 60.0%, router 72.0%, theirs 74.7% (Table 1). Mixed track with a "read-only" remark about another job: flat session 33.3%, theirs 91.7%. Mean status-check wait 28.3 s flat vs 7.3 s theirs. Stream at high load: flat 90.0% done, neutral helpers 66.7%, theirs 95.0% (Table 14).
- Models: DeepSeek-V4.1-Flash, Qwen3.8-Flash, GPT-6-Luna. Mostly one run; three runs on one 10-pair track.
- Not covered: no curve by number of open jobs, no planted-fact forgetting test, no reactive person, no vague person beyond clarification tracks, no count of messages the person must send, no handoff or overnight scheduling.

## 3. No Reset (read: main text FULL, appendix not read)
- https://arxiv.org/abs/2611.41417 , v1, 30 Nov 2026 (Meta Superintelligence Labs). Page: https://romainfrog.github.io/no-reset/ . No code or data licence found in the text.
- Jobs: real, unchanged graders. GAIA2 Search (160) and Execution (95) in 20 sequences of 4 to 20 jobs; SWE-Bench Pro, 420 issues in 11 sequences of up to 40.
- At once: 1. Jobs come one after another in one session; each ends before the next starts. No job is left open and resumed.
- Turns and person: one request per job, no follow-ups, corrections or simulated person.
- Control: yes, for every job. Each job also runs in its own fresh session with the same grader ("sequential gap" = sequential minus independent).
- Models: Opus 4.6, GPT-5.4, DeepSeek v4 Pro; 5 runs per GAIA2 job, 3 per SWE-Bench Pro job; sequence-level bootstrap intervals.
- Main numbers (Sec. 4.1): Opus 4.6 and GPT-5.4 stay within 1.7 and 0.3 points of separate sessions on average; DeepSeek v4 Pro loses 5.9. Success in all repeat runs falls in 8 of 9 model and setting pairs. With a 1M window all three get worse on SWE-Bench Pro: -4.3 (GPT-5.4), -7.1 (Opus 4.6), -15.1 (DeepSeek) (Sec. 4.3).
- Meaning: merely sharing a session across finished jobs costs strong models little. A test of open, interleaved jobs has to separate that effect from the cost of switching.
- Pilot warning: in a badly set up container, agents learned from early jobs to read hidden commit history and copied the answers; separate runs never showed this (Sec. 6).

## 4. ChainWorld (read: search summary and the description in No Reset only)
- https://arxiv.org/abs/2606.21654 , June 2026 (Scale AI and others). 347 chains of 2 to 4 OSWorld desktop jobs with original graders; all in one prompt, or revealed one at a time. Best chain completion 31% (summary). Jobs are sequential; no person who corrects.
