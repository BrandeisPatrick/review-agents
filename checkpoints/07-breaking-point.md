# 7. At how many jobs does the work break?

**Status:** proposed

<!-- locked part starts -->
**Cost:** about $16, before the card fee; nothing if ten jobs are as good as one. **Owner:** no.

## Question
Is the finished work with ten jobs open as good as with one chat per job, and if not, where does it break?

**Why here:** it uses the runs of checkpoint 4 and adds only 3 and 6 open jobs.

## Prediction
Three jobs are as good as one. The work breaks between six and ten.

## Test
- Checks passed at the end, ten jobs open against alone, 30 jobs, three open models.
- If ten is not as good as one: 3 and 6 jobs open, once each, filled to the length of a ten-job chat, against padded.
- Also counted: how many messages the person has to send for each finished job.

## Pass rule
Checked in this order, on the loss in checks passed:
1. **As good:** the 95% interval rules out a loss of more than 10 points.
2. **Worse:** the whole interval shows a loss.
3. **Cannot tell:** anything else.

**Breaking point:** the smallest of 3, 6 and 10 where the job does worse than padded and the estimated loss is 10 points or more. Exploratory.

**Odds** at ten jobs: no true loss is called "as good" 87% of the time, a loss of 10 points "worse" 85%, a loss of 5 points each of the three about a third of the time. At 3 or 6 jobs a true loss of exactly 10 points is named the breaking point at most half of the time.

## What each result leads to
- **Go on** with any verdict. If ten jobs are as good as one, the paper says "no break up to ten".
- **Forgetting without worse work,** or the other way round, is reported side by side: the lead result then matters less, and the paper says so.

**Weak spot this exposes early:** forgetting facts and doing bad work are not the same thing.
<!-- locked part ends -->

## Set before the run
Not filled in: code version, models with versions, seeds, number of repeats.

## Result
Not run.

## Decision
Not made.

## Next
Not started.
