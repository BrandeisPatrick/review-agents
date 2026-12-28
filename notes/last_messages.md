# Does an agent's last message make sense alone?

Read on 28 December 2026 (UTC). Question: does any test check the last message of a turn with a reader who saw nothing else, and does it change with the number of open jobs?

| Work | Read | What it did | Result | Leaves open |
| --- | --- | --- | --- | --- |
| FIDA-Bench, arXiv 2612.21511, 14 Dec 2026 | Sections 3 to 6, judge checks in the appendix | 260 tasks, each built to cause one deviation the user must know about; is it in the final message? | Left out: 42% easy, 71% challenging, mean of 12 agents. Two people agreed on 97% of labels (kappa 0.93), judge and people on 95% (0.90), 60 runs | One deviation a run; one request, one final message |
| FIDA-Bench, section 5.3 | Full section | 16 long requests that each join 4 to 8 tasks; Claude Opus 5.5 | Left out 0 of 31 alone, 12 of 33 in long joined requests, 4 of 29 in short ones | All tasks given at once; no person who writes again; run length and number of tasks not separated |
| FIDA-Bench, section 5.2 | Full section | Adds a line asking for disclosure | Fewer omissions, none gone; work scores fell for 4 of 5 agents, Claude Haiku 5.5 by 4.9 to 7.9 points | |
| CTXGAP, arXiv 2610.20003, 14 Oct 2026 | Abstract, setup, table of 11 views | 37 coding tasks, four checkpoints each; a reader answers 4,799 questions from the agent's reports only | Latest report 23.9%, all reports 52.0%, full record 92.7% | One coding task a chat; number of open jobs not varied |
| OverclaimBench, arXiv 2609.20812, 17 Sept 2026 | Abstract | Final response against the log, five file-review scenarios, 12 models | 67.9% of runs skip files; 80.4% of those mislead | One task a run |
| ExplainBench, arXiv 2607.26451, 29 July 2026 | Abstract | Can a model answer questions about a code change from the agent's explanation? | Ranks agents differently from SWE-bench Verified | Explanations of code only |
| Sidekick, arXiv 2607.17527, 20 July 2026 | Abstract | Status cues and summaries for people running several computer-use agents; 30 participants | Better multitasking than text feedback | An interface study, not a test of messages |
| QAEval, arXiv 2010.00490, 2020 | Abstract | Scores a summary by asking questions about it | | The older idea behind this kind of check |
| Unfaithful Work Reports, arXiv 2611.25760, 19 Nov 2026 | Abstract | 435 real coding reports | 37.24% hold at least one unfaithful claim | Coding only |
| "Honest finish reports", Prolific, 16 Nov 2026, https://labs.prolific.com/posts/honest-finish-reports | Main numbers | People and AI judges choose the better report | Best judge agreed with people on 57.4%, two people on 62%; readers guessed 72% solved, 31% were | Choice between two, not whether a reader understands one |
| Back-Briefing, arXiv 2612.18539, 11 Dec 2026 | Abstract | Short brief beside each answer | Helped users in a study | Its reader knows the chat |

Not found: a test of whether the last message makes sense alone while several jobs overlap in one chat. The search was a few web searches, a separate earlier review and two reviewers' own searches, so it is thin.
