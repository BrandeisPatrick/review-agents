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

In each workload, four cases produced the same wrong outputs. Three involved interpretable mistakes and one was a dropped delivery with judgment withheld. The manager's decision identified three possibilities, counting failure to send. Adding the programmer's visible history separated all four paths. The actual transport record confirmed the lost delivery. Both correctly addressed cases looked identical to the manager at the relay decision. In each workload their manager histories differed by the last decision before submission and still differed at the end. The four stale paths shared the same prefix before the correction in each workload, using each workload's own boundary. Two other conversations corrected a bad first submission, one per workload. We excluded them from this comparison of final errors only.

**What the manager could see.** A subsequent check identified the first difference. In both workloads the send responses and the manager's prior actions matched exactly. Before submission the manager received a programmer update in the visible-but-stale case and no such update at that decision in the dropped case. The other messages, session states, clock, feedback and available slots agreed. The update was a clue in these scripts. A quiet worker could also be busy, so silence alone cannot diagnose a failed delivery. The verifier had evidence from the transport and the actual worker view.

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

For comparison, the corresponding primary nulls 13 and 14 had 197 and 201 false alarms per 10,000. The failed cells' mean interval widths were 15.44 and 15.90 points. The 95% Wilson upper limits for detection were 73.70% and 71.42%. The shortfalls exceed ordinary simulation uncertainty under these assumptions. All of these studies used 14 degrees of freedom. These are descriptions of the estimator. They cannot assign causal shares of noise, establish donor effects or predict whether a repair will pass.

An apparent shortcut illustrates why the second count must remain separate. In condition 20, a rule accepting either positive interval would count 7,053 + 1,731 = 8,784 studies. In the corresponding primary-null condition 14, it would count 201 + 1,241 = 1,442, above the allowed 400. The all-scheduled effect in that primary-null condition is deliberately 3.75 points, and in condition 20 it is 12.75. An all-scheduled positive therefore answers a different question. No decisions were changed.

## Scope of reconstruction

The [session reader](../../work/delegation/observation_review.py) checked both original commitments, all 37 receipts, the interrupted build record, integrity labels and existing diagnoses. The replay used recorded tool responses, original files and the original verifier. The separate route reconstruction used relay actions, actual transport and recipient observations before consulting policy labels. Reusing verification code limits independence. No new applications, generated trials, training, inference, publication of the paper or new scoring criteria were used. The raw evidence is restricted. The two original versions of the reader agree on the common quantities. Only the second identifies the first different observation. The [allocation comparison](allocation-options.md) is a proposal, with no new calibration or authorization.

## Comparison with related work

Sources checked on 30 December 2026 NY. No source code or task data was imported. None of these sources established the full matched-history comparison. That assessment is limited to the work inspected.

- [Duet Machines, Personal Assistant Bench v1](https://duetmachines.com/research/personal-assistant-bench-v1/report.html), technical report of 26 November 2026, separates unreached moments from behavioral failures and fixture errors. Only 279 of 566 fixtures supported a binary verdict for every measured configuration. Preserve the distinction between missing evidence and work not attempted, and report both denominators. This report studies inference cost and performance.
- [Switch-SWE](https://arxiv.org/pdf/2611.02017), 2026 preprint, reports an average 11.5-point difference in resolution across uninterrupted and switched coding sessions. The [Harbor setup](https://github.com/Miraclecsc/Switch-SWE/blob/1d9a9ab0b8bf5fec9b730dfc810cfdbe159233ec/harbor.yaml) resumes trajectories and [one task definition](https://github.com/Miraclecsc/Switch-SWE/blob/1d9a9ab0b8bf5fec9b730dfc810cfdbe159233ec/tasks/far/sf076/task.toml) uses final-step reward. Separate workspaces are feasible, but a final focus-task verdict alone does not isolate the path of a correction. Original code is MIT with separate upstream notices.
- [AOS-Bench](https://arxiv.org/pdf/2610.33178), 2026 preprint, compares individual and streamed tasks and reports losses of 13.0 to 22.7 points for the heavier workloads. Its [task pool](https://github.com/AOS-Bench/AOS-Bench/blob/d82c1d44c903b895b45b9f96a1358664f453c69a/aos_bench/pool/pool.py#L328) records claims and completions. The [verification design](https://github.com/AOS-Bench/AOS-Bench/blob/d82c1d44c903b895b45b9f96a1358664f453c69a/docs/framework/verification.md) distinguishes progress-time and final checks. It motivated checking intermediate and final evidence separately. The implementation is MIT, with upstream tasks governed separately.
- [MacKinnon, Nielsen and Webb](https://arxiv.org/pdf/2406.08880), 2024 working paper, study two-way clustering and the largest of three standard errors in regression. The [statsmodels implementation](https://github.com/statsmodels/statsmodels/blob/21185424a474f012ef54b996d7403894bcb55418/statsmodels/stats/sandwich_covariance.py#L1233) and [tests](https://github.com/statsmodels/statsmodels/blob/21185424a474f012ef54b996d7403894bcb55418/statsmodels/stats/tests/test_sandwich.py) illustrate subtracting the intersection. These BSD-licensed routines do not validate the custom finite-sample ratio contrast or establish detection at a new allocation. Keep the joint calibration.
