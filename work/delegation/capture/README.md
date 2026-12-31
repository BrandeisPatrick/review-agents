# Missing work or missing evidence?

The [frozen demonstration](../RESULTS.md) checks whether specific scripted actions took place. Its strict checks can reject a different workflow. This separate offline reader preserves what a worker actually did without giving it a research score.

| Situation | What the reader records |
| --- | --- |
| A complete conversation has no submission or report | An empty work list |
| A wrong cart was selected or a form was denied locally | Item, supplier, quantity and price compared separately from exact quote identity, or the local denial |
| A program failed or returned an unexpected shape | The recorded execution outcome |
| A message was accepted while the worker was parked | Pending mail unless a later worker view includes it |
| The manager reported before a worker acted on the same clock tick | The recorded effects available before that report |
| A reply explicitly said it was refused or truncated | A terminal reason and no full work summary |
| A response was lost, a recorded action disappeared or a receipt conflicted with the store | No ordinary work summary |

The [session adapter](session.py) records an explicit raw response before accepting an action. An explicit stop cannot be inferred from the absence of a later action. The `capture_to` helper stops on an ordinary tool exception and saves the event prefix under `partial/`. A real process crash or disk failure may still lose records. A withdrawal without a matching grant cannot create an authorization. A changed job handle can leave the selected terms identical while invalidating the exact quote. The demonstration grants permission only for an exact match. The [reader](reader.py) checks an independently kept commitment, reconstructs all views, and checks the application evidence relevant to what was attempted. It reports a saved file's time separately from the presence of that file.

## Verification

Twenty-seven additional generated checks passed. They use stand-in tool observations, including a fake runner and a small local SQLite store. The deadline helper check compares the absence of a save, a save at the boundary and a later save. A separate read-only replay of all 37 sealed records agreed with each earlier integrity finding and the resulting decision to withhold a work summary. It did not compare every work field. There were 31 usable records, two delivery failures, two false confirmations and two lost acknowledgments. No applications or models were rerun to obtain these additional findings.

```sh
PYTHONPATH=work python3 -B -m unittest delegation.capture.checks -v
```

This is a descriptive engineering aid. A complete record and reproducible behavior are separate questions. A different valid repeat output sets a disagreement flag. A malformed output has no comparable batch order and leaves the comparison unknown. The raw-response format was exercised on generated cases only. The original traces have no raw refusal or truncation field and cannot retroactively establish one. No production provider adapter, human adjudication, model scores or revised study thresholds were approved. Use the independent commitment from before interpretation. Generating a new digest from an unknown copy cannot authenticate it.
