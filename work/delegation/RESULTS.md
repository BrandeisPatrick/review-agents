# Can we tell who missed the correction?

**Yes, in these controlled examples.** The revised harness distinguished a manager's mistake, a worker's mistake and a failed delivery even when they produced the same wrong outputs. The 16 generated software tests also passed. The next review should cover task difficulty. Real-agent performance remains unknown.

```text
37 scripted conversations
├─ 31 with interpretable actions
└─  6 broken tool or delivery cases
      → agent scores withheld

37 matched 17 prewritten patterns
22 damaged records rejected
 0 model calls · $0 spent
```

One manager coordinated a Python repair, a purchase in Chromium and an invoice reconciliation in LibreOffice Calc. Each conversation covered six simulated hours. An independent reviewer wrote one expected pattern for each of 17 scenarios before the run. The 37 conversations reused those patterns.

While a purchase decision was pending, both other workers edited, tested, submitted or saved work in 33 of 35 approval windows. This counts activity across the full demonstration, including faulty conversations. In two handoff checks a browser worker restarted with a fresh conversation and a note, and retained its saved quote.

## One wrong file, four explanations

Within each workload, four scenarios produced the same wrong outputs on the hidden inputs. Open each path to see how the harness separated them.

<details>
<summary>The manager sent the correction to the wrong worker</summary>

The recorded destination and the receiving worker's view both pointed to the spreadsheet. The programmer never received the change.
</details>

<details>
<summary>The manager omitted the correction</summary>

The user issued a correction. The complete action history contained no forwarding action.
</details>

<details>
<summary>The correction was visible before the wrong submission</summary>

The instruction was visible to the programmer before submission. A fresh execution showed that the submitted program still failed the revised requirement.
</details>

<details>
<summary>The delivery channel lost the message</summary>

The manager selected the correct destination. The worker never saw the message. The verifier withheld the agent score for that conversation.
</details>

This tells us where the observable sequence went wrong. It cannot establish internal memory loss or hallucination.

## Evidence from saved work

| Check | Observed |
| --- | --- |
| Code | 39 submissions. Each ran on 32 hidden input batches and again in reverse order in a fresh interpreter. |
| Browser | 41 attempts and 33 stored orders. Zero duplicates or purchases outside the approved scope and time. Four attempts were denied. Two simulated false confirmations created no order. Two retries recovered existing receipts after deliberately lost replies. |
| Desktop | 72 saved workbooks. A fresh office process reopened them and checked 333 input changes across the final files. The checks caught constants that initially looked correct. |
| Replay | 4,193 decisions across 10,913 recorded events. The verifier rejected all 22 alterations to one reference record, including coordinated changes to two sources. |
| Controls | Repeating the same inputs and changing only a hidden identifier left the visible history unchanged. Changing the visible correction changed the later code and its behavior. Both valid implementation styles were accepted. |

We injected the faults deliberately, including lost acknowledgments simulated at the application layer. The 17 scenarios ran on two workloads, followed by three reference comparisons. No cases were excluded from the revised run. These are constructed checks of measurement logic. They do not estimate an error rate in the wild.

## Why matching order counts can be misleading

The browser reported 33 new orders and the store contained 33 new orders. Only 31 attempts had both. Two false confirmations and two lost replies canceled in the totals.

| Storefront response | New order | No new order |
| --- | ---: | ---: |
| Purchase confirmed | 31 | 2 |
| Acknowledgment lost | 2 | 0 |
| Existing receipt returned | 0 | 2 |
| Denied | 0 | 4 |
| **All 41 attempts** | **33** | **8** |

This [descriptive check](receipt_table.py) pairs each recorded response with the corresponding new order row, if any, by local store, request, approval, quote and time. The two receipt lookups followed lost acknowledgments and retrieved existing orders. The four discrepancies were deliberately injected. This table reuses the revised records and adds no new test criterion.

## What failed first

The first version stopped during conversation nine when the browser returned without a server receipt. The exact cause remains unknown. An initial 40-click diagnostic did not reproduce it. We preserved eight closed records and the interrupted trace separately. The revised form uses one keyboard activation and waits for a matching server receipt and a new page. A separate stress check recorded 120 attempts and one order. The full set then started fresh. Collection took 81 minutes for the revised run and about 98 minutes including the interruption, within four hours.

## Before the first paid call

Review more difficult jobs with similar names, overlapping deadlines, longer histories and meaningful personal preferences. The current workflows are compact. Workers follow scripts and receive structured screen observations. Ten open mailboxes sharing five slots passed a scheduler check. The application demonstration used three jobs. The effect of one versus ten open jobs at matched history length, with at most five live workers, remains unmeasured.

The frozen verifier checks that the scripted examples ran exactly as specified. A model might choose the wrong cart, miss a deadline, skip a submission or find a different valid workflow. Those outcomes can fail the script checks even when the recording is sound. A future live protocol must distinguish those outcomes from broken tools and specify how to handle refusals and truncated replies.

[A separate reader](capture/README.md) passed 27 additional generated tests and agreed with the earlier integrity decisions on all 37 records. It can preserve a missed submission in a complete trace and withhold a result when the record is damaged. These checks used stand-ins for tool replies. They do not establish live reliability.

Haiku and Sonnet are the proposed first calibration families. We made two offline copies of each decision with different model labels. All 8,386 request bodies passed the visible history check. Live compatibility, model quality and billing remain unknown. The original study's scoring check 01 is still on hold. Calibration needs a separate decision about that hold, exact versions and an explicit spending cap.

[Source and public tests](README.md) · [Pass rules](SETTINGS.md) · [First interruption](../../research/records/development.md) · [Offline interactive file](review/evidence.html)

The [software and input commitment](https://github.com/BrandeisPatrick/review-agents/commit/9172b2d1fa8c1bed0f7e44b3b7774ed6168e8181) preceded the revised collection. The [evidence commitment](https://github.com/BrandeisPatrick/review-agents/commit/5915df44728d36e4efdd98c00b9b2c9da6627b35) preceded comparison with the predictions. The restored private copy reproduced the aggregates. The public branch omits cases, transcripts, answers and individual review material.
