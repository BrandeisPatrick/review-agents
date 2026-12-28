# Data and where it lives

Checked on 28 December 2026. Bring this page up to date whenever a file is added or moved.

**No study data exists yet:** no job cards, no chats, no scores, no model outputs. Nothing has been run.

## Public, in this repository
| File | What | Made from | Bytes | SHA-256 |
|---|---|---|---|---|
| [`paper/job_sources.csv`](../paper/job_sources.csv) | 51 outside sources of jobs and data, with licence and size | reading public pages | 15,093 | `575df2ba986e6df9cc2e342097efee76cf0ca8c512816f3958f85a5a7c92ebe7` |
| [`paper/landscape.csv`](../paper/landscape.csv) | 85 existing tests of agents: what they measure and miss | reading papers and public pages | 22,326 | `b86127669b26d37c51eab4442d30ffe67047d9b5f294d90787f8fbd0f187e20e` |
| [`work/planning/prices.json`](../work/planning/prices.json) | Prices and hosts of models | makers' and hosts' public pages; sources inside | 24,556 | `bc13d835015fa73eecec143a867f17bdcf71cc5ff62eefcc3d61c857b98410e0` |

Check: `sha256sum paper/*.csv work/planning/prices.json`. The git history holds every earlier version.

## Private, on Hugging Face
One data set store, `review-agents-private`, in the owner's account. The hand-over data set in it is described below.

| Where | What |
|---|---|
| `data/` | The 8 tables of the hand-over data set |
| `starter-tasks/` | The files of its 32 tasks, each with its licence |
| `reference/` | Text of the A2A protocol; small mock services and the grading library that eight of the tasks need |
| `tools/` | The script that built the set from pinned sources, and its check |
| `reviews/` | Full reports of the independent critics (8 files) and of three pick-up tests (3 files) |
| `plan-page/` | The owner's plan page and its source |
| `downloads.md` | List of the papers and code repositories read, with versions |
| `README.md` | The full data card: also how to read single fields. And the name of the Claude key in decision 3 of [HANDOFF.md](../HANDOFF.md) |
| `job-cards/`, `runs/` | Do not exist yet. The places for hidden job cards, values and answers, and for the logs of runs |

Sizes and checksums stand in the store itself (`MANIFEST.txt`).

## Data card of the hand-over data set
Made on 28 December 2026 from pinned public sources and from this repository at commit `58f8fb0`. 419 files with the rest of the store, 5.7 MB. **Not study data:** no job of ours is written, no model was run.

**Purpose:** the plan needs 30 made-up jobs of ten kinds. The set gives raw material for each kind.

| Table | Rows | One row is |
|---|---|---|
| `starter_tasks` | 32 | an open task close to one of our ten kinds, with its files, what it gives and what we must add |
| `user_requests` | 935 | one thing a real person asked of a coding agent, in order |
| `task_results` | 709 | the measured result of one model on one open task, from other people's runs |
| `sources` | 51 | an outside source of tasks or logs |
| `tests` | 85 | an existing test of agents: what it measures |
| `papers` | 250 | a paper named in our notes, and how far it was read |
| `frameworks` | 36 | an open framework, benchmark or runtime |
| `models` | 36 | a model with its prices |

Every row has its link, licence, allowed use and date. Load a table: `load_dataset("BrandeisPatrick/review-agents-private", "starter_tasks")`. Check all: `python3 -I tools/check_handover.py` in the store.

**Rules for use.** Copy only what the row allows. Words of real people are for learning the pattern, never for copying: our jobs use made-up people. Never train a model on the tasks. Run foreign files only inside a container.

**What is missing**
- Our own 30 jobs with their hidden cards and checks: they wait for the owner's yes to the goal.
- Whole conversations: only the ten coding tasks have real follow-ups; the 22 others are one request each. No request is labelled as a change of mind, and all 935 are about code.
- A good match for three kinds: a new command in a Go tool, a calendar whose limits change during the job, and a meeting agreed between two people's agents over A2A.
- Difficulty: results for only 5 of the 32 tasks, and none for the six models of the plan.
- Checks by code: an AI judge gives all of the score in 4 tasks and part of it in 4 more. In the coding tasks, the deciding tests are mostly found only inside the reference solution.
- Licences: not checked for the data of 43 of the 85 tests. Where two of our notes differed, the tables carry the stricter reading, so they can differ from the CSV files above.
- Messages labelled by people, needed to check the AI readers.

A fresh agent tested the set and named 15 faults in it. We checked them against the files and corrected the rows, or say so in the card; it has not read the corrected version.

## Not kept
- Copies of papers and code repositories downloaded for the reading notes: other people's work, can be fetched again. Links stand in the notes in `paper/`.
- Scratch files, pictures of the plan page and older drafts of it.
