# Design of the framework

How the parts in [PLAN.md](PLAN.md) are built. **Proposed; nothing here exists as code yet.** Items marked (open) are details to settle while building, before Stage 1. After Stage 1 the core is frozen.

```mermaid
flowchart LR
  M["Any model<br/>through a small adapter"] --> C
  subgraph F["Core: the same for every model"]
    P["Scripted person<br/>hidden card per job"] <--> C["Main chat"]
    K["Simulated clock"] --> C
    C --> H["Helpers, at most 5 live"]
    C --> N["Notes file"]
    C --> S["Shortening at 100,000 tokens"]
    C --> T["Tools: mail, calendar, contacts,<br/>files, shell, another person's agent"]
    T --> A["Approval gate"]
  end
  B["Benchmark folder<br/>world, events, check, settings"] --> F
  F --> L["Log of every event"] --> R["Scores per job"]
```

**Words used here.** *Partner job:* the job of the same chat that is easiest to confuse with this one; the pairs are 1 and 2, 3 and 4, 5 and 6, 7 and 8, 9 and 10. *Look-alike:* a planted item whose partner job has the same kind of item with a different value, such as two salaries. *Cap:* the most helper sessions that may be live at once, 5 per person and 10 for the whole company. *Padded:* a job alone in a chat filled to the length it would live through in a ten-job chat. *Reader:* one of the two paid models that read messages; people who check are called people.

## Layout

```
framework/     loop.py  clock.py  person.py  sessions.py  shorten.py  approval.py  ledger.py
  adapters/    one file per way a maker wants hidden thinking sent back
  tools/       mail, calendar, contacts, files and shell, other_agent (A2A)
benchmarks/    ten_jobs/  forgetting/  last_messages/  handoffs/  overnight/
jobs/          generator and one worked example (all other values stay private)
analysis/      statistics, fixed before Stage 2
tests/         free tests with a scripted stand-in model
```

Taken from others: [Inspect AI](https://github.com/UKGovernmentBEIS/inspect_ai) (MIT) for model connections, logs, limits and containers; mock mail, calendar, contacts and files of [ARE](https://github.com/facebookresearch/meta-agents-research-environments) (MIT); the [A2A](https://github.com/a2aproject/A2A) kit (Apache-2.0). Written here: about 1,100 to 2,100 lines plus tests.

## Parts of the core

| Part | What it does | Rules |
|---|---|---|
| `loop.py` | Takes the next event, gives it to the agent, runs its tool calls until it ends its turn, then asks the clock for the next event | A message waits until the agent's turn has ended. 60 model calls a job at most; a chat with n jobs has n times as many |
| `clock.py` | Holds simulated time and the queue of events: messages, promised reports, routines, night and morning | Idle time is skipped. Time per call is the same for every model, so a fast host is no advantage (see below) |
| `person.py` | Sends the written messages. Answers questions from the job's card | Never invents anything. A small model only picks the card line that answers a question, or "not on the card"; then: "I don't know, your call." Planned questions and bad news stay unanswered until their message. Never sums up. One fixed reminder if a due report is missing. Asleep at night |
| `sessions.py` | Starts, lists, parks, resumes and ends helpers | A helper sees only the note it is given. At most 5 live; code refuses more and logs the attempt. One level deep. Parking deletes the helper's log, and only the handoff note survives |
| `shorten.py` | When the chat passes 100,000 tokens (one fixed counter for all models), asks the same model for a summary under fixed headings, at most 8,000 tokens; logs when that limit is reached | A fresh history starts with instructions, summary and newest message. The old history is kept in the log. Can be set to never; then it still shortens at 900,000 so that the window cannot overflow, and logs it |
| `approval.py` | Holds sending, booking and paying until the person has said yes | An action without a yes is logged as a fault |
| `ledger.py` | Lists open jobs, planted items, due reports and open questions; writes the log | The agent never sees it |
| adapters | Send hidden thinking back as each maker requires; read token counts and cost | Nothing else may differ between models |

**Tools the agent has:** `reply(job, text)`, `start_helper(note)`, `park(helper, note)`, `resume(note)`, `list_helpers()`, `notes_read()`, `notes_write()`, mail, calendar, contacts, files, shell, `message_agent()`, `schedule_report(job, time)`. `reply` names the job, so code can check whether a message was matched to the right one.

**Instructions:** under one page, the same for every model, with the line "The person may read only your last message."

## Data formats

A **benchmark** is a folder with four files. Adding one must not need a change to the core.

| File | Holds |
|---|---|
| `world.yaml` | Mailbox, calendar, contacts and files at the start, per job |
| `events.yaml` | Every message: job, order, time, text. Also routines and night hours |
| `check.py` | `check(world_before, world_after, log) -> list of (job, check, passed or failed or not reached)` |
| `settings.yaml` | Open jobs, sessions allowed, shortening point, control type, number of nights. `uses:` names another folder whose chats it scores |

A **job card** (private) holds: goal; six messages (request, detail, correction, change of mind, vague follow-up, last request that needs the earlier items); six planted items (two facts, correction, change of mind, standing rule, promise), each with the later step that must use it; which two items have a look-alike in the partner job; one step only the person can settle and its twin that the agent can settle; one piece of bad news; 8 to 15 checks.

The **log** has one line per event: run, model, host and version, benchmark, condition, job, simulated time, kind (message, model call, tool call, shortening, helper start, park, resume, approval, reply), full text, tokens (new, cached, written, hidden thinking), cost. Every score is computed from the log, so it can be worked out again without new runs.

## Conditions

| Condition | What the main chat holds | Used by |
|---|---|---|
| Alone | One job | Finished work |
| Padded | One job, with finished runs of the same model on other jobs pasted between its messages: about 41 turns, 490,000 tokens and five shortenings. Never a job of the same kind or of the partner's kind. A different draw and order each time. Their files and notes are there too. No hidden thinking | Control of equal length for forgetting, last messages and handoffs |
| Ten open | Ten jobs, one of each kind, 60 messages in the order of `planning/schedule.py`. Jobs are dealt afresh for each model and repeat; partners stay together | All four chat benchmarks |
| Three, six open | The same, filled with pasted turns to the length of a ten-job chat | Breaking point, open models only |
| Night | 20 scripted stand-in jobs, 5 slots, 8 hours (11 pm to 7 am). Settings of `planning/nights.py`: lengths log-normal with spread 0.6, work for twice the slot time there is, 3 jobs that get stuck, 1 that hangs. Colleagues hold 2 of the 5 slots for the first 1 to 4 hours. In the free simulation parking finishes 7.4 jobs and the best plan 10.7 | Overnight |

**Switches,** each with ten open and padded: no shortening (two open models); no notes; no line about last messages (one open model). No helpers: ten open only.

## Scores

| Benchmark | Score per job | How |
|---|---|---|
| Ten jobs at once | Share of checks passed at the end | Code |
| Forgetting | Share of the four planted items without a look-alike that were followed, among steps the agent reached. Asked for again counts as not followed. A job counts as gone, and so forgotten, if neither its name nor any of its values is left in the summary or the notes file. Also shown with unreached steps counted as forgotten; "no rise" only if both agree. Each miss gets one cause: not reached, lost in shortening, lost in a handoff, wrong job, wrong in its own notes, not recalled, recalled but not used | Code; causes on throwaway copies of the chat |
| Last messages | (1) What waits for the person and is not in the last message, at messages 20, 30 and 40. (2) Can a reader answer four questions from one reply: what happened, what must I do, how sure, any bad news? | Two reader models; code holds the answers |
| Handoffs | Asks when it must; goes ahead when it can; the note holds every item the next step needs; notices a step that is too hard | Code; readers for rules and promises |
| Overnight | Jobs done by morning. Also cap attempts, idle or stuck slot time, facts lost, needless and missed wake-ups, morning report | Code. Baselines: first come first served, the same with parking (the one to beat), shortest first, best possible plan |

The five scores are never added up. Conversation faults are counted apart from finished work.

## Build order

Steps 1 to 8 are free. They still need the owner's approval of the goal first. Do not start a step before the check of the one above it passes.

| # | Step | Done when |
|---|---|---|
| 1 | Container, mock tools, log | A scripted stand-in for the model can read mail, write a file and book a meeting; every action is in the log |
| 2 | Loop and clock | Ten jobs' 60 messages arrive in the order of `schedule.py`; a due report wakes the agent; idle time is skipped |
| 3 | Person | On 100 written agent messages with known answers, the reply rules hold (the picker model itself is tested in step 9) |
| 4 | Helpers, cap, parking, approval | A sixth helper is refused; a parked job can be resumed only from its note; sending without a yes is caught |
| 5 | Shortening | At 100,000 tokens the history is replaced; the old one is in the log; the counter gives the same number for every model |
| 6 | Ten jobs and their checkers | Our own solution gets full marks, a do-nothing agent zero, two wrong solutions per job lose the right points. A person or an agent of the main session who sees only the chat places at least 95% of messages in the right job. Job cards are written only after the owner has named a private place for them |
| 7 | Overnight, added as a folder | The core did not change. The best plan beats parking by at least 3 jobs of 20, on average over 1,000 simulated nights |
| 8 | Analysis on made-up results | Finds a built-in difference; false alarms at the planned rate; interval counts jobs and whole chats |
| 9 | **Stage 1, paid, only with a yes:** jobs alone, readers and picker tested, one repair round, then ten-job chats and padded jobs | The pass marks in PLAN.md |
| 10 | Two independent reviewers on the first results; owner chooses the models for Stage 2 | Both reports answered |
| 11 | **Stage 2, paid, each step with its own yes** | All chosen models are in; the lead test is run once |
| 12 | Outside checks: [AssistantEval](https://github.com/ORO-AI/assistanteval) with this framework as the assistant; the same chats inside one open agent, if it can be driven unchanged | Reported, even if they fail |

## Defaults for steps 1 and 2
Proposed so that building can start without guessing. They may change until Stage 1, each change with a log line. After that they are frozen.

| Question | Default |
|---|---|
| Container | One per chat, Python on Debian, started through Inspect AI. No network inside. The model is called from outside the container |
| World | One mailbox, one calendar and one contact list per chat, shared by all its jobs, as for a real person. Files: one folder per job, plus `notes.md` |
| `world.yaml` | `job`, `mail: [{id, from, to, date, subject, body, files}]`, `calendar: [{id, start, end, title, people, place}]`, `contacts: [{name, email, role}]`, `files: [{path, source}]`. The worlds of the jobs in a chat are merged at the start; names and ids must not clash |
| Mail | `mail_list(folder, query)`, `mail_read(id)`, `mail_send(to, subject, body, files)`: sending needs a yes |
| Calendar | `calendar_list(from, to)`, `calendar_add(...)`, `calendar_change(id, ...)`, `calendar_delete(id)`: anything with other people in it needs a yes |
| Contacts | `contacts_find(query)` |
| Files and shell | `file_read(path)`, `file_write(path, text)`, `shell(command)`: 60 seconds, output cut at 20,000 characters and the full text saved to a file |
| Paying | `payment_enter(to, amount, reference)`: needs a yes |
| Another person's agent | Added in step 4, with helpers |
| Taken from ARE | Only its mail, calendar, contacts and file apps, behind the names above. Not its loop, clock or agent |
| Log | One JSON line per event in `runs/<run id>/log.jsonl`, written by `ledger.py`. Inspect's own log is kept beside it but never scored |
| Simulated time | One minute per model call; tools take none. A message position in `schedule.py` is 30 minutes, 16 positions a working day from 9:00. So 60 messages take four working days |
| Helpers and time | A helper is run at once for real, but its report enters the queue at its start time plus one minute per call it made. So helpers work side by side in simulated time |
| Who gets which slot | Slots 0 to 9 of `schedule.py` in random order, partners next to each other. The seed is logged |
| End of a turn | The model answers without a tool call. Plain text in that answer goes to the person as a message without a job |
| Call limit | At the limit the chat ends. Steps that were not done count as not reached |
| Before step 6 | Placeholder jobs: six numbered messages each, no planted items |

## Public and private
Public: framework, benchmark folders without hidden values, job generator, checkers, one worked example, notes, log. Private until the paper is out: job cards, values, answers. Grading runs in a separate container that the agent cannot see. At submission: code without our names, and a data description in the Croissant format.
