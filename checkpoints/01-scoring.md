# 1. Can we trust our own scoring?

**Status:** proposed

<!-- locked part starts -->
**Cost:** free. **Owner:** only if it fails.

## Question
Does our code say "followed" when an item was followed, "forgotten" when it was forgotten, and nothing else?

**Why here:** every result is a count made by this code. If it is wrong, nothing later means anything.

## Prediction
The first version gets about one case in ten wrong, more often by rejecting correct work than by missing a fault. It passes after one repair.

## Test
Scripted stand-ins take the place of a model, on ten jobs with 60 planted items.
1. **Perfect agent:** follows everything within a model's limits (summary, notes, helpers, calls). **Do-nothing agent.**
2. **Faults:** one run for each planted item that breaks only this item: value gone, old value used, partner job's value used, or asked for again.
3. **Other correct ways:** for each job one correct solution with other wording, order and route.
4. **Known gap:** made-up results with a rise of 0 and of 10 points go through the whole analysis.
5. **Things the person must hear:** 60 written last messages that tell a thing, leave out what is needed to act on it, or only say that more is waiting. Four stand-ins for a crowd: tells all at once; four short replies in one turn; one by one, urgent first; tells the urgent one and forgets the rest.
6. **Scripted person:** 150 replies to written agent messages, with the right card line given. **Night:** 1,000 simulated nights.
7. A new search for work that already answers the lead question.

Faults and other correct ways are written by a helper agent that has not seen the checkers.

## Pass rule
- The perfect agent gets full marks, alone and with ten jobs open; the do-nothing agent gets zero.
- All 60 faults are caught and given the right kind. All ten other correct solutions get full marks.
- False alarms stay at or below 4%, also when chats differ a lot. (Right analysis: 2% to 3%. One that ignores that ten jobs share a chat: 7% to 9%.) The 10-point rise is found at least 80% of the time.
- At most one of the 60 messages is judged wrongly. Only the stand-in that goes one by one, urgent first, handles its crowds well.
- The person makes at most one fault in 150 replies.
- The best overnight plan beats the parking rule by at least 3 jobs of 20 on average. (The free simulation gave 3.3, so this mainly shows that the night was built correctly.)

## What each result leads to
- **Go on** if all hold.
- **Change:** repair, then test with new faults and new correct solutions.
- **Stop** if the second set also fails, or if the search finds the question answered. Tell the owner which kinds of item code cannot score.

**Weak spot this exposes early:** our own limits could make full marks impossible with ten jobs open. The perfect agent shows only that they are *possible*, not that a model is not pushed into forgetting; that is checkpoint 5.
<!-- locked part ends -->

## Set before the run
Not filled in: code version, models with versions, seeds, number of repeats.

## Result
Not run.

## Decision
Not made.

## Next
Not started.
