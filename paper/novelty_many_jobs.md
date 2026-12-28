# Many jobs in one conversation: closest existing work

Status: complete for this search, 28 Dec 2026. Each entry says how much of the paper was read. The ranking, the check of each part of the claim and the search log are at the end.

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
- https://arxiv.org/abs/2611.26346 , v1, 19 Nov 2026. Code: https://github.com/Viacol0916/ClonAct (MIT for the code; upstream benchmark data keep their own terms; generated task data and raw traces are not released).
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

## 4. ChainWorld (read: Sections 1 to 4.3)
- https://arxiv.org/abs/2606.21654 , v2, 19 Aug 2026 (Scale AI). 347 chains of 2 to 4 OSWorld desktop jobs with original graders; all jobs in one prompt, or revealed one at a time.
- Chain completion, one prompt vs one at a time (Table 1): GPT 5.5 .15 vs .31; Opus 4.7 .11 vs .17; Kimi 2.5 .05 vs .10; Gemini 3.1 Pro .03 vs .02. Single run.
- Jobs are done in sequence; no person who corrects; no matched run of each job alone.

## 5. LTM benchmark, "Beyond Prompts" (read: main text to Sec. 5 start, not the appendix)
- https://arxiv.org/abs/2409.20222 , NeurIPS 2024. Code: https://github.com/GoodAI/goodai-ltm-benchmark (MIT)
- Oldest design of this shape: one long chat, several tasks interleaved, a scheduler that prefers resuming a waiting task, and an isolated run of the same tasks as control.
- Jobs are memory quizzes (favourite colour, shopping list, jokes), 11 scenarios with 3 repeats. No tools, files or code. Messages mostly scripted, some generated from the agent's replies.
- Table 1 (out of 11), isolated vs 32k span: GPT-4 turbo 7.9 vs 5.2; Claude 3 Opus 8.3 vs 6.7; Gemini 1.5 Pro 7.4 vs 6.4. Cost about $7,200 for all runs.

## 6. AsyncTool (read: main text FULL)
- https://arxiv.org/abs/2605.27995 , v3 31 Aug 2026. 712 instances made of 2 or 3 tool-use tasks given together at the start; tool results come back late. 19 models, best 38.06 (GPT-4.1, Table 1). One-shot, no person. Going from 2 to 3 tasks drops Gemini 2.5 Pro from 42.56 to 32.44. No one-session-per-task control on the same tasks; the comparison is delayed vs immediate tools. Code: https://github.com/StoKou/repo-asynctool (MIT).

## 7. JarvisBench (read: FULL)
- https://arxiv.org/abs/2608.14870 , 14 Aug 2026 (NVIDIA). An always-on layer between a simulated user and 1 to 3 working agents. 20 single tasks and 10 projects of 2 or 3 linked workstreams. Asks whether the layer answers "how is it going" correctly and asks the user at the right time.
- Unrelated jobs were left out on purpose (App. A.3). No one-window vs one-session comparison. Useful measures: score gained per question asked of the user; status answers graded 0/1/2 against the true state at 25% and 75% of the run. The repository README says redistribution is not yet licensed.

## 8. ParallelPilot (read: study design and result table)
- https://arxiv.org/abs/2609.33113 . Human side: 16 developers, 6 tickets per project, 20 minutes, own multi-session workflow vs a supervision tool. Baseline: 4.19 of 6 tickets done, peak 2.31 agents at once, 0.272 tickets per minute (Table 1). 14 of 16 found switching sessions taxing.
- Shows what a real person with parallel sessions does; does not test one agent holding all jobs.

## 9. VendorOnboarding, "Remembering Is Not Being Right" (read: Sections 1 to 3.1, part of 3.2, App. A.5, captions of Tables 2, 11 and 16)
- https://arxiv.org/abs/2612.11030 , v1, 7 Dec 2026. Code: https://github.com/R0k1e/vendor-onboarding (MIT).
- Jobs: supplier, payment and risk cases handled by email under one written policy. Every required action has an exact reference, so scoring is by code.
- At once: about 100 open cases by day 14 of a simulated 14-day run, one session per run. The number of open cases (breadth) and the history behind each action (depth) are set by separate parameters.
- Turns and person: two turns per simulated day; supplier mail and requests from a colleague come from a fixed script that ignores what the agent does. Document requirements get revised and cases pause and resume.
- Control: each of 120 policy rules tested alone with one short case history; the weakest model gets 119 of 120. There is no run of each full case in its own session, and no length-matched filler run was seen in the parts read.
- Models: GPT-5.6 Terra, GLM-5.3 Flash, Claude Sonnet 5, Claude Opus 5, in four agent harnesses, three event scripts each (48 runs).
- Main numbers (Table 1): strict accuracy from 30.5% (Terra, OpenClaw) to 99.2% (Opus 5, Claude Code); Sonnet 5 in Claude Code 76.4%. $2.56 to $38.15 per run.
- Load effect (Table 2, Terra in Codex, one run per cell): actions never sent rise from 3.6% at the lightest load to 84.4% at the heaviest.
- Carried values go wrong more with longer case history, at both levels of open cases that could be tested (Table 16 caption).
- Not covered: jobs are three case types of one office process, not coding plus office plus email; no person who reacts, is vague or changes their mind; no comparison with separate sessions.

## 10. ORGWorld (read: Sections 1 to 3.2, 4.1, start of 4.2, 4.3(d), Table 6, App. H)
- https://arxiv.org/abs/2612.04464 , v1, 2 Dec 2026. 56 simulated nine-hour workdays, 106 tools, 15 scripted colleagues, simulated clock, checks by code. Two sample environments are viewable; the full set is promised, not yet released.
- At once: two tracks in one run, with the full conversation history sent every turn and no shortening (Section 4.1). One is routine office work that keeps arriving (about 6 events a day); the other is a project that only colleagues can complete.
- Control: yes, for both tracks. On 10 workdays, 6 models and 3 repeats, each track also ran alone in the same environment (Table 6).
- Main number: routine-work pass rate 42.2% alone vs 30.6% together; coordination 48.9% vs 48.3%. Most of the drop is one model (MiniMax-M3, 5.0 to 0.7 of 10), but the paper says the difference persists without it.
- Not covered: one load (two tracks); no coding; many scripted people, not one person who corrects or changes their mind; no planted-fact measure; no count of the person's messages.

## 11. Trainee-Bench, "The Agent's First Day" (read: abstract, Table 3 and the text around it)
- https://arxiv.org/abs/2601.08173 , v2, 2 Jun 2026. Workplace tasks that arrive as a stream, 2 to 6 at once (Table 3), with simulated colleagues who hold clues.
- Gives success by number of tasks. The text says some models, such as GPT-5.1, show no strong link between score and number of tasks. No one-task-alone column in Table 3.

## 12. FinEvo-Bench (read: the cross-scene section and its table)
- https://arxiv.org/abs/2608.06144 . Finance report tasks from 20 scenes, six tasks each, in shuffled streams. The same tasks also run with a fresh agent state per scene: scores 1.09 to 4.17 points higher when separated, but 0.02 to 0.12 more compliance issues per task (Table 6). Tasks run one after another; the control is per scene, not per job.

## 13. Leads checked and set aside
Abstract only unless stated.
- ArbiGraph, https://arxiv.org/abs/2607.20764 (abstract, introduction and parts of the results): 18 linked maths or Python-output problems, each also run alone. Accuracy falls 45.0, 35.6 and 11.0 points below what independent errors would predict. Linked puzzles, no person, no files. Code MIT.
- Multimodal Task Interference, https://arxiv.org/abs/2603.18425 : quiz questions after a history from another task, compared with a history from the same task. Close to a matched-history control, but no jobs.
- The Unreliable Progress Bar, https://arxiv.org/abs/2609.08589 : whether an agent reports progress on a single task truthfully; most deployed models lose accuracy mid-task. One task at a time.
- Passes Alone, Fails Together, https://arxiv.org/abs/2609.25396 : code patches from parallel agents tested alone and merged; 1 of 834 runs on mined Django pairs interfered, 97% on constructed tasks. No conversation.
- LongMINT (paper name MINTEval), https://arxiv.org/abs/2605.18565 : 15.6k memory questions over contexts averaging 138.8k tokens; seven systems average 27.9%. Questions about text, not jobs.
- Omission Constraints Decay, https://arxiv.org/abs/2604.20911 : rules lost over turns; a filler run of equal token length on two of 12 models. One task, no open jobs. A model for a length-matched control.
- EvolIF, https://arxiv.org/abs/2511.03508 : formatting instructions in chats with interleaved topics; no jobs.
- SWE-Together, https://arxiv.org/abs/2606.29957 (abstract and metric definitions): counts the corrections a simulated user has to send, one coding task at a time.
- BOBA-Bench, https://arxiv.org/abs/2611.02207 : 280 chains of 20 dependent coding requests; 95% of requests done one at a time vs 51% in chains. Sequential, not open together.
- MasDrift, https://arxiv.org/abs/2608.07556 : unauthorised actions when work is delegated; not about many jobs.
- CoworkerBench, https://arxiv.org/abs/2611.36650 : 100 office tasks, one workday each, with AI colleagues.
- DeepSeek "Exploring Super-agent Design", 1 Nov 2026 (two third-party summary pages only): about 20 work requests among about 300 messages in one chat, four designs, speed only; coding was simulated by a timer.

## 14. Classic work (abstracts or search summaries only)
- Conversation disentanglement: Kummerfeld et al., ACL 2019, https://aclanthology.org/P19-1374/ , 77,563 chat messages labelled with who replies to what. The older form of matching a message to its thread.
- Interrupted work: Mark, Gudith and Klocke, CHI 2008, https://www.ics.uci.edu/~gmark/chi08-mark.pdf . A later paper summarises it as faster work, no significant quality loss, more stress.
- Task switching at work: Czerwinski, Horvitz and Wilhite, CHI 2004, a week-long diary study, https://erichorvitz.com/taskdiary.htm .

## 15. Closeness ranking
| Rank | Work | Real jobs, code-checked | Open at once | Same chat, many turns | Corrections or changes | Each job also run alone | More than one load |
|---|---|---|---|---|---|---|---|
| 1 | Switch-SWE | yes, coding | 5 | yes | additions only | focus job only | no |
| 2 | ClonAct | yes, coding and office | 2 to 5 | yes | yes, scripted | 10 coding pairs only | partly |
| 3 | ORGWorld | yes, office | 2 tracks | yes, one per day | events, not one person | both tracks, on 10 of 56 days | no |
| 4 | VendorOnboarding | yes, email cases | up to about 100 | yes | scripted revisions | single rules only | yes |
| 5 | No Reset | yes, coding and assistant | 1 | one request per job | no | every job | sequence length |
| 6 | LTM benchmark | no, quizzes | 33 tests | yes | no | every test | text distance |
| 7 | Trainee-Bench | yes, office | 2 to 6 | stream | not checked | none seen | yes |
| 8 | AsyncTool | small tool tasks | 2 to 3 | one request | no | no | yes |

AOS-Bench (2610.33178) and CorpGen (2602.14229) also belong in this table; they are covered in separate notes.

## 16. Verdict
- The broad claim (no test holds several real jobs open in one multi-turn chat and compares with separate sessions) does not hold. Switch-SWE does this for one scored job out of five, and ORGWorld does it for two office tracks.
- The narrow claim, with every condition joined, was not contradicted by anything found. Most single conditions do have precedent:
  - several kinds of job open in one chat: ClonAct (mixed coding and office track)
  - corrections and changes of mind: ClonAct (scripted)
  - every job scored against its own separate run: No Reset (one after another), ORGWorld Table 6 (two tracks), LTM benchmark Table 1 (quizzes)
  - errors by number of open jobs: VendorOnboarding Table 2 (missed actions), Trainee-Bench Table 3 (success)
  - length-matched control: Omission Constraints Decay (one task)
  - counting what the person has to send: SWE-Together (corrections), JarvisBench (questions asked)
- Not found in any paper read: loss of planted facts plotted against the number of open jobs with a length-matched control; one reactive person across several open jobs of different kinds; every one of those open jobs scored against its own separate chat.

## 17. Search log (27 to 28 Dec 2026)
- Web search: 37 distinct queries completed (33 thorough, 4 standard), 9 or 10 links each. Three first attempts were cancelled and re-run.
- arXiv API: 10 topic queries, newest first, at most 25 each; 46 hits in total, counts below. One extra title look-up.
- Semantic Scholar citing papers: AOS-Bench has 1 (ComputeWise, https://arxiv.org/abs/2611.31027 , not relevant by title). The CorpGen look-up was refused (rate limit). Citing papers for MasDrift, Switch-SWE and the others were not obtained.
- Not searched directly: the OpenReview site, Hugging Face papers. They appeared only through web search.

arXiv queries (hits):
- `abs:"interleaved tasks" AND abs:agent` (8)
- `abs:"concurrent tasks" AND abs:benchmark AND abs:agent` (2)
- `abs:"multiple tasks" AND abs:"single conversation"` (0)
- `abs:"task switching" AND abs:"language model" AND abs:benchmark` (7)
- `abs:interleav* AND abs:tasks AND abs:session AND abs:agents, from May 2026` (9)
- `abs:"single session" AND abs:tasks AND abs:agent, from Jun 2026` (9)
- `abs:multitasking AND abs:agents AND abs:benchmark, 2026` (6)
- `abs:"unrelated tasks" AND abs:conversation, from 2025` (1)
- `abs:"multiple concurrent" AND abs:"personal agent"` (0)
- `abs:"cross-task" AND abs:"session" AND abs:"agent", from Jun 2026` (4)

Web queries (T = thorough, S = standard):
1. T: benchmark LLM agent multiple concurrent tasks in one conversation interleaved user requests vs separate sessions
2. T: arXiv 2026 benchmark interleaved tasks single session agent "session isolation" shared context cross-task interference multi-turn user simulator
3. T: always-on personal assistant agent benchmark dynamic task arrival parallel task management user adds tasks while others in progress
4. T: multi-task multi-turn agent benchmark "task switching" user returns to earlier task tool calling evaluation interleaved dialogue 2026 arXiv
5. T: "context pollution" OR "context contamination" between tasks coding agent same session vs fresh session per task benchmark SWE-bench sequential issues one conversation
6. T: LLM assistant message-to-task routing benchmark single chat thread many ongoing tasks "which task" thread routing conversation disentanglement agent 2026
7. T: human managing multiple coding agents parallel sessions vs single orchestrator agent study benchmark one conversation many tasks
8. T: asynchronous agent benchmark user interrupts mid-task adds new request changes requirement concurrent tasks LLM evaluation AsyncTool interruptible
9. T: Switch-SWE coding agents switching between unfinished tasks benchmark related work interleaving multiple issues same session
10. T: "one conversation" multiple projects agent benchmark interleaved user messages across projects cross-project leakage deliverables simulated user 2026
11. T: multi-intent multi-task conversation LLM degradation "tasks interleaved" "same context window" agent tau-bench combined tasks per conversation "compound" requests benchmark
12. S: LongMINT memory under multi-target interference long-horizon agent systems arXiv 2026
13. T: benchmark personal agent handles several unrelated tasks at once in one chat, user corrections and follow-ups, compare "isolated" vs "interleaved" task success "multi-task" persistent assistant November December 2026
14. T: papers citing Switch-SWE arXiv 2611.02017 task resumption interleaved unfinished tasks agents December 2026
15. T: office knowledge work agent benchmark multiple deliverables interleaved in one session multi-turn follow-ups "separate sessions" control "cross-task interference" 2026 arXiv
16. T: "single session" "multiple tasks" agent "concurrent user requests" orchestrator main agent delegates subagents benchmark user keeps chatting while background tasks run evaluation 2026
17. T: DeepSeek Harness "super-agent" design article November 2026 "cumulative" requests experiment subagent delegation one session many tasks Qiao
18. T: "always-on" personal agent single continuous interface concurrent tasks benchmark one session versus isolated sessions December 2026 arXiv
19. T: benchmark "topic switching" OR "task switching" OR "intertwined tasks" LLM agents multi-turn dialogue several goals simultaneously tool use "goal" stack user simulator parallel goals 2025 2026
20. T: "concurrent tasks" OR "parallel tasks" user interface study one agent vs multiple agent sessions developers managing parallel coding agents CHI 2026 controlled experiment attention
21. T: "multiple ongoing tasks" OR "several ongoing tasks" OR "concurrent projects" conversational agent benchmark user messages ambiguous reference which task LLM assistant evaluation 2026
22. T: MultiTask conversation benchmark LLM agent "task interference" "conversational history" task switch unrelated previous task degrade performance
23. T: chief of staff agent benchmark manage many workstreams delegated to sub-agents user changing requests evaluation LLM manager agent "workstreams"
24. T: persistent agent benchmark sequence of tasks without context reset "fresh" session baseline per task coding agent degradation "no reset"
25. T: GitHub benchmark "one long session" vs "session per task" Claude Code Codex multiple tasks interleaved evaluation orchestrator parallel tasks results
26. S: ChainWorld Siu 2026 arXiv OSWorld tasks composed sequences single-turn multi-turn delivery computer use agents benchmark
27. T: arXiv December 2026 benchmark agent juggling multiple open tasks one chat thread user simulator interleaves requests corrections office coding email "single thread"
28. T: "multi-task" "interleaved" user simulator agent benchmark "tasks per session" success rate drops number of concurrent tasks tau-bench retail airline multiple customers same conversation
29. T: personal assistant agent evaluation "parallel threads" OR "multi-threaded" conversation LLM benchmark tasks suspended resumed "task resumption" "suspend" memory 2026
30. T: OpenReview ICLR 2027 submission interleaved multi-task sessions agents context isolation benchmark concurrent user tasks persistent assistant
31. T: Anthropic OR OpenAI OR Google blog 2026 "one agent" manages many tasks single thread evaluation "separate sessions" orchestrator background agents quality comparison Claude Duet dots
32. S: conversation disentanglement large-scale corpus Kummerfeld 2019 ACL IRC Ubuntu message threads inter-annotator agreement F-score LLM disentanglement 2025
33. S: Mark Gudith Klocke 2008 cost of interrupted work more speed and stress; Rubinstein Meyer Evans 2001 task switching cost; Czerwinski 2004 diary study task switching interruptions
34. T: "AOS-Bench" OR "CorpGen" cited concurrent tasks agent benchmark follow-up "multi-horizon" "interleaved" user conversation personal agent November December 2026
35. T: agents "concurrent" work requests from coworkers same agent session vs isolated benchmark company environment messages arriving "in isolation" degradation 2026 (ORGWorld, Thinkingbox, ClawMark, TheAgentCompany multi-task)
36. T: agent benchmark planted facts constraints forgotten as number of open tasks increases same conversation length-matched control padding cross-task fact confusion 2026 arXiv
37. T: papers citing CorpGen multi-horizon task environments concurrent tasks simulated user corrections one agent versus isolated single-task baseline each task scored 2026
