# Log

Dates are New York time.

## 2026-12-27

- 20:36 Start. Nothing built yet. Allowed before approval: reading, searching and checks that a tool starts. No model runs, benchmarks or new data.
- 20:37 Checks: Docker 29.10.2 starts and runs `hello-world`. Python 3.13.18, 4 CPUs, 15 GB memory, about 60 GB free disk. arXiv, OpenReview and Hugging Face answer. The Runpod REST address answered 502 twice (to retry).
- 20:45 Literature search starts. Notes go to `notes/`, one file per topic. Search date for all notes: 27 to 28 December 2026.
- 20:50 Read AOS-Bench and CorpGen in full (`notes/closest_two.md`). At ten jobs, two of AOS-Bench's five systems show no clear loss.
- 20:55 Claude prices checked on the live pricing page: Sonnet 5.6 $2 in, $10 out, $0.10 cache read; Opus 5.6 $4, $20, $0.20 per million tokens.
- 21:00 `planning/cost.py`: the first guess of $40 (Sonnet) and $85 (Opus) for 10 jobs, 2 sides, 2 repeats, 50 calls a job is about right ($38 and $75 at middle settings).
- 21:00 `planning/power.py`: 10 jobs with 2 repeats is two long chats and cannot support a general statement about the gap.
- 21:10 The starting belief "no test compares real jobs in one conversation with one session each" is FALSE as worded. Switch-SWE (Nov 2026) does it for coding with fixed requests; MURMUR does it for many users with short tasks. The claim must be narrowed (`notes/closest_work.md`, `notes/forgetting.md`).
