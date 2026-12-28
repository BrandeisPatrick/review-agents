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
One data set store, `review-agents-private`, in the owner's account. Nothing in it is needed to go on, except the name of the Claude key in decision 3 of [HANDOFF.md](../HANDOFF.md).

| Where | What |
|---|---|
| `reviews/` | Full reports of the independent critics (8 files) and of three pick-up tests (3 files) |
| `plan-page/` | The owner's plan page and its source |
| `downloads.md` | List of the papers and code repositories read, with versions |
| `README.md` | What is inside; the name of that key |
| `job-cards/`, `runs/` | Do not exist yet. The places for hidden job cards, values and answers, and for the logs of runs |

Sizes and checksums stand in the store itself (`MANIFEST.txt`).

## Not kept
- Copies of papers and code repositories downloaded for the reading notes: other people's work, can be fetched again. Links stand in the notes in `paper/`.
- Scratch files, pictures of the plan page and older drafts of it.
