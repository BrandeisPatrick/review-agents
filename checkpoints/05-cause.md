# 5. Does our own shortening cause it?

**Status:** proposed

<!-- locked part starts -->
**Cost:** about $22, before the card fee. **Owner:** only if no rise is left without shortening.

## Question
How much of the rise goes away when the chat is never shortened?

**Why here:** before the most expensive step. If our shortening causes the rise, frontier runs would mostly test our summaries, not the models.

## Prediction
More than half of the rise goes away. Most misses in checkpoint 4 are "lost in shortening".

## Test
- The same 30 jobs on two open models without shortening: twice with ten jobs open, twice padded.
- Each miss in checkpoint 4 gets one cause, as the rules of scoring say: not reached, lost in shortening, lost in a handoff, wrong job, wrong in its own notes, not recalled, recalled but not used.

## Pass rule
Two separate answers, each with a 95% interval, on the same two models:
1. **Is a rise left without shortening?** Verdicts as in checkpoint 4.
2. **Did shortening add to it?** Yes, if the interval of (rise with shortening minus rise without) lies above 0 in both counts. Only shortened chats can have gone jobs, which favours "yes"; so the result is also shown without the rule for gone jobs. The prediction holds if the estimate is more than half of the rise.

If neither answer is clear, the cause is **unknown**, and the paper claims the rise only "in this framework".

**Odds:** a rise left of 10 points is found 60% to 92% of the time. A fall from 20 to 5 points is seen 71% to 96% of the time, from 10 to 0 43% to 82%, from 10 to 5 only 16% to 27%. So a clear answer needs a large rise.

## What each result leads to
- **Go on** with any answer; it changes what the paper may say.
- **Ask the owner** if shortening added to the rise and "no 10-point rise" is left without it: the paper is then about how assistants shorten long chats, and frontier runs may not be worth their price.

**Weak spot this exposes early:** the likeliest objection of any reviewer: "your framework caused this".
<!-- locked part ends -->

## Set before the run
Not filled in: code version, models with versions, seeds, number of repeats.

## Result
Not run.

## Decision
Not made.

## Next
Not started.
