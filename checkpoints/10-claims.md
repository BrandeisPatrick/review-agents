# 10. Do the numbers carry every claim?

**Status:** proposed

<!-- locked part starts -->
**Cost:** about $15 for the outside test (a rough guess), before the card fee. **Owner:** **yes:** read, edit and approve the text before it goes up.

## Question
Does each sentence of the paper say no more than its number, and does the framework run a test that is not ours?

**Why here:** it needs all results.

## Prediction
At least one claim must be made weaker.

## Test
- A fresh agent works out every number again from the logs.
- Each claim in the text is linked to one number.
- One outside test ([AssistantEval](https://github.com/ORO-AI/assistanteval)) runs in our framework with the core unchanged. This shows that the framework is general, not that our effect holds there.
- A new search for competing work. Two independent reviewers.

## Pass rule
- Every number comes out the same.
- No claim goes beyond its interval, its models or this framework; exploratory results are called exploratory.
- The outside test runs without a change to the core.
- No critical point of a reviewer is open.

## What each result leads to
- **Go on:** the owner decides on the upload.
- **Change:** weaken or remove the claim, never the rule. If the outside test needs a change to the core, the paper does not call the framework general.
- **Stop** if someone else has already answered the lead question: tell the owner.

**Weak spot this exposes early:** few people who label, and a lead result that many will expect.
<!-- locked part ends -->

## Set before the run
Not filled in: code version, models with versions, seeds, number of repeats.

## Result
Not run.

## Decision
Not made.

## Next
Not started.
