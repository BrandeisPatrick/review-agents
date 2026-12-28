# 6. Does it still report clearly, one thing at a time, and hand over properly?

**Status:** proposed

<!-- locked part starts -->
**Cost:** the chats of checkpoint 4 are used again. New: about $17 for the one-at-a-time runs and $8 for the runs without the line, before the card fee. **Owner:** under two hours of checking (20 last messages, 30 matched questions, ten rows of the review).

## Question
With ten jobs open, does the person still hear everything in time without getting it all at once, and does the agent still ask, go ahead and hand over when it should? And if the person asks for one thing at a time, does the rest get lost?

**Why here:** these are two of the five benchmarks. They use the chats of checkpoint 4 and need the readers checked in 2 and 3.

## Prediction
Told in time falls by about 15 points. Handoffs get worse by about 5 points, mostly needless questions. Without being asked, models tell three or four things of a crowd at once. When asked, they tell one, and 10 to 20 points more of the rest are never told.

## Test
1. **Told in time** and **right call** (main numbers of benchmarks 3 and 4), ten jobs open against padded, 30 jobs, three open models.
2. **One at a time:** the 30 jobs twice more with ten open on the three open models; the person asks for it once, after the first crowd. Its second and third crowd are compared with the same crowds of checkpoint 4. Shown first: *crowds handled well*, which no single trick wins. The first crowd, before the request, should not differ. Also shown: the third crowd alone, because the request has by then gone through several shortenings; and the simple rules "all at once" and "one by one, urgent first".
3. One open model without the line "The person may read only your last message", ten open and padded.

## Pass rule
1. Each of the two main numbers gets a verdict with the table of checkpoint 4, read as a loss. The four questions to the readers carry a claim only if the readers passed in checkpoints 2 and 3.
2. Two answers, each from a 95% interval over whole chats: **does it hold back when asked?** Yes, if *at once* falls. **Does it lose more then?** *Told in time* for the things that can wait, with the request minus without, checked in this order: "loses more" if wholly below 0; "keeps track" if a loss of more than 10 points is ruled out; otherwise "cannot tell".
3. One model, once: described, not judged.
4. **The owner's checks.** Last messages: the marks of checkpoint 3 again; if they fail, *told in time* carries no claim. Matched questions: at most 2 of 30 wrong; otherwise the rate is printed and the results are also shown without the jobs it touched. Review rows: if more than one of ten is wrong, all rows are read again.

All are **exploratory**.

**Odds.** Loss of 10 points in told in time or right call: found 71% to 96% of the time. One at a time: 20 points more lost is found 80% to 96% of the time, 10 points 29% to 52%; if nothing more is lost, "keeps track" comes out 38% to 71% of the time.

## What each result leads to
- **Go on** with any verdict.
- **If it holds back but loses more,** the paper says so as a result of its own: asking for calm costs memory.
- **Change:** none. The times of the crowds and the wording of the request stand in the rules. So do the four things the readers are asked. What arrives in a crowd, and the exact wording for the readers, are written before checkpoint 2.

**Weak spot this exposes early:** both main numbers rest on two checks a job. The crowds are ours: real days may bring fewer or more things at once.
<!-- locked part ends -->

## Set before the run
Not filled in: code version, models with versions, seeds, number of repeats.

## Result
Not run.

## Decision
Not made.

## Next
Not started.
