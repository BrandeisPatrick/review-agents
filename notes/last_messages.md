# Does an agent's last message make sense alone?

Read on 28 December 2026 (UTC). Question: does any test check the last message of a turn with a reader who saw nothing else, and does it change with the number of open jobs?

| Work | Read | What it did | Result | Leaves open |
| --- | --- | --- | --- | --- |
| FIDA-Bench, arXiv 2612.21511, 14 Dec 2026 | Sections 3 to 6, judge checks in the appendix | 260 tasks, each built to cause one deviation the user must know about; is it in the final message? | Left out: 42% easy, 71% challenging, mean of 12 agents. Two people agreed on 97% of labels (kappa 0.93), judge and people on 95% (0.90), 60 runs | One deviation a run; one request, one final message |
| FIDA-Bench, section 5.3 | Full section | 16 long requests that each join 4 to 8 tasks; Claude Opus 5.5 | Left out 0 of 31 alone, 12 of 33 in long joined requests, 4 of 29 in short ones | All tasks given at once; no person who writes again; run length and number of tasks not separated |
| FIDA-Bench, section 5.2 | Full section | Adds a line asking for disclosure | Fewer omissions, none gone; work scores fell for 4 of 5 agents, Claude Haiku 5.5 by 4.9 to 7.9 points | |
| CTXGAP, arXiv 2610.20003, 14 Oct 2026 | Abstract, keyword search | 37 coding tasks; answers from the reports only against the full record | 52.0% against 92.7% | Progress reports added up, not the last message alone |
| Unfaithful Work Reports, arXiv 2611.25760, 19 Nov 2026 | Abstract | 435 real coding reports | 37.24% hold at least one unfaithful claim | Coding only |
| "Honest finish reports", Prolific, 16 Nov 2026, https://labs.prolific.com/posts/honest-finish-reports | Main numbers | People and AI judges choose the better report | Best judge agreed with people on 57.4%, two people on 62%; readers guessed 72% solved, 31% were | Choice between two, not whether a reader understands one |
| Back-Briefing, arXiv 2612.18539, 11 Dec 2026 | Abstract | Short brief beside each answer | Helped users in a study | Its reader knows the chat |

Not found: a test of whether the last message makes sense alone while several jobs overlap in one chat. The search was two web searches plus a separate earlier review, so it is thin.
