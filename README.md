# One framework to test any model as a personal agent

Research project for one **benchmark paper**. Personal agents are always-on assistants that act for one person. We build one open framework that works like them, plug models in through their APIs, and measure what gets worse when one chat holds up to ten open jobs. We test models, not products.

**If you are an AI agent, read in this order:** [AGENTS.md](AGENTS.md) (rules), [HANDOFF.md](HANDOFF.md) (where we are and the next step), the goal, the rules of scoring, the design, the page of the current checkpoint, then the last ten lines of the journal.

| Where | What |
|---|---|
| [AGENTS.md](AGENTS.md) | Rules for every agent, and the rules against drift |
| [HANDOFF.md](HANDOFF.md) | Where we are, next step, what not to do, traps, what still runs, access |
| [plan/goal-v1.md](plan/goal-v1.md) | The goal. The approved file with the highest number counts |
| [plan/rules-v1.md](plan/rules-v1.md) | Words, conditions, scores and analysis. Locked together with the goal |
| [plan/design.md](plan/design.md) | How the study works, how the framework is built, models, odds, risks |
| [checkpoints/](checkpoints/README.md) | One page for each research question: prediction, test, pass rule, result, decision |
| `log/` | [journal](log/journal.md), [runs](log/runs.md), [decisions](log/decisions.md). Only added to, never edited |
| `work/` | Code and data. Today: free calculations in `work/planning/` and the drift check |
| [paper/](paper/README.md) | Reading notes with sources, and where the manuscript will live |
| `plan/old/` | Replaced plans, kept for the record |

Status is in HANDOFF.md only.
