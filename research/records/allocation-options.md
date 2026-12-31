# How to investigate the failed scoring check

**Decision needed.** I recommend a versioned proposal with 60 distinct jobs, arranged as 30 independent pairs. Each conversation would still have one active job or ten. This would preserve the three live repeats, two padded repeats and three open models. The failed design uses 30 jobs in 15 pairs. No option has demonstrated adequate detection. No replacement sample is approved or in use.

The [existing records](findings-review.md) point to imprecise estimates when chat variation and baseline misses are both high. A new seed, counting additional outcomes as wins or relaxing the 80% mark would not resolve the problem.

## What a larger design would buy

All scenarios below are arithmetic, using the [historical price model](../../work/planning/menu.py) and [comparison code](../artifacts/budget_options.py). They assume distinct job pairs and independent libraries of completed histories for padding. The sample unit in the jobs column is a distinct job across the study. It does not change how many jobs a manager sees. Live and padded repeats are per model. The row count gives scored lead job runs, excluding donors, individual pilots and replays.

| Jobs | Repeats live / padded | Pairs | Live chats | Padded blocks | Degrees of freedom | Lead rows | Donors needed / extra |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 30 | 3 / 2 | 15 | 27 | 18 | 14 | 450 | 180 / 0 |
| 30 | 4 / 3 | 15 | 36 | 27 | 14 | 630 | 270 / 90 |
| 40 | 3 / 2 | 20 | 36 | 24 | 19 | 600 | 240 / 0 |
| 50 | 3 / 2 | 25 | 45 | 30 | 24 | 750 | 300 / 0 |
| 60 | 3 / 2 | 30 | 54 | 36 | 29 | 900 | 360 / 0 |
| 30 | 6 / 4 | 15 | 54 | 36 | 14 | 900 | 360 / 180 |

The last two rows have equal numbers of live chats, disjoint padded blocks and lead job runs. Among these two options, only adding distinct pairs raises the smallest group count. The degrees of freedom column assumes every required group contributes. The same pair can remain unusually susceptible to interference across repeated chats. An additional chat can still help with chat-specific noise. This comparison cannot quantify how much either change would improve detection.

**Why 60.** It doubles both independent dimensions while keeping whole groups of three, six and ten for the later workload comparison. It also avoids defining a new agreement rule for more than two padded repeats. The tradeoff is authoring and human review. Forty jobs have the same 36 live chats as 30 at four and three repeats for a slightly lower direct cost. Forty and fifty leave incomplete groups for the six-job condition if each job is used once. A separate balanced schedule would need approval. Thirty at six and four repeats is cheaper downstream but provides less independent job content. Divisibility only solves the arithmetic. Every three-job block contains at least one job without its partner. Plan and approve a balanced exposure schedule or narrow the interpretation before 07. No later repeat allowance is being used.

The 60-job option would require six independently designed variants of each of the five partner types, one pair of each type in every ten-job chat, partners adjacent, randomized anew by repeat and model. Preserve the four lead requirements per job and both original counts. This gives 2,160 live and 1,440 padded opportunities per synthetic study. The original ten development jobs remain subject to the planned exclusion sensitivity, alongside model omissions. Distinct variants must have meaningful differences in content and decisions. Rewording the same task cannot justify independence.

## Cost if later authorized

USD with 30 calls per job. First column of costs includes two alone runs on each of three open models, the lead comparison, a replay for each job on two models and extra donors if needed. The later bundle includes that amount, the shortening, reporting, load and night follow-ups and the outside check. It assumes all conditional follow-ups are needed. Do not add the two columns together.

| Jobs and repeats | Lead package 04 | 04 with fee | 04 stress | Later bundle before fee | Later bundle with fee | Later stress before fee |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 30, 3 / 2 | 74.89 | 79.01 | 107.24 | 155.96 | 164.53 | 249.68 |
| 30, 4 / 3 | 104.59 | 110.34 | 149.65 | 185.66 | 195.87 | 292.09 |
| 40, 3 / 2 | 99.85 | 105.34 | 142.99 | 201.61 | 212.70 | 325.47 |
| 50, 3 / 2 | 124.81 | 131.68 | 178.74 | 247.27 | 260.87 | 401.26 |
| 60, 3 / 2 | 149.78 | 158.01 | 214.48 | 292.92 | 309.03 | 477.05 |
| 30, 6 / 4 | 142.94 | 150.80 | 203.99 | 224.01 | 236.33 | 346.43 |

Baseline uses 900 output tokens per call and full cache hits on rereads. Stress uses 1,250 and 10% cache misses on rereads. Both 04 price columns without an explicit fee are before the 5.5% fee. The published 30-job estimate is reproduced to rounding. For 60 jobs, the stress forecasts including fees are $226.28 for 04 and $503.29 for the later bundle. These are historical December planning assumptions. Obtain current quotes and explicit spending caps before use. More calls, unmatched donors, authoring, repairs and additional human labor can cost more. The model leaves the original 02–03 pilot and any frontier study outside these amounts. The historical 02–03 estimate is about $36 including fees, with a proposed ceiling of $75. It is unfunded. No new API access, model substitution or increase in authorization is assumed.

For 60 jobs, 50 further jobs would need construction and validation before 04, with 100 owner decisions on planned steps, up from 20 new jobs and 40 decisions. Allow roughly two to three hours at the old labeling pace for these decisions alone. The original 03 human checks are about four more hours. The 60-job package would mean 120 pasted recipients. The 40- and 50-job downstream costs are proportional planning equivalents, not exact schedules.

**Donor risk.** At ten distinct donor runs per synthetic library, the two scheduled alone runs per job and model supply at most 360 for 60 jobs. This assumes every run qualifies, no cross-library reuse, adequate length and no contamination. The focal and partner kinds cannot pad their own recipient. Eight eligible donors per recipient may be too short or otherwise unsuitable. Log actual donor identity and join intersecting histories transitively, including across repeats. Verify two or more contributing history blocks per model and arm and a usable repeat comparison. If using the same histories also couples contrasts, check the true structure before relying on the inference. Before a paid decision resolve the matching unit, source lengths, rights, exclusions, overlap, any donor shortfall, rerun prices and the blind sample availability rule. Do not assume planned independence in real data.

## Precisely what a decision would authorize

The immediate proposal is local CPU work at $0. Allow up to four hours for the full free recheck after preparation, reserve at least 4 GiB of private storage, recheck space before starting and pause on a resource threat. This is an estimate and proposed limit, not a running clock. The first calibration archive alone used about 619 MiB. First preserve the original lock, create a reviewed, versioned amendment covering the allocation in 01 and its intended open-model comparison and controls in 04–07, and confirm the drift guard protects both versions. Version the numerical example in the scoring rules as well, preserving the original 15/27/18 groups and 14 degrees of freedom alongside the proposed 30/54/36 groups and 29 degrees of freedom. The original 02–03 pilots, 08 and separate 09 remain as written. Before any later main study, original 03 must recheck the true donor structure under measured and higher noise. With 60 jobs, its historical $26 contingency estimate for one paired repeat would need repricing. Under the same assumptions one additional repeat costs $51.45 plus $7.96 for 180 extra donor runs, about $59.40 before fees using the unrounded prices. No contingency is authorized. Preserve the 04 checks on all new jobs, blinded owner decisions, individual feasibility screen and its one permitted repair, plus a fresh competing-work search. The 30-job frontier plan requires separate calibration and a comparable prespecified subset or limits on cross-set comparisons. Resolve any incompatibility before a run. The original ten-job software tests stay ten-job tests. Expanded job construction and model calls are later decisions.

Only after explicit approval of the revised design and the one repair may the team rerun all eight checks in order with fresh blinded faults, alternatives, nights and attempt-2 study seeds. Preserve the current question and scorer, both intervals, all 20 conditions and 10,000 studies in each. Every null cell must have at most 400 false alarms. Every ten-point cell must have at least 8,000 detections. Equality passes. A missing required interval cannot contribute a detection, and the study stays in the denominator. An incomplete cell or implementation error cannot pass. No test may be dropped or replaced. A second failed set or proof that prior work already answers the question stops the study. A pass returns to the owner before any pilot.

The existing precision reader deliberately understands only the original 30-job record. It cannot certify this proposed revision. A separately reviewed implementation and independent check of the larger layout would be required after approval. The Phase 1 gate and the formal Phase 2 investigation of model results stay closed. These proposed figures do not amend any approved file.
