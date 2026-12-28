# Simulated people and AI judges

Read on 27-28 December 2026. How each source was read is marked: FULL, SECTIONS (which), ABSTRACT ONLY, SUMMARY PAGE.
Most items are preprints. Numbers come from the source named beside them. Lines marked "Computed here" are my own arithmetic.

## 1. Comparison table of simulated users

"Fault" units differ between rows (replays, conversations, messages), so the rates cannot be ranked against each other.

| Simulator | What drives it | Freedom | Simulator model | Fault found | How it was checked | Code / licence |
|---|---|---|---|---|---|---|
| SWE-Together, 2606.29957 | Recorded user's later messages with context and reason; may stay silent | Chooses when; content and order anchored | Gemini 3.1 Pro preview; Claude Sonnet 5.5 since 13 Oct 2026 (repo docs) | Coverage score 0.68-0.72 of 1. In SWE-WhatIf's test: 44.9% of replays with an extra request, 96.1% with a passive turn | 4 people, 312 forced choices, 46% picked the simulated one | Yes, Apache-2.0 |
| SWE-WhatIf, 2611.21095 | Hidden intents, criteria, conditions; code updates the state, a model judges and writes | Medium | GPT-5.6 Luna | 52.2% of replays with an extra request; 21.3% omitted one | 569 real replies; 16 people on their own sessions; 1 author labelled 100 replays | No release |
| SWE-Interact, 2606.30573 | Full task plus "busy colleague" persona; can inspect files | High | GPT-5.5 and Opus 4.7 | About 12% of failure labels: the user never gave the requirement. In SWE-WhatIf's test: 70.2% with an extra request | No check against people reported in the body | Yes, Apache-2.0 |
| SWE-DIVE, 2610.30047 | Task plus role: Expert Nitpicker, Vague Requester or Mind Changer; a second model approves each message | High, with a gate | Gemini 3.6 Flash; checker Gemini 2.5 Flash-Lite | Not measured (11 tasks) | None reported | Yes, Apache-2.0 |
| tau-bench / tau2-bench, 2506.07982 | Written instructions; in telecom also user tools | High in retail and airline, low in telecom | GPT-4.1 | Conversations with an error: airline 47%, retail 40%, telecom 16%; critical 13%, 12%, 6% | 2 annotators per conversation, 200 conversations | Yes, MIT |
| tau-Knowledge, 2603.04370 | If-then flow rules; free wording elsewhere | Low to medium | GPT-5.2, low effort | Critical error in 4 of 194 conversations | 2 annotators | tau2-bench repository |
| MultiVerse, 2611.37957 | List of hidden facts; answers only when asked, declines the rest | Low | Gemini 3.5 Flash | Fault in 3 of 100 conversations (95% interval for no fault 91.5-99.0%) | Two-level human review | Authors state a release of 396 tasks, services and evaluation code; data licence not found (paper CC BY 4.0) |
| IntentFlux, 2609.32520 | Schedule of add, delete, replace edits, one queue per goal | Low | DeepSeek V4 Flash | 96% of 100 messages faithful; the rest mostly repeats, not inventions | Sample audit; the parts read do not say who audited | Not checked |
| Joi-Bench-Task, 2611.12118 | Code decides what and when; the model only words it and answers questions | Low | GLM-5.3 | Planned action delivered in time in 699 of 700; 92 of 92 questions answered | Authors' measure | Not checked |
| ARGUS, 2610.21346 | Stack of goals changed only by push, pop, modify, wait | Medium | Several open models | "Constraint violation" 21.7% against 39.3-46.6% for five other designs | 5 authors, 90 dialogues | "Will be released" |
| PSI Bench (Scale) | Persona file; answers questions, relays nothing by default; sees only what reaches the phone | Medium | GPT-6.2-sol | 11-14% slips on 77 replayed hard turns (GPT-5.5: 23-31%) | Two AI graders from two makers; no human figure on the page | Framework open; benchmark licence not stated |

Pattern across the rows: the less a model may decide by itself, the fewer reported faults. tau2-bench gives the same explanation for its drop from 40-47% to 16% (Section on simulator quality), and MultiVerse limits its simulator for this reason (Section 4.3).

## 2. The two core papers

### SWE-Together (arXiv 2606.29957 v1, 29 June 2026) - FULL
- Data: 109 repository tasks kept from 11,260 recorded sessions (0.97%): DataClaw 29, Pi-staging 23, Hyperswitch 9, SWE-chat 48 (Table 1).
- The simulator is called once after each finished agent turn. It picks no-op (the default), question, redirect, new-requirement or check-external (Section 2.2). It cannot interrupt, edit files or see the screen (Section 5).
- Intent Coverage = 0.70 x recall + 0.30 x precision. Six of seven agents score 0.70-0.72 (recall 0.72-0.74, precision 0.66-0.72); GPT-5.5 scores 0.68 (Section 3.2).
- Human check: 4 annotators, 156 pairs, 312 forced choices. Simulated user picked as real 46%, 95% CI 40.5-51.6 (Section 3.3).
- User Correction = corrections + 0.2 x nudges. Seven agents, two runs: pass@1 from 63% to 40%, User Correction 1.38 to 2.17, correlation -0.92 (Table 2, Figure 6). The reference patch passes about 78% (73 of 93).
- The paper does not name the simulator or judge model. The repository does (docs/llm_backends.md): simulator and tagger Gemini 3.1 Pro preview, then Claude Sonnet 5.5; judge Claude Opus 4.6. It warns that scores are "only comparable within one simulator".
- No agreement figure between the rubric judge and people is reported.
- Code: https://github.com/Togetherbench/SWE-Together (Apache-2.0). Data: https://huggingface.co/datasets/yifannnwu/SWE-Together (Apache-2.0 on the card).

### SWE-WhatIf (arXiv 2611.21095 v1, 16 November 2026) - FULL with appendices (the paper abridges its prompts)
- Data: 89 sessions (65 from SWE-Together, 24 from a newer SWE-chat release); median 6 user messages, 5 intents, 10 criteria, 2 conditions (Table 3).
- Hidden intent model written, reviewed and revised by Claude Code on Opus 5.5; every item must be grounded in the user's own turns.
- Each turn: Assess (a model judges criteria and conditions), Update (plain code: blocked, open, raised, dropped, abandoned), Respond (a model picks among open intents and writes in the user's style). The reply must map each clause to an intent id (Figure 19).
- Cost: about $3 per intent model, under $0.01 per simulated turn, about $3,700 for all experiments (Appendix D).
- Results against real users:
  - Similarity to the real reply 49.1 of 100; SWE-Together's simulator 45.9, SWE-Interact 33.2, goal prompt 25.6 (Table 1; judged by GPT-6.1 Sol).
  - An agent told to avoid what the user had objected to wins 66.3% of comparisons (p=.001); the three other designs 50.6-55.6%, not significant (Table 1).
  - 16 people on their own sessions marked 49% of replies "Sounds like me", 38% "Partly", 13% "Not like me" (Section 5).
- **Meaning of "52%"** (Table 2): 52.2% of 178 replays had at least one turn asking for work the real user never asked for in the recording, such as a diff, a review or another run of the checks. It is a share of replays, not of messages or requests. The 178 are 89 tasks x the first replay under each of two agent instructions.
  - Labels came from Claude Sonnet 5.5. One author labelled 100 replays; Cohen's kappa 0.652 (Appendix B.4).
  - The text gives no rate per message.
  - Other designs: goal prompt 64.0%, SWE-Interact 70.2%, SWE-Together 44.9%, SWE-WhatIf without style profile 47.2%.
  - Other SWE-WhatIf faults: premature 33.1%, passive 5.6%, omitted 21.3%. SWE-Together: premature 12.9%, passive 96.1%, omitted 35.4%.
- **Two Turing tests disagree.** SWE-Together's four annotators could not tell its simulator from the user (46%). In SWE-WhatIf a model judge (GPT-6 Luna) scored the same simulator 47.8 points from chance on whole sessions, where 50 means always told apart (Table 8). The set-ups differ: the second compares recorded sessions with replays by another agent.
- No agreement with people is reported for the task-success judge (GPT-6.1 Sol, run twice).
- No artifact package is released (Ethical Considerations). Session ids are in Table 4. The 16-person study had review-board approval.

## 3. Other studies of simulator quality

- **UserProxyBench** (2609.38043, NeurIPS 2026 workshop) - FULL. Agent fixed, seven simulators, 375 tasks. Changing only the simulator moves mean reward from .644 to .796. 24.4% of successful conversations break the simulator's own instructions. The commonest fault is telling facts too early (480 cases); it changes the pass rate by -.043 but saves the agent 1.06 tool calls. Fidelity and cost per conversation: Gemini 3.5 Flash .864 at $0.056; Gemma 31B .845 at $0.0175; Sonnet 4.6 .778 at $0.184; GPT-4.1-mini .752 at $0.006 (Table 1). One author audited 10 tasks plus 50 items; no agreement figure.
- **Mind the Sim2Real Gap** (2603.11245 v2, COLM 2026) - FULL body, Appendix A.1-A.3. 451 people replaced the simulator on 165 tasks. Best simulator 76.0 of 100, people 92.7. Simulators give too much too early, are too polite and push back too little. Success with people 63.6%, with simulators up to 77.8%. A stronger model is not a better simulated person. A persona prompt written to fix the gaps lowered the index from 70.9 to 64.6 on 50 tasks. Advice: have people complete a smaller set covering each domain with easy and hard tasks, then report whether the conclusion holds.
- **Lost in Simulation** (2601.17087, ACL 2026) - FULL body. Changing the simulator moves success from 67.0% to 75.9%. With US participants success is 45.2%, with an average calibration gap of 15.1 points. In failed runs the agent is at fault in 48.9% of simulated and 24.5% of human conversations.
- **SWE-Interact** (2606.30573) - FULL body. Two of its agents change order with the simulator (Table 3): with Opus 4.7 as user, GPT-5.5 25.3% and Opus 4.8 22.7%; with GPT-5.5 as user, 24.0% and 30.7%. 75 tasks, one run per cell, so chance is not excluded.
- **J-tau** (2610.19638) - SECTIONS (simulator choice, Appendix I). Critical simulator errors range from 18.3% to 52.3% of simulations over three simulators and three agents. The simulator with the fewest errors was not worse or better with an agent of the same model.
- **IntentFlux** (2609.32520) - FULL body. Eight models lose 34 to 45 points of full-credit rate in the hardest setting, where the user revises and withdraws requests (Table 1). A control of equal length without revisions scores .734 against .778 for one turn and .469 with revisions. This is a published example of a length-matched control.
- **LLMs Get Lost in Evolving User Intent** (2607.20734) - SECTIONS (method). Reveal, revise and switch events are scheduled under rules, and each message is written only from what changed.
- **Joi-Bench-Task** (2611.12118, November 2026) - FULL body. Voice agents get five requests in one conversation; the user then adds, withdraws or re-orders one. Reporting of all required results falls from 80% on average to 59% when a request is added. No comparison with one session per request; conversations last at most 480 seconds.
- **SWE-DIVE** (2610.30047) - FULL body. Roles from SWE-chat, including one that changes its mind; pilot of 11 tasks.
- **ARGUS** (2610.21346) - FULL body and Appendix E.
- **MultiVerse** (2611.37957) - SECTIONS (4.3, limitations, D.6, D.7, E.2). 35 simulated services such as mail, calendar and chat; 396 public validation tasks.
- **PSI Bench** (https://labs.scale.com/psi-bench) - SUMMARY PAGE, read through a page reader; the last 5% was not read.
- **Persona Policies** (2605.12894), **Decision fidelity** (2606.20708), **RealUserSim** (2605.20204), **CUE** (2610.02460) - ABSTRACT ONLY. **Drift-Bench++** (2609.38604) - SECTIONS (excerpts).

## 4. How recent papers check an AI judge against people

| Paper | Items | People | Agreement |
|---|---|---|---|
| iPrefBench 2610.34735 (SECTIONS) | 100 trajectories | 2, each on half | kappa 0.94 task, 0.89 criterion |
| iOSWorld 2606.09764 (SECTIONS) | 128 trajectories, 1,094 criteria | 4 | kappa 0.77 task, 0.69 criterion |
| ClawTrack 2607.28037 (SECTIONS) | 50 turns, 200 score pairs | 3 | kappa 0.851 |
| MultiVerse 2611.37957 (SECTIONS) | 200 trajectories | two-level review | 97.5% state change, 92% final answer, 100% instructions |
| ARGUS 2610.21346 | 90 dialogues, 15 shared | 5 authors | AC1 0.812 |
| Sim2Real 2603.11245 | 51 conversations | 1 author | kappa 0.6 |
| SWE-WhatIf 2611.21095 (simulator faults) | 100 replays | 1 author | kappa 0.652 |

- In the parts read, none of these papers states an agreement threshold fixed in advance. 100 to 200 items is the usual size.
- MultiVerse: three votes from the same judge did not improve agreement (97.5% and 97.5%; 93% and 92%) (Table 13).
- iOSWorld: the larger GPT-5.4 agreed least with people (kappa 0.51); a judge from another maker was at least as lenient to GPT agents as the same-maker judge (Tables 12, 16).
- When one label is rare, kappa drops even if raw agreement is high (iOSWorld Appendix J). ARGUS uses Gwet's AC1 for that reason.

### Judges and their own maker
- **Rubric judging** (2604.06996 v3) - SECTIONS (1-3). Ratio above 1 = the judge wrongly passes its own failures more often than those of unrelated models. Claude Sonnet 4.5: 1.78 on code tests, 0.98 on instruction checks, 0.93 on health answers. GPT-5: 20.15, 1.47, 1.54 (Table 1). A five-maker panel lowers the bias but does not remove it. Criteria on which judges disagree carry more of it.
- **Pairwise judging, open models** (2609.17857) - SECTIONS (1-8). Same-family lift 3.4 to 8.4 points in all four families. 55.4% of pairs change winner when the order is swapped. The simple own-against-others comparison is confounded with quality; the paper compares judges on the same candidate instead.
- **Pairwise judging, 20 models** (2604.22891 v4) - SECTIONS (abstract, results on Claude). Claude Sonnet 4.5 showed the strongest bias against its own answers (-0.229). So the direction is not the same across studies.

## 5. Sizes needed (Computed here)

Wilson 95% intervals for a fault rate per message, treating messages as independent (messages in one chat are not, so real intervals are wider):

| Faults / messages | Interval |
|---|---|
| 0 / 100 | 0 to 3.7% |
| 3 / 100 | 1.0 to 8.5% |
| 0 / 150 | 0 to 2.5% |
| 3 / 150 | 0.7 to 5.7% |
| 0 / 300 | 0 to 1.3% |

Half-width of a 95% interval around kappa = 0.70:

| Share of items with the fault | 50 items | 100 | 150 | 200 |
|---|---|---|---|---|
| 50% | 0.20 | 0.14 | 0.11 | 0.10 |
| 20% | 0.26 | 0.18 | 0.15 | 0.13 |
| 10% | 0.35 | 0.25 | 0.20 | 0.17 |

## 6. US rules on research with people (report only, not legal advice)

Source: 45 CFR part 46, official eCFR text, version of 1 December 2026: https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-A/part-46
- 46.101(a): the policy applies to human-subjects research conducted, supported or otherwise regulated by a federal department or agency.
- 46.102(l): research is a systematic investigation designed to contribute to generalizable knowledge.
- 46.102(e)(1): a human subject is a living individual "about whom" an investigator obtains and uses information through intervention or interaction, or identifiable private information. The definition does not mention an investigator who is their own subject.
- 46.104(d)(3): some brief, harmless behavioural interventions with adults are exempt when conditions are met.
- Universities read this strictly. Houston says the rules are silent on self-experimentation but do not distinguish it, and requires review (https://uh.edu/research/compliance/irb/policies/self-experimentation/index.php). Wisconsin requires an application (https://irb.wisc.edu/manual/investigator-manual/introduction/self-experimentation-of-researchers). Tufts requires one too, but accepts a "Not Human Subjects Research" request where the project is not research (https://viceprovost.tufts.edu/self-experimentation-policy).
- Precedent in this field: ARGUS states that its authors did all annotation and that no outside participants were recruited. Studies that recruited people (SWE-WhatIf, Persona Policies) report review-board approval or exemption.
- Not read: the HHS decision charts on hhs.gov (the site returned 403).

## 7. Not verified
- PSI Bench: end of the page, and any human check of its judge or simulator.
- Code and data licences of MultiVerse, IntentFlux and Joi-Bench-Task.
- Appendices of SWE-Interact, IntentFlux and Lost in Simulation.
- No paper found compares the same simulated person in one chat holding many jobs with one chat per job. This rests on a handful of web searches, not a systematic search.
