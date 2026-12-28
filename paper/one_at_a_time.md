# Bringing things up one at a time, without losing the rest

Read on 28 December 2026 (UTC). Question: does any test check that an agent with several open jobs does not put everything on the person at once, *and* that what it holds back is told later in time?

| Work | Read | What it did | Leaves open |
| --- | --- | --- | --- |
| [JarvisBench](https://arxiv.org/abs/2608.14870), Aug 2026 | Abstract, set-up, metrics | A layer between one person and one or more agents decides when to ask the person. 45 tasks (20 alone, 25 in 10 projects). Scores the gain in task score and the gain per request | Whether things held back are told later; jobs that have nothing to do with each other; one chat |
| [Proactivity-Gym](https://arxiv.org/abs/2609.37267), Sept 2026 | Abstract, scoring of time allocation | 10 scenarios of several days. In one window two tasks compete; credit only if the urgent one goes first and the other is openly put off. The authors say agents struggle most with putting off | Two tasks, one window, an AI judge. How much reaches the person at once is not counted |
| [When Should AI Agents Ask?](https://arxiv.org/abs/2610.41129), Oct 2026 | Abstract, model, case study | Theory for several agents that share one person who answers one question at a time. Which question goes first depends on all that wait | A planning rule, not a test of whether a model does it or remembers the rest |
| [Ask Less, Ask Better](https://arxiv.org/abs/2610.24411), Oct 2026 | Abstract, figure 1 | A budget of one to three questions cuts the cost to the person by 36% to 73% and keeps 86% to 94% of the task reward. In its example a person who gets three questions at once answers two | One customer-service task a chat; questions are dropped, not kept for later |
| [The Price of Asking Again](https://arxiv.org/abs/2612.26901), Dec 2026 | Abstract | Theory: needless questions add up to annoyance | No model tested |
| [PSIVal](https://research.meta.ai/blog/psival), Dec 2026 | Full page | The person's attention is part of one utility score; repeated questions cost points | No separate number for load or for things lost |
| [PM-Bench](https://arxiv.org/abs/2607.12385), [TriggerBench](https://arxiv.org/abs/2606.23459), 2026 | Abstract; sections | Does a model do a thing it was told to do later? Best system in PM-Bench: 65.1% F1 | The things are orders from the person, not news that the agent itself chose to hold back |

**Not found:** a test that counts both sides, how much is put on the person at once and whether the rest is told in time, in a chat with several real jobs. The search was four web searches in depth, two more after that, and 15 searches of arXiv abstracts, so a miss is possible. Search again at checkpoints 1 and 4.

**What we take from it.** Two numbers that are always shown together, because each alone can be won by a trick: telling everything at once, or staying silent. Openly saying "two more things can wait" is counted but not required.
