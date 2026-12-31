# One manager, three workspaces

This is a CPU-only engineering harness for an assistant that manages several jobs for one person. A single user can revise a software request while a purchase awaits permission and a separate spreadsheet still needs work. The manager handles the conversation. Each worker sees its own job, messages and application.

[Read the findings](RESULTS.md) · [Design and references](RATIONALE.md) · [Validation protocol](PROTOCOL.md) · [Pass conditions](SETTINGS.md) · [Diagnostic fields](DIAGNOSTICS.md) · [Recovery](../../research/HANDOFF.md) · [Additional recording checks](capture/README.md)

```text
One user thread
      │
   Manager   ←── worker updates
      │
      ├─ Code       → Python sandbox
      ├─ Purchase   → Browser + store
      └─ Accounts   → Native Calc
                          │
             Inspect saved work
             Replay each decision
```

## Check the public code

Use Python 3.11 or newer on Linux from the repository root. The 16 generated unit tests use the standard library. They create short-lived local data. They need no account, Docker, API key, network access or private case files.

```sh
PYTHONPATH=work python3 -B -m unittest discover -s work/delegation -p 'test_*.py' -v
```

- [Dispatch tests](test_dispatch.py) exercise same-tool isolation, ten open mailboxes, five slots, the decision allowance, role-specific actions and two provider request formats.
- [Store tests](test_store.py) challenge the exact quote, timing, cancellation, retries and concurrent purchase attempts.
- [Timing tests](test_timing.py) inject a withdrawal in both arrival orders and try to reintroduce a superseded instruction.

The application-level demonstration additionally needs protected synthetic inputs, an independent answer file, the local driver and Docker. Do not substitute a public smoke test for that demonstration. A user with only the public branch can check the controller and inspect the implementation. They cannot regenerate the original private run.

## Follow an action

| Step | Record to inspect |
| --- | --- |
| Receive a message | [Dispatcher](dispatch.py) delivers pending updates and processes permission changes before decisions. |
| Choose a tool | [Conversation windows](turns.py) construct each actor's view. A scripted double returns a single role-checked action. There is no network transport for a model. |
| Perform work | [Workbench](workbench.py) confines file edits, browser actions and keyboard input to their own workspace. |
| Save evidence | [Application bridge](isolation.py) receives only the requested inputs and captures observations over bounded JSON channels. |
| Recheck effects | [Evidence reader](evidence.py) replays the timeline, reads the SQLite file and examines the saved cells in the workbook. [Second reader](crosscheck.py) runs a new interpreter and a fresh office process. |
| Test the verifier | [Audit](audit.py) exercises deliberate damage and controlled comparisons. [Collection](collection.py) binds the inputs, timer, executable sources and separate receipts. |

## Rebuild the application image

For an authorized local rebuild on Linux x86-64, use the image pinned in [the Dockerfile](runtime/Dockerfile). The [package lock](runtime/native.lock) holds exact Debian paths, sizes and digests from a signed index. With the verified packages already in the local cache and the base image present, the build has no network access.

```sh
sh work/delegation/runtime/build
```

Where public downloads are authorized, the explicit fetch option in [packages.py](runtime/packages.py) can fill a new cache at `work/private/delegation/infrastructure/debs`. The online mirror can retire a version. In that case recover the matching cached package or use a verified Debian snapshot. Do not silently update the lock. The build includes Chromium and ChromeDriver, Xvfb, keyboard control and LibreOffice Calc. A new image or source change needs its own development record.

## Use boundaries

All application sessions use disposable, non-root containers with a read-only root, no host mounts and no external networking. Chromium communicates with the demonstration shop over container loopback. Its internal sandbox is disabled inside that restricted container. Treat this as an environment for controlled development inputs only. We have not established protection against hostile code, documents or sites.

A decision slot represents ten minutes of virtual time. All runnable workers may advance once after each manager decision. The demonstration uses three active workspaces, one of each kind. The ten-mailbox software check is a simpler test of the scheduler. Neither establishes what a model can manage.

The engineering result cannot open a paid run. See the [current handoff](../../research/HANDOFF.md) for the formal hold and separation of the private and public records.

## Check future message shapes without sending them

The supplemental [message inspection](wire_review.py) reconstructs only a sealed conversation. For each actual decision it builds two in-memory request bodies with non-routable model markers. It checks the complete visible history, tool names, invocation IDs, results and handoff resets. The two forms must agree after removing the model marker. It reports counts and bytes. It creates no client and has no provider transport. Bytes cannot substitute for billed tokens.

Live calibration would require exact supported versions, a separate budget decision, a tested cost cap, handling of version-specific reply formats and an approved study path. No secret is needed to run the public software checks.
