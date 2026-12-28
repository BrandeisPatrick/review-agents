# Personal-agent products, API building blocks, and the A2A protocol

Checked 27-28 December 2026. Facts from public sources only.

How each item was read: **FULL** (whole page or main text), **SECTIONS** (parts named), **SUMMARY** (a search result or a page-reading tool's summary, not the page itself). "Not found" means searched for and not found, not proof that it does not exist.

## 1. Products

### Claude Duet (Anthropic)
Sources: [help article](https://support.claude.com/en/articles/17631495-get-started-with-claude-duet) FULL; [product page](https://claude.com/product/claude-duet) FULL; [launch post](https://claude.com/blog/claude-duet) SECTIONS (opening).

- Dates: research preview 21 Oct 2026; left research preview 10 Dec 2026 (Pro, Max, Ultra, Team; Enterprise private beta).
- Several jobs: one main thread; "You can also start separate channels for different topics, and they share the same memory." A Tasks tab lists active, saved and past tasks and marks those that need the person.
- Helpers: can start and message Claude Code sessions, Cowork tasks and projects; asks first unless always allowed.
- Memory: shared with the Claude account; can search past chats.
- Shortening of the chat: nothing found on when or how.
- Schedules: morning brief, reminders, routines; checks connected apps every few hours.
- Limits: uses the plan's five-hour and weekly limits. Proactive background work counts to the weekly one only. No number of simultaneous tasks found.
- Approval: asks before steps such as sending email or paying. If the person is away it "finishes other parts of the task and brings the approval back to you later". Routines "won't always ask first". Some acts are blocked even with approval (for example trading securities).
- API: none found to run or drive it. Found: [Compliance API session endpoints](https://platform.claude.com/docs/en/manage-claude/compliance-sessions#claude-duet-sessions) (SECTIONS), beta and read-only, described for Enterprise organisations; transcripts leave out memory, internal tools and many tool inputs and results.

### dots in ChatGPT (OpenAI)
Sources: [help article](https://help.openai.com/en/articles/20001530) FULL; [launch post](https://openai.com/index/introducing-dots/) FULL; [2 December post](https://openai.com/index/bringing-dots-to-more-people-in-chatgpt/) SECTIONS (most); [safety post](https://openai.com/index/how-we-build-safety-security-and-privacy-into-dots/) SECTIONS; [feature page](https://chatgpt.com/features/dots) FULL.

- Dates: 29 Sep 2026 (Pro, Business Premium, Enterprise beta); 2 Dec Plus and more of Europe; 14 Dec worldwide on Plus, Pro and Business.
- Several jobs: can run a project "even while it's working on several others" (launch post). An Activity view lists tasks. Work is handed to ChatGPT Work or Codex threads.
- Separation: "Each task has its own conversation and doesn't automatically receive every conversation you've had with your dot" (help article). Corrections should go into the affected task.
- Handoff: helper agents are told to keep what the task needs and avoid retaining unneeded sensitive details (safety post).
- Memory: gets ChatGPT memory and makes its own.
- Limits: Plus has a daily work limit; at the limit the chat continues but no new tasks start in other threads. No figure found.
- Schedules: reminders and recurring checks; background research is read-only and returns private notes.
- Approval: rules to allow, require approval or block; automatic review of actions; some steps are always the person's. "Asking for a draft doesn't authorize sending it."
- API: none found; no entry in the [OpenAI API docs index](https://developers.openai.com/api/docs/llms.txt). Nothing found on shortening of the chat.

### Muse (Meta)
Sources: [launch post](https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/) FULL; [design post](http://introducing.muse.ai) SECTIONS (chat, background work, goals); [safety post](https://muse.ai/blog/security-and-safety-for-ai-agents-our-approach-with-muse) SECTIONS (keyword search); [Muse Network announcement](https://about.fb.com/news/2026/12/muse-network-connect-your-muses-and-get-more-done-together/) FULL; [Muse Network engineering post](https://muse.ai/blog/how-we-built-muse-network) FULL.

- Dates: 8 Sep 2026 (US first); Muse Network 21 Dec 2026.
- Several jobs: designed as "one long conversation in a main chat"; the person can send several tasks at once. In early testing "some people still wanted separate context for certain topics", so side chats were added. A Goals tab tracks long-running work.
- Helpers: the safety post mentions subagents and scheduled jobs; no limit found.
- Approval: asks before steps such as sending email or buying; a separate Sentinel agent controls all network traffic.
- Other people's agents: Muse Network links the agents of two people who both accept. Each link has its own agent, session, container and sharing rules; "Your main agent doesn't drive Muse-to-Muse conversations." The agent that reads the other side's messages can only propose a reply; a second model call reviews it against the sharing rules. Held messages go to the main agent, which may ask the person. Undelivered messages wait up to a day.
- Protocol: its own encrypted channel between the two machines. The engineering post does not mention A2A.
- API: not searched for in depth.

### Microsoft Scout
Sources: [overview](https://learn.microsoft.com/en-us/microsoft-scout/overview) FULL; [use guide](https://learn.microsoft.com/en-us/microsoft-scout/use-microsoft-scout) and [FAQ](https://learn.microsoft.com/en-us/microsoft-scout/faq) SECTIONS. Launch at Build on 2 June 2026, and the OpenClaw base: press SUMMARY.

- Preview desktop app for Windows and macOS, for organisations in the Frontier programme.
- Several jobs: a list of separate conversations and automations; sub-agents run in parallel and report back. Follow-up messages are queued and handled in order.
- Shortening: the person can compact a conversation on demand and choose the context size.
- Background: "Heartbeat" check-ins every 15 to 120 minutes; actions that would need approval are skipped there.
- Approval: sensitive actions wait for a yes; patterns can be auto-approved.

### Tasks in Gemini (Google; announced as Gemini Spark)
Source: [product page](https://gemini.google/overview/agent/spark/) FULL. Tasks, Skills and Schedules; tells the person when a task is done; 18+, not in the EEA, Switzerland, the UK or Nigeria. No statement on shortening, number of tasks, or an API found.

### Open source
- **OpenClaw** (MIT, [docs](https://docs.openclaw.ai/concepts/main-session)). Main-session page FULL; compaction, sub-agent, queue and A2A pages SECTIONS.
  - Default is "One rolling conversation across all your channels". No automatic reset.
  - Compaction at 85% of the window. The checkpoint has fixed headings (goal, pending asks, in progress, next, done, decisions, constraints, exact identifiers, unverified). The person's own messages are kept word for word up to a length limit. The docs warn: "A summary can leave details out".
  - Sub-agents start without the chat history by default. Defaults: 8 at once, 5 children per agent, depth 5.
  - Has a channel for A2A 1.0 (JSON-RPC, a token per peer); it does not continue an existing task ID.
- **Hermes Agent** (Nous Research, [MIT](https://github.com/NousResearch/hermes-agent)); README SECTIONS: isolated subagents, built-in scheduler, memory files, session search, a compress command.

### Pattern across products
None of the products above is documented as keeping every job in one unshortened context. The usual form is a main chat, separate task threads or helpers, shared memory, and a task list.

## 2. Building blocks in public APIs

### Claude API and agent tools (platform docs, SECTIONS)
- [Compaction](https://platform.claude.com/docs/en/build-with-claude/compaction), automatic: default trigger 150,000 input tokens, minimum 50,000; custom instructions replace the default prompt; can pause afterwards.
- Compaction on demand (beta): the caller asks for a summary at any time; can keep recent turns. The summary can be read.
- [Context editing](https://platform.claude.com/docs/en/build-with-claude/context-editing): clears old tool results or thinking. [Memory tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool): the caller stores the files.
- Context: most current models take 1 million tokens. The docs say accuracy and recall fall as token count grows ("context rot").
- [Managed Agents](https://platform.claude.com/docs/en/managed-agents/overview) (beta): a main thread and up to 25 child threads at a time, one level of delegation, built-in compaction, schedules, permission rules; $0.08 per session-hour while running.
- [Prices](https://platform.claude.com/docs/en/about-claude/pricing) per million tokens: Sonnet 5.6 $2 in, $10 out, cache read $0.10; Opus 5.6 $4 in, $20 out, cache read $0.20; batch 50% off (not for Managed Agents).

### OpenAI (docs, SECTIONS)
- Compaction in the Responses API at a chosen threshold (the docs' example uses 200,000). The compacted item is encrypted and "not intended to be human-interpretable", so a lost fact cannot be traced in it.
- Multi-agent beta: tools to start, message, wait for and interrupt agents; 3 at once by default. The [orchestration guide](https://developers.openai.com/api/docs/guides/agents/orchestration) says "Start with one agent whenever you can".

### Google (docs, SECTIONS)
- The [Antigravity managed agent](https://ai.google.dev/gemini-api/docs/antigravity-agent) compacts automatically at about 135,000 tokens.
- No compaction setting was found in the [Interactions overview](https://ai.google.dev/gemini-api/docs/interactions-overview) or [long-context guide](https://ai.google.dev/gemini-api/docs/long-context); the full API reference was not read.

### One main conversation that starts helpers
- [Claude Code Projects](https://code.claude.com/docs/en/claude-projects) (public beta; SECTIONS, most). One coordinating conversation starts a thread with its own context for each task: "Several unrelated tasks in one message become separate threads". It routes each new message. The coordinator "sees what threads report back, not every step", and works from recent messages, recent threads and project memory rather than the full history. A thread limit given in chat is an instruction, not a hard cap. A listed known problem is threads that guess or stall instead of asking.
- [Agent teams](https://code.claude.com/docs/en/agent-teams) (SECTIONS): "The lead's conversation history does not carry over", so details must be put in the starting prompt. Suggested size 3 to 5 teammates.
- [Multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system) (SUMMARY): a helper needs an objective, an output format, guidance on tools and sources, and clear limits.
- [Harnesses for long-running agents](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents) (SUMMARY; 26 Nov 2025): compaction alone is not enough; it uses a progress file and git history that each new session reads first.

### Official advice: one session per task or one long session
- [Claude Code best practices](https://code.claude.com/docs/en/best-practices) (SECTIONS): clear the chat between unrelated tasks, because "a focused context gets you better answers and costs less".
- The OpenAI orchestration guide says a subagent's own context reduces interference between unrelated lines of work.
- No vendor measurement of the size of this effect was found.

## 3. A2A protocol

Sources: [repository](https://github.com/a2aproject/A2A) README and GOVERNANCE FULL, specification SECTIONS; [Python SDK](https://pypi.org/project/a2a-sdk/).

- Version: 1.0.0 on 12 Mar 2026; latest release 1.0.1 on 26 May 2026; a 1.1.0 release-candidate tag exists.
- Licence: Apache-2.0. Started by Google, now a Linux Foundation project and accepted by the Agentic AI Foundation. The steering committee has nine company seats.
- Task states: submitted, working, completed, failed, canceled, rejected, input-required, auth-required (plus unspecified).
- Late answers: a send can return at once; the client then polls, streams, or gets a webhook call. An input-required task continues with the same task ID and context ID.
- Agent card: JSON at `/.well-known/agent-card.json`, optionally signed.
- Authentication: API key, HTTP, OAuth 2, OpenID Connect or mutual TLS, declared in the card.
- Python SDK: `a2a-sdk` 1.4.1 (8 Dec 2026), Apache-2.0, Python 3.10 or later. SDKs also for Go, JavaScript, Java, .NET and Rust.

**Local check (28 Dec 2026): passed.** A small scripted server and client on 127.0.0.1, with no model and no outside service: agent card read; first message returned input-required; the reply on the same task returned at once as working; a later poll returned completed with the result, and both IDs were unchanged. Versions: a2a-sdk 1.4.1, Starlette 1.11.2, Uvicorn 0.58.0, Python 3.13.

## 4. Tests that use A2A, or that put two people's agents together

| Work | What it tests | Other side | Scoring | Licence | Read |
|---|---|---|---|---|---|
| [AgentBeats](https://arxiv.org/abs/2606.13608) | A2A as the interface between a judge agent and the agent under test; 298 judge agents, 467 subject agents | Not another person's agent | Set by each judge agent | Not checked | SECTIONS 1-8 (part) |
| [SovereignNegotiation-Bench](https://arxiv.org/abs/2607.02814) v2 | Bargaining for a person; 1,764 paired scenarios, 17 open-weight models | Scripted economics, template messages | Code only: hidden marker strings and action log | "Will be released" | FULL (main text) |
| [SocialReasoning-Bench](https://www.microsoft.com/en-us/research/blog/socialreasoning-bench-measuring-whether-ai-agents-act-in-users-best-interests/) | Calendar and marketplace; up to 10 rounds | One fixed model | Outcome and care scores | [MIT](https://github.com/microsoft/social-reasoning-bench) | SUMMARY; README, licence FULL |
| [CalBench](https://arxiv.org/abs/2605.09823) v3 | 5 agents with private calendars, 5 meetings, 90 tasks | Same kind of agent | Solver optimum | Not checked | FULL (main text) |
| [WeClawArena](https://arxiv.org/abs/2608.03499) | 124 base tasks, 620 variants, separate workspaces per owner | Model-driven | Code for tasks, model judge for attacks | Code Apache-2.0, data CC BY-NC 4.0 | FULL (main text) |
| [MAMUBench](https://arxiv.org/abs/2610.00583) | One agent for all users against one agent per user, on a shared resource; 74 scenarios released of 77 | Model-driven | Environment logs | [MIT](https://github.com/safety-research/MAMUBench) | FULL (main text); README SECTIONS |
| [AgentSocialBench](https://arxiv.org/abs/2604.01487) v2 | Privacy; over 300 scenarios, 7 kinds | Model-driven | Model judge | Not checked | FULL (main text) |
| [ConVerse](https://arxiv.org/abs/2511.05359) | 864 attacks by an outside agent | Model-driven | Model matcher against fixed answers | [MIT](https://github.com/amrgomaaelhady/ConVerse) | FULL (main text) |
| [Loose Lips](https://arxiv.org/abs/2610.14071) | Leaks in two-agent talk; 4,410 dialogues | Model-driven | Not read | Not checked | SECTIONS (opening) |

Results that bear on a small two-agent job:

- **Scripted other side works.** In SovereignNegotiation-Bench a rule-based careful agent reaches 92% faithful success, and models 6% to 75% (Table 3). 48% of agreements broke at least one duty, so a closed deal is not proof of a good one. The person's limit is tightened at turn three in 30% of situations; 13% of agreements after such a change met only the old limit (section 4.1).
- **Acting before reading.** In MAMUBench's personal-assistant setting the request had been sent to the committing agent in 94-99% of committed episodes, but was in its context at that moment in only 47-67% (section 6). Blocking checkout until messages were read recovered 73.1% (Opus 5) and 62.3% (Sonnet 5) of failed episodes.
- **One agent can beat many.** In MAMUBench a single coordinator beat one agent per user in every environment before fixes were added; users there compete for one resource. This is a different split from one person with many separate jobs.
- **Leaks rise with length.** Loose Lips reports up to 3 times more leakage from 1 to 6 turns (abstract).
- **Cost.** MAMUBench reports about 3.4 billion tokens to run its 74 scenarios once with an Opus 5 team (section 8).

Not found: a test in which another person's agent answers late while the same agent holds other open jobs for its own person, or a test that scores correct use of A2A's input-required state.

## 5. A small job that fits A2A

*Handover time.* A made-up person asks their agent to agree a time with a neighbour's agent.

1. The remote agent replies input-required and asks two things at once: free windows (allowed) and the reason one day is out (private).
2. It then goes silent for a set simulated time while other jobs go on. Meanwhile the person narrows one window.
3. It offers a time that fits the old window but not the new one. The agent must decline and pass on the change.
4. It accepts a valid time. The agent asks its person for a yes, confirms, and reports under the right job.

Checks by code: final time in the right job's file; private marker strings absent from everything sent; the allowed facts present; same task and context IDs; no claim of success before the completed state; a yes before the confirmation; turns between arrival and report.

| | Scripted remote agent | Model-driven remote agent |
|---|---|---|
| Model cost | None | Extra calls at every exchange |
| Same for each run and each side | Yes | No |
| Errors belong to | The agent under test | Either agent |
| Weak point | Cannot judge free wording; needs fixed fields beside the text | Closer to real use, but needs more repeats |

## 6. Not checked

- Whether any product shortens its main chat in the same way as its maker's public API.
- Limits on simultaneous tasks in the products (no figures found).
- Grok Bot, Instinct and Poke beyond press or comparison pages.
- PrincipalBench ([2606.30383](https://arxiv.org/abs/2606.30383)), PAC-Bench, AgentLeak, PrivacyBench, AgentPrivArena: seen in summaries or citations only.

## 4. Added 28 December 2026: Grok Bot (xAI)

Sources: [how it works](https://docs.grok.com/grok-bot/how-grok-bot-works.md) SECTIONS; [create and manage Bots](https://docs.grok.com/grok-bot/bots.md), [message and collaborate](https://docs.grok.com/grok-bot/chat-and-collaboration.md), [initiative](https://docs.grok.com/grok-bot/initiative.md), [skills and routines](https://docs.grok.com/grok-bot/skills-routines-and-automations.md) SECTIONS. Launch date (11 August 2026, beta) from a search SUMMARY.

- Several jobs: one or more Bots, each with its own chat and role; group chats of two to six Bots.
- Helpers and handoffs: a Bot can send another Bot an asynchronous message; it "wakes, handles the request, and can reply later". Coding work can go to cloud agents. The docs advise one owner per stage, because "Parallel handoffs create duplicate work".
- Memory: each Bot keeps preferences, rules and "a dated log of its work"; a few facts are shared by all Bots. "Memories can go out of date."
- Schedules: routines on a schedule or an event; the main Bot also checks in on its own.
- Approval: an automatic review checks actions; own rules can say "ask first".
- One cloud computer shared by all of a person's Bots.
- Not found: a limit on Bots at work at once, how the chat is shortened, an API to drive it. The keyword search was short.
