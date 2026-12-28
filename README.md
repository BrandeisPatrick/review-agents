# One framework to test any model as a personal agent

Research project for one **benchmark paper**. Personal agents are always-on assistants that act for one person. We build one open framework that works like them, plug models in through their APIs, and measure what gets worse when one chat holds up to ten open jobs. We test models, not products.

## Status

| | |
|---|---|
| Stage | **Planning. Nothing has been run and no money has been spent.** |
| Plan | Reviewed by two independent reviewers. **Not yet approved by the owner.** |
| Next step | The owner decides on the goal, Stage 1 and the open questions at the end of [PLAN.md](PLAN.md). |
| Not allowed yet | Model calls, judge calls, benchmarks, new data, rented machines, spending. |
| Updated | 28 December 2026. Newer entries are in [LOG.md](LOG.md). |

## Read in this order

1. [AGENTS.md](AGENTS.md): how to pick up this work, what you may do now, what needs a yes. **Start here if you are an AI agent.**
2. [PLAN.md](PLAN.md): question, five benchmarks, models, statistics, cost, stop rules, open decisions.
3. [DESIGN.md](DESIGN.md): how the framework is built, file by file, with a build order and a test for each part.
4. [LOG.md](LOG.md): dated record of what was done and found, failures included.

## What is where

| Folder | Holds |
|---|---|
| `notes/` | Reading notes on public papers, tests, data sets, models and rules. Each says how the source was read. Start with `closest_work.md` and `frameworks.md` |
| `planning/` | Free calculations. No model calls, no data. **Current:** `menu.py` (cost of each model and stage), `many_models.py` (odds; takes about 4 minutes), `schedule.py` (order of the 60 messages), `nights.py` (overnight test), `prices.json`. `cost.py` and `budget.py` feed `menu.py`. **From an earlier plan with two models, kept for the record:** `power.py`, `power_items.py`, `verdicts.py`, `handoff.py`, `last_message.py` |
| `framework/`, `benchmarks/`, `tests/` | Do not exist yet. See the build order in DESIGN.md |
| `GOAL.md` | Does not exist yet. Written only when the owner approves the goal |
