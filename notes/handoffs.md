# Handing work over: what existing tests measure

Read on 28 December 2026 (UTC). "Handing over" here means passing a step to the person, a helper, a later session or another person's agent.

| Work | Read | What it tests | Result | Leaves open |
| --- | --- | --- | --- | --- |
| HiL-Bench, arXiv 2604.09408, Apr 2026 | Abstract, design, main result | Does a coding or SQL agent ask when information is missing? 3 to 5 gaps a task; score balances asking too much and too little | 86 to 91% (SQL) and 64 to 88% (coding) solved with full information; 4 to 24% when the agent must decide to ask | One task a run |
| DelegationBench, arXiv 2610.05532, Oct 2026 | Abstract | 156 scenarios: act, ask for permission, ask for information, or refuse; matched pairs that change one feature | All ten models asked less when acting with tools than when judging a proposed action | One scenario at a time |
| BankGateBench, arXiv 2612.04538, 2 Dec 2026 | Abstract | 558 bank actions: approval needed or not, labelled by rules | Best model solves 46.6% of sets; one misses 26.7% of needed approvals, another escalates 25.5% needlessly | One action at a time |
| Ask Early, Ask Late, Ask Right, arXiv 2605.07937, May 2026 | Abstract | When is an answer worth most? 84 task variants, over 6,000 runs | Missing goals must be asked early, missing inputs up to about halfway | One task a run |
| HSC-Bench, arXiv 2610.36523, Oct 2026 | Introduction, set-up | 1,039 tasks: can a receiving model go on from the state it is given? | A structured state helps most models | No decision about when to hand over |
| Handoff Debt, arXiv 2606.02875 | Sections 1 to 6 (see `forgetting.md`) | 75 coding tasks interrupted at 181 points | Notes with context cut the receiver's steps by 20 to 59% | One task; lost facts not counted |
| Passing work to a stronger model: ARIA (2610.13870), ADAPT (2611.27443), R2V-Agent (2605.16604), Bayesian Self-Escalation (2608.24087), Drift Monitor (2612.06122) | ARIA and ADAPT abstracts; the others from search results | When a small model should call a bigger one | Untrained models ask at poor times; training helps | A different question from ours |

Not found: a test that varies how many jobs are open in one chat, or scores the decision and the handoff in the same chat. The search was three extended and one standard web search and part of an arXiv query list that was rate-limited, so it is thin.
