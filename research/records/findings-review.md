# What the completed records establish

30 December 2026 NY · [Inspection plan](diagnostic-plan.md) · [Original results](../../work/delegation/RESULTS.md) · [Recovery](../HANDOFF.md)

These are retrospective checks of the existing engineering examples and simulation records. Phase 1 evaluation is held. Original study 01 failed its first attempt. This investigation uses the Phase 2 questions on the evidence available so far. No model has been evaluated and no one-versus-ten effect has been estimated.

## Why the final result can be misleading

The revised engineering set has two synthetic workloads with the same 17 interventions in each. In each workload, set aside its three deliberate infrastructure faults and compare the 14 interpretable cases two at a time. Fourteen cases make 91 unordered pairs. The three reference variations are separate.

| Evidence retained | Distinct profiles among 14 | Pairs with the same profile | Of those, pairs with different full diagnoses |
| --- | ---: | ---: | ---: |
| Correct final code, order count, correct final sheet values | 3 | 48 | 47 |
| Those three plus whether the sheet recalculates correctly | 4 | 39 | 38 |
| All 14 existing fields | 13 | 1 | 0 |

Each row holds separately in each workload. The one remaining equal pair consists of two valid implementations. These are comparisons of specified fields. Binary correctness can mask differences in raw files. Adding fields creates opportunities to distinguish cases by construction. The cases deliberately vary those fields, pairs share records, and both workloads repeat a script design. The table cannot estimate accuracy on new jobs.

In each workload, four copies of the same wrong program behavior had three different destinations for the correction, counting failure to send. Adding the programmer's visible history separated all four paths. The actual transport record confirmed the lost delivery. Both correctly addressed cases looked identical to the manager at the relay decision. In each workload their manager histories differed by the last decision before submission and still differed at the end. The prefix checks used the correction boundary of each workload separately. Two other conversations corrected a bad first submission and therefore did not enter the four final errors in either workload.

## What happened during approval waits

There were 35 matched requests followed by a grant. Two other conversations had no grant. Both other jobs had an action in 33 of the 35 windows, including six cases with injected failures. Those six receive no agent scores.

| Interpretable windows | Total | Both active | Timely correct balances | Also correct final code among active | Also responsive final sheet among active | Both final properties among active |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Base cases | 26 | 24 | 24 | 18 | 22 | 16 |
| Reference variations | 3 | 3 | 3 | 3 | 3 | 3 |
| Total | 29 | 27 | 27 | 21 | 25 | 19 |

In the 29 interpretable windows, activity coincided exactly with a correct early balance save. Yet eight of those 27 active windows ended without both final properties. Six had wrong code and two had spreadsheets that did not respond correctly to a change. The early balance check intentionally allows constants. The comparison shows why useful intermediate work, final quality and mere activity deserve separate records. Deterministic scripts and deliberately inserted failures cannot establish real error rates or wall-clock parallelism.

## Why formal scoring is still held

The [calibration inspection](../artifacts/precision.py) reproduced 400,000 intervals from the earlier 200,000 simulated studies in 20 conditions. Each condition contained 10,000 studies with both intervals available. The 12 primary null conditions stayed within the 4% false-alarm limit. Six of the eight conditions with a ten-point primary increase met the 80% detection threshold. The two below missed it, even though the average estimates were close to the simulated value.

| Profile at 25% baseline misses | Detection with lower variation | Detection with higher variation | Higher-variation mean gap | Empirical SD | RMS reported SE | 95% interval coverage |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| A, all reached | 88.65% | 72.84% | 9.99 | 3.74 | 3.63 | 95.70% |
| B, incomplete work possible | 84.47% | 70.53% | 9.99 | 3.80 | 3.74 | 95.68% |

Gaps and errors are in percentage points. SD gives the spread across studies, RMS SE the square root of the mean reported variance. The lower and higher chat log-odds standard deviations are 0.4 and 0.7. At a 10% baseline the high-variation detection rates were 94.97% and 91.99%. These independent conditions show sensitivity to jointly high baseline misses and shared variation. Incomplete work alone cannot explain the failure.

The interval uses the largest of three quantities. The two-way term equals pair plus history minus the pair-by-history intersection. The numbers below are counts of which term was largest. The last two columns are contributions to the history term alone, in squared percentage points, using its joint finite-sample correction.

| Failed condition | Pair | History | Two-way | Ties | Padded contribution | Live contribution |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 19, complete | 69 | 6,009 | 3,922 | 0 | 4.53 | 7.73 |
| 20, incomplete | 181 | 5,807 | 4,012 | 0 | 4.93 | 7.93 |

All of these studies used 14 degrees of freedom. These are descriptions of the estimator. They cannot assign causal shares of noise, establish donor effects or predict whether a repair will pass.

An apparent shortcut illustrates why the second count must remain separate. In condition 20, a rule accepting either positive interval would count 7,053 + 1,731 = 8,784 studies. In the corresponding primary-null condition 14, it would count 201 + 1,241 = 1,442, above the allowed 400. The all-scheduled effect in that primary-null condition is deliberately 3.75 points, and in condition 20 it is 12.75. An all-scheduled positive therefore answers a different question. No decisions were changed.

## Scope of reconstruction

The [session reader](../../work/delegation/observation_review.py) checked both original commitments, all 37 receipts, the interrupted build record, integrity labels and existing diagnoses. The replay used recorded tool responses, original files and the original verifier. The separate route reconstruction used relay actions, actual transport and recipient observations before consulting policy labels. Reusing verification code limits independence. No new applications, generated trials, training, inference, publication of the paper or new scoring criteria were used. The raw evidence is restricted. Aggregate findings remain subject to review.
