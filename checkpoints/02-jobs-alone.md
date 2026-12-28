# 2. Is each job fair when done alone?

**Status:** proposed

<!-- locked part starts -->
**Cost:** about $21; a full repair round about $16 more. Card fee included. **Owner:** only if it fails.

## Question
Can the models do each job alone, without finding it trivial, and do they follow the planted items then?

**Why here:** "forgotten with ten jobs open" means something only if the same item is followed when the job is alone. It is the cheapest paid step, and it shows the real price of a job.

## Prediction
Alone, frontier models pass about 80% of the checks and open ones about 60%. About 85% of planted items are followed. The likeliest failure: the jobs are too easy for frontier models.

## Test
- Each of the ten jobs alone: once on each of the three frontier models, twice on each of the three open models.
- The two reader models read 100 messages with a planted fault and 100 without. The picker model gets 100 agent messages with known answers.
- A fresh agent reads 100 real verdicts of the checkers in the full chats, 50 "forgotten" and 50 "followed", without seeing the verdict.

## Pass rule
- Checks passed are between 35% and 90% on average, for the frontier and for the open models separately.
- At least 60% of planted items are followed, for both groups separately.
- The same code runs all six models; only the adapter differs.
- The readers catch at least 90 of 100 faulty messages and wrongly flag at most 3 of 100 good ones. The picker gets at least 95 of 100 right. (Wrong picks are counted apart from the person's faults in checkpoint 1. They hit both sides alike.)
- At most 3 of the 50 "forgotten" and 3 of the 50 "followed" verdicts are wrong.

## What each result leads to
- **Go on** if all hold.
- **Change:** one repair round. It also covers any job that every model finishes fully or none finishes at all. Runs used for repair never count as results. A model under 25% is too weak: ask the owner about a replacement now; after this page the three open models are fixed.
- **Stop** if a mark still fails after the repair.

**Weak spot this exposes early:** ten kinds of job may not suit six models of very different strength.
<!-- locked part ends -->

## Set before the run
Not filled in: code version, models with versions, seeds, number of repeats.

## Result
Not run.

## Decision
Not made.

## Next
Not started.
