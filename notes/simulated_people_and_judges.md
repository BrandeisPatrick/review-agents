# Simulated people and AI judges

Status: in progress (first save). Read 27-28 December 2026.
How each source was read is marked: FULL, SECTIONS, ABSTRACT ONLY, SUMMARY PAGE.

## 1. The two core papers

### SWE-Together (arXiv 2606.29957, v1, 29 June 2026) - FULL
- Data: 109 repository tasks kept from 11,260 recorded coding sessions (0.97%), from DataClaw (29), Pi-staging (23), Hyperswitch (9), SWE-chat (48) (Table 1).
- Simulated user: called once after each finished agent turn. Picks one action: no-op (the default), question, redirect, new-requirement, check-external (Section 2.2). It sees a task-specific prompt built from the recorded session (user's later messages, context, reason, target message count), a summary of the agent's latest turn, and its own earlier decisions.
- Silence is a real option. The simulator cannot interrupt, edit files or see the screen (Section 5).
- Checks on the simulator:
  - Intent Coverage = 0.70 x recall of the original requests + 0.30 x precision (messages inside the original scope) (Section 2.3.2). Six of seven agents: overall 0.70-0.72, recall 0.72-0.74, precision 0.66-0.72; GPT-5.5: 0.68 (Section 3.2). So roughly 26-29% of weighted original requests were not re-expressed and 28-35% of guidance was scored out of scope.
  - Human check: 4 annotators, 52 tasks x 3 agents = 156 pairs, 312 forced choices "which is the real user?". Simulated one chosen 46% of the time, 95% CI 40.5-51.6 (Section 3.3).
- User burden: User Correction = corrections + 0.2 x nudges, tagged by a model on every simulator message.
- Results: 7 models, 2 runs each. pass@1 from 63% (Claude Opus 4.8) to 40% (MiniMax-2.7); User Correction 1.38 to 2.17; correlation with pass@1 is -0.92 over seven models (Table 2, Figure 6). The reference patch itself passes only about 78% (73 of 93).
- The paper does not name the simulator or judge model. The repository does: simulator and message tagger were Gemini 3.1 Pro preview, and since 13 October 2026 Claude Sonnet 5.5 (temperature 0.5 for the simulator); the judge is Claude Opus 4.6. The docs say scores are "only comparable within one simulator" (docs/llm_backends.md).
- The paper reports no agreement figure between the rubric judge and people.
- Code: https://github.com/Togetherbench/SWE-Together (Apache-2.0). Data: https://huggingface.co/datasets/yifannnwu/SWE-Together (Apache-2.0 on the card).

### SWE-WhatIf (arXiv 2611.21095, v1, 16 November 2026) - FULL, with appendices (prompts are abridged in the paper)
- Data: 89 recorded sessions (65 from SWE-Together, 24 from a newer SWE-chat release). Median 6 user messages, 5 intents, 10 criteria, 2 conditions per session (Table 3).
- Simulated user = hidden intent model + state machine + writer.
  - Intent model: intents, criteria that satisfy them, conditions that raise or drop them. Drafted, reviewed and revised by three Claude Code runs on Claude Opus 5.5. Every item must be grounded in the user's own turns.
  - Each turn has three steps: Assess (a model judges criteria and conditions), Update (plain code changes the state: blocked, open, raised, dropped, abandoned), Respond (a model picks among open intents and writes the message in the user's style). The Respond output must map every clause to an intent id ("clause_grounding", Figure 19).
  - Runs on GPT-5.6 Luna, medium effort. Ends when all intents are closed or after 7 turns without a change; an intent is abandoned after 4 turns without progress (Appendix A.2).
- Cost: about $3 to build one intent model, less than $0.01 per simulated-user turn, about $3,700 for the whole paper (Appendix D).
- Checks against real users:
  - Similarity to the real reply at 569 replies, judged by GPT-6.1 Sol: 49.1 of 100 (SWE-Together's simulator 45.9, SWE-Interact 33.2, goal prompt only 25.6) (Table 1).
  - Adaptation: an agent told to avoid what the user had objected to beats one told to repeat it in 66.3% of comparisons (p=.001); the other three simulators 50.6-55.6%, not significant (Table 1).
  - 16 people replayed their own sessions: 49% of simulated replies "Sounds like me", 38% "Partly", 13% "Not like me" (Section 5).
  - Model-run Turing test: distance from chance 24.7 points at session level, so the simulator is still often recognised (Table 8).
- **What "52%" means.** Table 2: 52.2% of SWE-WhatIf's 178 replays (89 tasks, first replay with each of two agent policies) had at least one turn that asked for work the real user never asked for in the recording (for example a diff, a review, running the checks again). It is a share of replays, not of messages or requests. The label came from Claude Sonnet 5.5, checked against one author's labels on 100 replays (Cohen's kappa 0.652, Appendix B.4). No per-message rate is given in the text.
  - It is not only this simulator: SWE-Interact 70.2%, goal prompt 64.0%, SWE-WhatIf without style profile 47.2%, SWE-Together 44.9%.
  - Other faults for SWE-WhatIf: premature 33.1%, passive 5.6%, omitted 21.3%. SWE-Together: premature 12.9%, passive 96.1%, omitted 35.4%.
  - So a fixed script invents less but goes passive when the agent leaves the script; a freer simulator reacts but invents more.
- Judge for task success: GPT-6.1 Sol, run twice, does not see user messages. The paper reports no agreement with people for this judge.
- Code and data: none released ("We do not release an artifact package", Ethical Considerations). Session ids are in Table 4.
- The user study was approved by the authors' institutional review board; participants came from Prolific and were paid 11 pounds.

## 2. Other simulator studies

### UserProxyBench (arXiv 2609.38043, 29 September 2026; NeurIPS 2026 workshop) - FULL
- Question: did the simulated user follow its own hidden instructions (contract), not "does it sound human".
- 375 tau-bench-family tasks, agent fixed at GPT-5.5, seven simulators, one run each, 2,618 scored conversations.
- Changing only the simulator moved mean task reward from .644 to .796 (15.2 points). 24.4% of successful conversations broke the user contract (Section 3.2).
- Most common fault: telling facts too early (480 failures against 134 for leaving the goal). It moves reward by only -.043 but saves the agent 1.06 tool calls on average, so the reward hides it.
- User Fidelity Score and cost per conversation (Table 1): Gemini-3.5-Flash .864 at $0.056; Gemma-31B .845 at $0.0175; Sonnet 4.6 .778 at $0.184; GPT-4.1-mini .752 at $0.006; GPT-5.4-mini .599 at $0.014. The dearest was not the best.
- Method: 2,141 yes/no criteria (5.7 per task) written by Claude Opus 4.8, checked by GPT-5.6 Sol, graded by Claude Opus 4.8. Only a one-author audit (10 tasks plus 50 criteria/judgments), no agreement figure; the authors say so.

### Mind the Sim2Real Gap (arXiv 2603.11245 v2, 31 July 2026; COLM 2026) - FULL body, appendix A.1-A.3
- 451 people replaced the simulator on 165 tau-bench tasks (3 people per task), agent fixed (GPT-5.2), 31 simulator models.
- Best simulator 76.0 of 100 on the authors' User-Sim Index; people compared with people 92.7 (Table 1).
- Simulators tell too much too early, are too polite and rarely push back. Success with people 63.6%; with simulators up to 77.8% (Section 5).
- A stronger model is not a better simulated person (Figure 1). A prompt written to fix the gaps lowered the index from 70.9 to 64.6 on 50 tasks (Section 7).
- Advice: compare agents broadly with simulators, then have people complete a smaller set covering each domain with easy and hard tasks, and report whether the ranking holds.
- Judge check: 51 items labelled by one author, kappa 0.6 (Appendix A.1).

### Lost in Simulation (arXiv 2601.17087 v2; ACL 2026) - FULL body
- tau-bench retail, 18 tasks for people (4 per person, 35-40 minutes), about 40 people per group, agent GPT-4o.
- Changing the simulator moves success from 67.0% to 75.9% (Table 1, 115 tasks, 3 runs).
- Success with US participants 45.2%, average gap to simulated 15.1 points; too low on the hardest tasks, too high on medium ones (Section 4.2).
- When a run fails, the agent is at fault in 48.9% of simulated and 24.5% of human conversations (Table 5, 45 per condition, labelled by the authors).
