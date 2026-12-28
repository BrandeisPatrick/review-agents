# Testing models as personal agents

Research project for one benchmark paper. Personal agents are always-on assistants that act for one person.

## Question
When one agent in one chat holds up to ten open jobs for one person, what gets worse, by how much and why: the work, its memory, its reports, its handoffs? And can it share a limited number of sessions among many jobs overnight?

## Status
**Proposed, 28 December 2026.** The goal is not approved, no model has been run and no money has been spent. Details and the next step: [HANDOFF.md](HANDOFF.md).

## Plan in short
- We build one open framework that works like an always-on assistant and plug models in through their APIs. We test models, not products.
- Five benchmarks run in it: ten jobs at once, forgetting (the lead result), clear last messages with one thing at a time, proper handoffs, overnight sessions.
- A scripted person follows up, corrects and changes their mind. Code scores the work wherever it can.
- Goal, budget and stop rule: [plan/GOAL.md](plan/GOAL.md). How it works: [plan/DESIGN.md](plan/DESIGN.md).

## Checkpoints
1. [Can we trust our own scoring?](checkpoints/01-scoring.md)
2. [Is each job fair when done alone?](checkpoints/02-jobs-alone.md)
3. [Is the ten-job comparison fair?](checkpoints/03-fair-comparison.md)
4. [Is more forgotten with ten jobs open? (lead result)](checkpoints/04-forgetting.md)
5. [Does our own shortening cause it?](checkpoints/05-cause.md)
6. [Does it still report clearly, one thing at a time, and hand over properly?](checkpoints/06-reports-and-handoffs.md)
7. [At how many jobs does the work break?](checkpoints/07-breaking-point.md)
8. [Can a model run the night better than a simple rule?](checkpoints/08-night.md)
9. [Does it hold for frontier models?](checkpoints/09-frontier.md)
10. [Do the numbers carry every claim?](checkpoints/10-claims.md)

1 to 3 are the first stage. How they work: [checkpoints/README.md](checkpoints/README.md).

## How to continue
If you are an agent, read in this order: [AGENTS.md](AGENTS.md) (rules), [HANDOFF.md](HANDOFF.md) (where we are and the next step), [plan/GOAL.md](plan/GOAL.md), [plan/RULES.md](plan/RULES.md), [plan/DESIGN.md](plan/DESIGN.md), the page of the current checkpoint, then the last ten lines of the [journal](log/journal.md). Nothing may be launched while the goal is only proposed.

## Layout
| Where | What |
|---|---|
| `AGENTS.md`, `HANDOFF.md` | Rules for agents and against drift; where we are, traps, access |
| `plan/` | `GOAL.md`, `DESIGN.md`, and one extra page, `RULES.md`: words, conditions, scores and analysis, locked together with the goal |
| `checkpoints/` | One page for each question: prediction, test, pass rule, result, decision, next |
| `log/` | [journal](log/journal.md), [runs](log/runs.md), [decisions](log/decisions.md). Only added to, never edited |
| `work/` | Code and data. Today: free calculations in `work/planning/`, the drift check, and [DATA.md](work/DATA.md): every data file, where it lives, public or private |
| `paper/` | Reading notes with sources. The manuscript lives in the owner's manuscripts repository |
| `.claude/skills/research/` | The owner's research skill, copied unchanged |
