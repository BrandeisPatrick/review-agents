# Separating unfinished work from broken evidence

This is a supplemental software check. Preserve the entire frozen run and its strict verifier. Do not rerun the application suite, use the prediction key, change study scoring or start a provider connection. Use generated unit traces and read-only replay of existing development records after the evidence commitment.

## Problem

The d2 verifier enforces required scripted actions such as editing two files and meeting a deadline. They reveal whether a planned intervention ran. A real worker may use another valid approach, write a program that crashes, select an ineligible cart, fail to submit anything or report prematurely. An absence of work in a complete trace must remain distinct from a missing trace.

## Proposed behavior

- Use a separate reader for descriptive outcomes. Do not issue passes, grades, quality scores or study verdicts. Use the existing scheduler and ordered records. Require a complete trace and consistent tool observations before describing ordinary work.
- Record work as observed. Cover absent submissions, missing reports, last write time, wrong selection, unmet requirements, local denials and program errors. The timing or absence of an expected step is recorded separately. A different valid method can receive the same behavioral description as a scripted one.
- If a reply ends in refusal, truncation or an invalid action, stop with the reason and retain the partial record. Do not add fabricated actions. A tool exception, missing or contradictory observation, failed delivery or lost acknowledgment is an evidence problem. Never silently score or retry it.
- Check for missing and corrupted traces separately, including records with newly computed hashes. Where possible check saved file contents, program behavior and transactions independently. Keep open any condition not supported by the evidence.
- Use controlled, generated unit checks for the additional paths. Replay the 37 existing application records read-only to compare integrity findings. No additional application episodes, user data, model calls or spending. A new protocol and approval are required to define how actual research results would be scored.
