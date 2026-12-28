# 8. Can a model run the night better than a simple rule?

**Status:** proposed

<!-- locked part starts -->
**Cost:** about $4, before the card fee. **Owner:** no.

## Question
With 20 jobs, 5 slots and a sleeping person, does a model finish more jobs by morning than "first come, first served, park what is stuck"?

**Why here:** it needs only the night built in checkpoint 1 and none of the results above.

## Prediction
Better than first come, first served; not shown to be better than the same rule with parking.

## Test
Ten nights on each of the three open models, the same nights for all. Shown beside them: both rules, shortest job first, and the best possible plan. Also counted: attempts to break the cap, slots idle or spent on stuck jobs, facts lost in handoffs, needless and missed wake-ups, the morning report.

## Pass rule
Jobs done by morning minus the parking rule, average over the models: **better** if the 95% interval lies above zero, **worse** if below, otherwise **not shown to be better**. Exploratory.

**Odds:** a model that gains half of what "shortest first" gains (1.3 jobs a night) is found better 72% to 99% of the time.

## What each result leads to
- **Go on** with any verdict.
- **Change:** none. The nights are fixed before the first run.

**Weak spot this exposes early:** the test may reward one trick, doing short jobs first. That rule therefore stands beside every score. Only two of twelve settings tried leave 3 jobs of room above the parking rule, and the paper says so.
<!-- locked part ends -->

## Set before the run
Not filled in: code version, models with versions, seeds, number of repeats.

## Result
Not run.

## Decision
Not made.

## Next
Not started.
