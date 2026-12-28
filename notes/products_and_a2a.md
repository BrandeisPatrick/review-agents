# Products and the A2A protocol (partial notes, 28 Dec 2026)

Status: IN PROGRESS. Reading key: FULL / SECTIONS / ABSTRACT ONLY / SUMMARY PAGE.

## Raw facts gathered so far
- Claude Duet: help article 17631495 (FULL), product page (FULL). Launched 21 Oct 2026 as research preview; out of preview 10 Dec 2026. "Main thread stays in one place"; optional channels share the same memory; Tasks tab; uses plan's five-hour and weekly limits; asks before important actions; checks apps every few hours. No API to run it found; read-only transcripts for Enterprise through the Compliance API (beta), without memory or internal tools.
- dots in ChatGPT: help article 20001530 (FULL), launch post 29 Sep 2026 (FULL), 2 Dec 2026 post (FULL), safety post (SECTIONS). Runs a project "even while it's working on several others"; each task has its own conversation and "doesn't automatically receive every conversation". No API found in developers.openai.com index.
- Claude Code Projects (public beta): one coordinating conversation starts a thread (own context) per task; coordinator works from recent messages, recent threads and project memory, not full history.
- Claude API: threshold compaction default trigger 150,000 input tokens, minimum 50,000; on-demand compaction; context editing; memory tool; Managed Agents (beta) max 25 child threads, one level of delegation, $0.08 per session-hour.
- OpenAI: Responses API compaction (opaque), multi-agent beta (default 3 concurrent), Agents API.
- OpenClaw (MIT): one rolling "main session" by default; compaction at 85% of window; structured checkpoint; A2A 1.0 channel.
- A2A: spec v1.0.1 (26 May 2026), v1.1.0-rc tag exists; Python a2a-sdk 1.4.1 (8 Dec 2026), Apache-2.0.
