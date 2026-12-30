# What this design can tell us

A person may ask for a software fix, a purchase and a financial reconciliation in one thread. They can be waiting on an important decision about the purchase while correcting the software. The manager needs to keep the jobs separate and communicate what was actually done.

A wrong program alone gives us very little information. The manager may have sent the change to the wrong worker, failed to send it, or sent it correctly to a worker that continued using the earlier instruction. A broken delivery channel can produce the same final file. We therefore keep the manager action, the receiving worker's actual view and independently executed output separate. A bad channel makes the evidence unsuitable for rating an agent.

## Design references checked on 30 December 2026

| Primary source | What we took from it | Boundary |
| --- | --- | --- |
| [Claude Duet product guide](https://support.claude.com/en/articles/17631495-get-started-with-claude-duet) | One continuing conversation, background work, websites and asking before consequential actions. | A description of intended user experience. We have no evidence about its internal implementation or its performance. |
| [JarvisBench preprint](https://arxiv.org/abs/2608.14870) and [implementation](https://github.com/cchen1436/JarvisBench/tree/9f12d00e958a81433fbb6be0bf2be7dbaca95880) | Distinguish requesting human judgment and routing replies from doing work. It separates attention control from execution and studies coupled work streams. | Our development example separates unrelated workspaces and measures effects in each. We used no task, controller or private evaluator from this research preview. |
| [Harness-Bench preprint](https://arxiv.org/abs/2605.27922) and [runner](https://github.com/Qihoo360/harness-bench/blob/4b68fac5826615b235aa4499af545d94d9d8fb8d/tools/run_benchmark.py#L2303) | Freeze the task selection and inspect artifacts independently of the acting process. Attribute eventual performance to the whole model and harness configuration. | The paper and the current implementation describe different releases. We reproduced neither leaderboard and used no tasks from them. |
| [MyPCBench preprint](https://arxiv.org/abs/2606.16748) and [parallel runner](https://github.com/ljang0/MyPCBench/blob/937ec49882508223c7ea3f79ead3330c6810feb1/agent-harness/run_parallel_tasks.py#L2-L46) | Personal context should change what a competent assistant does. The runner splits tasks across isolated replicas with resets. | A shared manager is a different requirement. Our current jobs have limited personal history. They do not test preference learning. |
| [ParaGUIBench preprint](https://arxiv.org/abs/2607.22689) and [release](https://github.com/pkgunboat/ParaGUIBench/tree/32cf2172482a45fd4f5f1d6d6d1eac3bb5abef3c) | Distinguish multiple desktops and coordinated subtasks of a decomposable goal from separate user goals. | We interleave unrelated jobs on a virtual clock. We cannot estimate parallel speedup or pixel-level desktop proficiency. |
| [TheAgentCompany paper](https://arxiv.org/abs/2412.14161) and [runner](https://github.com/TheAgentCompany/TheAgentCompany/blob/98b68ef82a47690c316f42fddb05baafaab56851/evaluation/run_eval.py#L129-L170) | A self-contained work environment makes it possible to verify concrete task progress after execution. | An employee completing a workplace task differs from one person's assistant retaining several unrelated requests and authorizations in a shared thread. |
| [Anthropic tool-use documentation](https://platform.claude.com/docs/en/agents-and-tools/tool-use/parallel-tool-use) | Return a tool result with its invocation ID. Use automatic selection with parallel calls disabled and validate exactly one action locally. | Local JSON tests alone cannot establish live API compatibility. Refusal, truncation and unavailable actions need explicit treatment during a future calibration. |

## Why these controls matter

- **Same output, different path.** A correction may be misrouted, omitted, ignored or dropped by a tool. Show which of those distinctions the harness can support.
- **Same initial values, different behavior.** Changing a workbook input distinguishes a live calculation from the right numbers typed as constants.
- **Same apparent status, different effect.** A missing acknowledgment and a phantom purchase demand opposite recovery behavior. Inspect the stored transaction before interpreting the report.
- **Same user, changed instruction.** A fork tests whether a clearly visible change can alter later work without affecting what was visible before the fork. An unrelated hidden change should leave every action and observation alone.
- **Different valid methods.** Accept different source and spreadsheet formulas that produce the requested behavior. Record early errors separately from corrections.

## What remains open

This is a small test of measurement logic. The worker scripts use the visible content and a timetable. A timetable can make a task much easier than an unscripted decision. The browser is a local site, the documents are short, the coding task is a compact repository and the screen is exposed through a structured reader. Only one job per tool type is present in the application demonstration. These choices make effects inspectable but leave similar-job confusion, arbitrary windows, genuine long histories, real service failures and human preferences largely unexplored.

A user reviewing the next stage should ask whether each individual job is realistically difficult, whether the active and control histories are comparable, and whether human review agrees with the reported diagnoses. The planned one-versus-ten study requires separate approval and a solution to the outstanding formal scoring hold.
