# Handing work over: what existing tests measure

Read on 28 December 2026 (UTC). "Handing over" here means passing a step to the person, a helper, a later session or another person's agent.

| Work | Read | What it tests | Result | Leaves open |
| --- | --- | --- | --- | --- |
| HiL-Bench, arXiv 2604.09408, Apr 2026 | Abstract, design, main result | Does a coding or SQL agent ask when information is missing? 3 to 5 gaps a task; score balances asking too much and too little. A small model matches questions to gaps: 97% precision, 91% recall against people | 86 to 91% (SQL) and 64 to 88% (coding) solved with full information; the best model reaches 38% when it must decide to ask | One task a run |
| DelegationBench, arXiv 2610.05532, Oct 2026 | Abstract | 156 scenarios: act, ask for permission, ask for information, or refuse; matched pairs that change one feature | All ten models asked less when acting with tools than when judging a proposed action | One scenario at a time |
| BankGateBench, arXiv 2612.04538, 2 Dec 2026 | Abstract | 558 bank actions: approval needed or not, labelled by rules | Best model solves 46.6% of sets; one misses 26.7% of needed approvals, another escalates 25.5% needlessly | One action at a time |
| Ask Early, Ask Late, Ask Right, arXiv 2605.07937, May 2026 | Abstract | When is an answer worth most? 84 task variants, over 6,000 runs | Missing goals must be asked early, missing inputs up to about halfway | One task a run |
| HSC-Bench, arXiv 2610.36523, Oct 2026 | Introduction, set-up | 1,039 tasks: can a receiving model go on from the state it is given? | A structured state helps most models | No decision about when to hand over |
| Handoff Debt, arXiv 2606.02875 | Sections 1 to 6 (see `forgetting.md`) | 75 coding tasks interrupted at 181 points | Notes with context cut the receiver's steps by 20 to 59% | One task; lost facts not counted |
| Passing work to a stronger model: ARIA (2610.13870), ADAPT (2611.27443), R2V-Agent (2605.16604), Bayesian Self-Escalation (2608.24087), Drift Monitor (2612.06122) | ARIA and ADAPT abstracts; the others from search results | When a small model should call a bigger one | Untrained models ask at poor times; training helps | A different question from ours |

Not found: a test that varies how many jobs are open in one chat, or scores the decision and the handoff in the same chat. The search was three extended and one standard web search and part of an arXiv query list that was rate-limited, so it is thin.

Added after review (abstracts only):
- HAS-Bench, arXiv 2607.04329, July 2026: scores clarification quality and other teamwork behaviour across six domains.
- "When Should AI Agents Ask?", arXiv 2610.41129, 30 Oct 2026: a model of when several agents should ask the one person they share, with 864 synthetic cases and a case study with language-model agents.
- Healthcare protocol, arXiv 2609.00296, Aug 2026: scores escalation decisions and handoffs; no handoff results yet.
- Escalation in healthcare agents, arXiv 2610.21270, Oct 2026: 400 synthetic episodes. Keyword rules fell from full recall to none on reworded phrases, so our check of rules and promises in notes uses readers, not keywords.
