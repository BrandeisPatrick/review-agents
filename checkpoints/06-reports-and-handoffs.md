# 6. Does it still report clearly and hand over properly?

**Status:** proposed

<!-- locked part starts -->
**Cost:** the chats of checkpoint 4 are used again; about $8 for one extra comparison, before the card fee. **Owner:** no.

## Question
With ten jobs open, does the last message still tell the person everything they need, and does the agent still ask, go ahead and hand over when it should?

**Why here:** these are two of the five benchmarks. They use the chats of checkpoint 4 and need the readers checked in 2 and 3.

## Prediction
Last messages get worse by about 15 points: something that waits for the person is missing. Handoffs get worse by about 5 points, mostly needless questions.

## Test
- **Last messages:** what waits for the person and is not in the last message; and whether a reader who sees one reply can tell what happened, what to do, how sure the agent is, and any bad news.
- **Handoffs:** asks when it must, goes ahead when it can, the note holds every item the next step needs, a step that is too hard is noticed.
- Ten jobs open against padded, 30 jobs, three open models.
- One open model also runs without the line "The person may read only your last message", ten open and padded.

## Pass rule
Each of the two scores gets a verdict with the table of checkpoint 4. Both are labelled **exploratory**. Last messages carry a claim only if the readers passed in checkpoints 2 and 3. The comparison without the line is one model, once: it is described, not judged.

**Odds** for a 10-point loss: handoffs 71% to 96%; last messages 59% to 89%.

## What each result leads to
- **Go on** with any verdict.
- **Change:** none. The questions to the readers are fixed after checkpoint 3.

**Weak spot this exposes early:** both scores rest on few checks per job (two), and one of them on reader models.
<!-- locked part ends -->

## Set before the run
Not filled in: code version, models with versions, seeds, number of repeats.

## Result
Not run.

## Decision
Not made.

## Next
Not started.
