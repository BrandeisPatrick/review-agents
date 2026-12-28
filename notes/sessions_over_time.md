# Handling many sessions over time (work in progress, 28 Dec 2026)

Reading status is given for every item. Partial notes; will be completed.

- AOS-Bench, arXiv 2610.33178v2 (FULL main text, appendices A-C). Tasks arrive over time, 4 CPU / 8 GiB. No deadline, no value or priority, no dependency; the dispatcher releases first-in first-out, so ordering is never measured (Section 5). Fixed concurrency of two is within four points of the best agent-managed policy.
- YC-Bench, arXiv 2604.01212v1 (FULL main text). One simulated year, agent advances the clock itself ("sim resume" jumps to next event), 20-turn context window plus scratchpad, greedy bot baseline.
- Ask Less, Ask Better, arXiv 2610.24411v1 (main text to Section 6.2). Interruption budget and user-attention cost.
- ParallelPilot, arXiv 2609.33113v1 (Sections 1-4, Table 1). 14 interviews: three sessions at once most common (8 of 14), most 2-4, highest ever 3-8. 16-person study: peak agents 2.31 without the tool, 3.25 with it.
- HSC-Bench (task takeover), arXiv 2610.36523v1 (Sections 1-5.1). 1,039 handoff tasks; structured state against recent transcript at equal token count.
- Handoff Debt, arXiv 2606.02875v2 (main text). 181 handoff points, 4 views; notes cut agent events 20-46%.
- OrchBench, arXiv 2607.25656v1 (main text to results). Deterministic simulator instead of worker agents; r = 0.816 with real quality, 1.3% of tokens; model-level time and token scores do not match real runs.
- Rolling-horizon CP-SAT, arXiv 2611.40366v1 (main text). Exact solver plans for LLM task fleets; median solve 20 ms.
- SCLATE, arXiv 2609.32391v2 (intro, Appendix A-B). Hybrid clock: real time while the agent works, jumps when idle.
- AutoBuddy-Bench, arXiv 2611.12393v1 (Sections 1-5.1). Async-RBench, arXiv 2610.32429v1 (Sections 1-4.1).
