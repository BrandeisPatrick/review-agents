# Models we could test: prices, licences, access

Read on 28 December 2026 from the makers' own pages unless marked. US dollars per million tokens. No model was called. Machine-readable copy: `work/planning/prices.json`. Cost per benchmark set: `work/planning/menu.py`.

## Closed frontier models

"Step" means a higher price for long prompts. All models here support tool calling.

| Maker, role | API name | Released | Input | Cached read | Cache write | Output | Step | Batch | Context |
|---|---|---|---|---|---|---|---|---|---|
| Anthropic top | `claude-fable-5-2` | 2026-11-09 | 8 | 0.20 | 10 (1 h: 16) | 40 | none | 50% off | 1M |
| Anthropic high | `claude-opus-5-6` | 2026-12-21 | 4 | 0.20 | 5 (1 h: 8) | 20 | none | 50% off | 1M |
| Anthropic mid | `claude-sonnet-5-6` | 2026-12-21 | 2 | 0.10 | 2.50 (1 h: 4) | 10 | none | 50% off | 1M |
| Anthropic small | `claude-haiku-5-5` | 2026-10-07 | 0.10 | 0.01 | 0.125 (1 h: 0.20) | 0.50 | above 100,000 tokens all prices x5 | 50% off | 1M |
| OpenAI top | `gpt-6.3-astra` | 2026-12-11 | 8 | 0.40 | 10 (12 h: 20) | 40 | above 272,000: input x2, output x1.5 | 50% off | 1.05M |
| OpenAI mid | `gpt-6.2-sol` | 2026-11-17 | 2 | 0.10 | 2.50 (12 h: 5) | 10 | same | 50% off | 1.05M |
| OpenAI low-mid | `gpt-6.1-terra` | 2026-10-26 | 1 | 0.05 | 1.25 (12 h: 2.50) | 5 | same | 50% off | 1.05M |
| OpenAI small | `gpt-6-luna` | 2026-09-22 | 0.10 | 0.01 | 0.125 (12 h: 0.25) | 0.50 | same | 50% off | 1.05M |
| Google top | `gemini-4-carbon` | 2026-11-10 | 4 | 0.20 | free; 5 from 12 Jan 2027 | 20 | none | 50% off | 1M |
| Google high | `gemini-4-neon` | 2026-11-18 | 3 | 0.15 | free; 3.75 from 12 Jan | 15 | none | 50% off | 1M |
| Google mid | `gemini-helium` | 2026-12-18 | 1.50 | 0.075 | free; 1.875 from 12 Jan | 7.50 | none | 50% off | 1M |
| Google mid, older | `gemini-3.8-flash` | 2026-09-02 | 0.75, then 1.50 from 1 Jan 2027 | 0.075, then 0.15 | storage fee for explicit caches | 3.75, then 7.50 | none | 50% off | 1M |
| Google small | `gemini-3.5-flash-lite` | 2026-07-21 | 0.30 | 0.03 | storage $1 per million tokens per hour for explicit caches | 2.50 | none | 50% off | 1M |
| xAI, only current tier | `grok-4.7` | 2026-09-21 | 2 | 0.50 | none listed | 6 | from 200,000: all prices x2 | 20% off | 500,000 |
| Meta top | `muse-wonder-1.0` | 2026-10-12 (a) | 4 | 0.20 | none listed | 20 | none | unknown | 1M |
| Meta mid | `muse-spark-1.3` | 2026-09-02 (a) | 1.25 | 0.15 | none listed | 4.25 | none | unknown | 1M |
| Meta small | `muse-ember-1.1` | 2026-12-08 (a) | 0.07 | 0.002 | none listed | 0.35 | none | unknown | 1M |

(a) Date of the OpenRouter listing, a second source; the maker's own date was not found.

Sources
- Anthropic: [prices](https://platform.claude.com/docs/en/about-claude/pricing), [models](https://platform.claude.com/docs/en/about-claude/models/overview), [release notes](https://platform.claude.com/docs/en/release-notes/overview)
- OpenAI: [prices](https://developers.openai.com/api/docs/pricing), [models](https://developers.openai.com/api/docs/models), [changelog](https://developers.openai.com/api/docs/changelog)
- Google: [prices](https://ai.google.dev/gemini-api/docs/pricing), [changelog](https://ai.google.dev/gemini-api/docs/changelog), [caching](https://ai.google.dev/gemini-api/docs/caching)
- xAI: [prices](https://docs.x.ai/developers/pricing), [model page](https://docs.grok.com/developers/models/grok-4.7), [announcement](https://spacexsi.com/news/grok-4-7). xAI now calls itself SpaceXSI on these pages. No small cheap current model was found; the older `grok-4.3` costs 1.25 / 0.20 / 2.50.
- Meta: [prices](https://dev.meta.ai/docs/pricing-rate-limits), [Muse Ember](https://dev.meta.ai/docs/muse-ember), [OpenRouter list](https://openrouter.ai/api/v1/models)

### Reasoning rules (these affect how the test program must be built)

| Maker | Reasoning billed as output | Can it be limited | Must hidden reasoning go back between tool calls |
|---|---|---|---|
| Anthropic | yes | effort low to max; cannot be turned off on Fable 5.2, Opus 5.6, Sonnet 5.6; can be on Haiku 5.5 | yes, unchanged. On Fable 5.2, Opus 5.6 and Sonnet 5.6, editing earlier history makes the request fail, so after shortening the chat start a fresh history from the summary |
| OpenAI | yes | effort levels; Sol 6.2 and Astra 6.3 refuse `none` | documentation says to pass reasoning items back; use the Responses API for tools with reasoning ([reasoning guide](https://developers.openai.com/api/docs/guides/reasoning)) |
| Google | yes | thinking levels, minimal to xhigh on Helium | yes when you keep the history yourself: send thought steps with their signatures unchanged; the stateful mode does it for you |
| xAI | yes | low to xhigh; cannot be turned off | recommended, encrypted content |
| Meta | yes | minimal to max, **default max**; no `none` | only possible through the Responses API; Chat Completions drops it ([reasoning](https://dev.meta.ai/docs/reasoning)) |
| DeepSeek | not stated on the pages read; assume yes | none, low, high, max | yes with tools: leaving out `reasoning_content` gives an error ([thinking mode](https://api-docs.deepseek.com/guides/thinking_mode)) |
| Moonshot (Kimi) | yes | low, high, max (default max) | yes, as it is |
| Z.ai (GLM) | not stated on the pages read; assume yes | GLM-5.3-Flash: low, high, max | yes, exact original order ([thinking mode](https://docs.z.ai/guides/capabilities/thinking-mode)) |
| Mistral | "increased token usage"; exact billing line not found | yes; levels for Mistral 5 on the model card: low, high, max | recommended; removing it "significantly degrades output quality" ([reasoning](https://docs.mistral.ai/inference/conversations/reasoning)) |
| Alibaba (Qwen4-35B-A3B) | not stated on the pages read; assume yes | off, low, high, xhigh | kept by default (`preserve_thinking`) ([model card](https://huggingface.co/Qwen/Qwen4-35B-A3B)) |
| MiniMax | not stated on the pages read; assume yes | effort setting, **default max**; cannot be turned off on M4 | yes: always add the full response, thinking included, together with the tool result ([guide](https://platform.minimax.io/docs/guides/text-generation)) |

## Open-weight models

"Open weight" means the weights can be downloaded. "Open source" in the strict sense also needs the training data description and code. I found no model here that I could confirm as fully open source, so all are called open weight. The useful difference is the licence: MIT and Apache-2.0 allow almost any use; custom licences add limits.

| Model | Released | Licence | Total / active parameters | Context | Maker's price: input / cached / output | Hosts: input / cached / output | One GPU? |
|---|---|---|---|---|---|---|---|
| [DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214) | 2026-12-14 | MIT | 552B main part, plus 196B memory table / 8B reading, 16B writing | 1M | [0.15 / 0.003 / 0.60](https://api-docs.deepseek.com/quick_start/pricing) off-peak, double at peak | [Fireworks](https://fireworks.ai/pricing) 0.15 / 0.003 / 0.60; [DeepInfra](https://deepinfra.com/pricing) 0.098 / 0.0029 / 0.294; [Together](https://www.together.ai/pricing) 0.24 / 0.0048 / 0.96 | no, files are about 510 GB |
| [Kimi K3.1 Pro](https://huggingface.co/moonshotai/Kimi-K3.1-Pro) | 2026-10-23 (a); weights 2026-11-02 | custom Kimi licence | 2.8T / 104B | 1M | [2.00 / 0.20 / 10.00](https://platform.kimi.ai/docs/pricing/chat); write 2.00 | [Fireworks](https://fireworks.ai/pricing) and [Together](https://www.together.ai/pricing) the same; [DeepInfra](https://deepinfra.com/pricing) 1.90 / 0.19 / 9.50 | no, about 1.56 TB |
| [GLM-5.4](https://huggingface.co/zai-org/GLM-5.4) | 2026-12-01 | custom GLM-5.4 licence | 754B / not stated | 1M | [1.40 / 0.26 / 4.40](https://docs.z.ai/guides/overview/pricing) | [DeepInfra](https://deepinfra.com/pricing) 1.19 / 0.221 / 3.74; [Mistral](https://docs.mistral.ai/inference/pricing) 1.40 / 0.18 / 4.40 | no, about 780 GB |
| [GLM-5.3-Flash](https://huggingface.co/zai-org/GLM-5.3-Flash) | 2026-08-26 | MIT | 320B / 18B | 1M | [0.15 / 0.03 / 0.50](https://docs.z.ai/guides/overview/pricing) | [Fireworks](https://fireworks.ai/pricing), [Mistral](https://docs.mistral.ai/inference/pricing): same | no, over 300 GB at 8 bits |
| [Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B) | 2026-12-03 | Apache-2.0 | 35B, plus 20B word-pair table and 2B helper / 3B | 1M | [0.06 / discount, amount not on page / 0.36](https://www.alibabacloud.com/help/en/model-studio/model-pricing); cached 0.003 and write 0.075 from [OpenRouter](https://openrouter.ai/api/v1/models/qwen/qwen4-35b-a3b/endpoints) | [DeepInfra](https://deepinfra.com/pricing) 0.06 / 0.003 / 0.36 | yes: one H200 at full precision (about 114 GB), or one 80 GB H100 at 8 bits (about 57 GB plus working memory). My calculation, not tested |
| [Mistral 5 Flash](https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview) | 2026-12-17, preview | modified MIT | 422B / 24B | 1M | [0.21 / 0.025 / 0.60](https://docs.mistral.ai/models/mistral-5-flash) | [OpenRouter](https://openrouter.ai/api/v1/models/mistralai/mistral-5-flash/endpoints): only Mistral itself, 50% launch discount | no: 8 H100, 4 H200 or 2 B200 per its card |
| [Mistral 5 Nano](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview) | 2026-12-17, preview | modified MIT | 95B / 7B | 1M | [0.105 / 0.0125 / 0.30](https://docs.mistral.ai/models/mistral-5-nano) | as above | yes: one H100 per its card |
| [MiniMax-M3.1-Flash](https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash) | 2026-10-17 | custom; free for non-commercial use | about 428B / 23B | 1M | [0.15 / 0.015 / 0.60](https://platform.minimax.io/docs/guides/pricing-paygo) | Fireworks and Together the same ([OpenRouter](https://openrouter.ai/api/v1/models/minimax/minimax-m3.1-flash/endpoints)) | no, about 250 GB |
| [Muse Glimmer 1.5 30B](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B) (Meta) | 2026-12-10 | Apache-2.0 | 30B, all active | 1M | not sold on Meta's price page | DeepInfra 0.30 / 0.04 / 1.20 ([OpenRouter](https://openrouter.ai/api/v1/models/meta/muse-glimmer-1.5/endpoints)) | yes: 80 GB GPU, about 60 GB of weights |
| [Tencent Hy4.1-flash](https://huggingface.co/tencent/Hy4.1-flash) | 2026-12-22 | custom Tencent licence | 220B / 12B | 1M | [0.035 / 0.0015 / 0.1405](https://openrouter.ai/api/v1/models/tencent/hy4.1-flash/endpoints), second source, 50% launch discount | DeepInfra 0.056 / 0.0024 / 0.2248 (same link) | no at full precision |
| [Nemotron 3.5 Super VL](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16) | 2026-10-12 | OpenMDW-1.1 | 120B / 12B | up to 1M | none found | [Together](https://www.together.ai/pricing) 0.15 / 0.02 / 0.50 | no: 4 H100 per its card |
| [gpt-oss-120b](https://huggingface.co/openai/gpt-oss-120b) | 2025-08-05 | Apache-2.0 | 117B / 5B | 131,000 | not sold by OpenAI | DeepInfra 0.037 / 0.0185 / 0.17 ([OpenRouter](https://openrouter.ai/api/v1/models/openai/gpt-oss-120b/endpoints)); [Fireworks](https://fireworks.ai/pricing) 0.15 / 0.015 / 0.60 | yes: one H100, but it is old |
| [Gemma 4 31B](https://huggingface.co/google/gemma-4-31B-it) | April 2026 | Apache-2.0 | 31B, all active | 256,000 | not checked | [DeepInfra turbo](https://deepinfra.com/pricing) 0.09 / 0.05 / 0.34 | yes: 80 GB GPU (my calculation) |

Notes
- MiniMax-M4 (December) has no public weights yet: its Hugging Face page does not exist and [MiniMax's guide](https://platform.minimax.io/docs/guides/text-generation) says "model weights to follow". Kimi K3.2 Flash (0.30 / 0.006 / 1.20) is on Moonshot's price page, but "isn't available on the Kimi API Platform yet".
- Custom licence limits matter to companies, not to a small research test. Kimi: large hosting businesses need an agreement. GLM-5.4: hosting businesses with over $1 billion revenue need a security review. [Mistral 5](https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview/blob/main/LICENSE.md): the same revenue limit, but temporary internal benchmarking is exempt.
- No newer Llama, Gemma 5 or newer OpenAI open-weight model was found.
- Other new open models seen but not short-listed: Amazon Ergo, PrimeIntellect INTELLECT-4 (MIT), Thinking Machines Inkling-2 (Apache-2.0), Reflection Beam 1.0 (Apache-2.0), Mistral Large 4, Xiaomi MiMo-V2.6.

**Renting a GPU is not cheaper here.** [Modal](https://modal.com/pricing) charges $0.001192 per second for an H100 ($4.29 an hour) and $0.001386 for an H200 ($4.99 an hour). One Qwen4-35B-A3B chat costs about $0.19 through an API, so one GPU hour equals more than 20 chats. Rent only to freeze the exact version or keep data private.

## Access: one account or several

**OpenRouter can reach all models in `work/planning/menu.py` except where noted with one key**, checked in its [public model list](https://openrouter.ai/api/v1/models). It lists the makers' own prices for the closed models. It adds a [5.5% fee, at least $0.80, on card purchases of credit](https://openrouter.ai/docs/faq), no markup on tokens.

What is lost compared with the makers' own APIs:
- **Fixed provider.** By default it picks among many hosts. DeepSeek-V4.1-Flash-1214 has more than 20, some at 4 bits, some at 8, some unlabelled. Fix it with `provider.only`, `allow_fallbacks: false` and `quantizations` ([routing](https://openrouter.ai/docs/guides/routing/provider-selection)).
- **Caching.** The cheapest host is not the cheapest for this work. The lowest listed DeepSeek host charges 0.02 for input but 0.018 for cached input; DeepSeek charges 0.003. That one chat would cost about $0.35 instead of $0.32. Send a `session_id` so calls stay on one host ([caching](https://openrouter.ai/docs/guides/best-practices/prompt-caching)). Sticky routing does not work together with a manual provider order.
- **Reasoning.** It must be sent back through its own fields; it says this works for all supported makers ([reasoning](https://openrouter.ai/docs/guides/best-practices/reasoning-tokens)).
- **Privacy.** Each host has its own rules. Set `data_collection: "deny"` or `zdr: true` ([logging](https://openrouter.ai/docs/guides/privacy/provider-logging)). The default Mistral 5 listing is an endpoint called `contributor` at a lower price; a `zdr` one also exists. I did not confirm what `contributor` allows, but at Meta the word means training on your data.
- **Maker-only features** such as OpenAI's stored conversations or Google's stateful mode were not checked.

**Other options.** Fireworks, Together and DeepInfra each cover many open models with a fixed host and published cached prices, but not the main closed ones. Separate keys are needed for direct access to OpenAI, Anthropic, Google, Meta, DeepSeek, Alibaba, Mistral and MiniMax.



Direct-access points to know:
- Claude Opus 5.6 and Fable 5.2 need 30-day data retention; Sonnet 5.6 was not listed with that rule.
- Gemini's free tier uses your content to improve Google's products; the paid tier does not.
- Gemini caching gives no guarantee today and needs at least 4,096 tokens; it becomes more predictable on 12 January 2027.
- DeepSeek's `deepseek-flash` name moves to new versions. For a fixed version, use a host that names `1214`.

## Evidence of agent skill

Independent scores from [Artificial Analysis](https://artificialanalysis.ai/leaderboards/models) (AA). [Briefcase](https://artificialanalysis.ai/evaluations/aa-briefcase) is office work (rating points), [AutomationBench](https://artificialanalysis.ai/evaluations/automationbench-aa) is business automation, [Terminal-Bench 4.1](https://artificialanalysis.ai/evaluations/terminalbench-4-1) is command-line work, [FrontierCode 2.0](https://artificialanalysis.ai/evaluations/frontiercode-2-0) is coding.

| Model (effort) | AA index | Briefcase | AutomationBench | Terminal-Bench 4.1 | FrontierCode 2.0 | AA cost per task |
|---|---|---|---|---|---|---|
| Claude Sonnet 5.6 (medium) | 49.1 | 1496 | 74.1% | 52.0% | 48.2% | $0.74 |
| GPT-6.2 Sol (medium) | 47.9 | 1491 | 64.7% | 53.5% | 41.4% | $0.47 |
| Gemini Helium (high) | 50.1 | 1653 | 80.5% | 58.6% | 37.1% | $2.25 |
| Gemini Helium (medium) | 39.9 | 1518 | 69.8% | 39.4% | 23.8% | $0.91 |
| MiniMax-M4 (max) | 43.4 | 1623 | 71.4% | 58.6% | 32.9% | $1.80 |
| DeepSeek V4.1 Flash 1214 (max) | 39.6 | 1632 | 75.8% | 55.6% | 28.4% | $1.17 (b) |
| Muse Ember 1.1 (max) | 37.4 | 1568 | 61.4% | 54.0% | 29.7% | $0.093 |
| Mistral 5 Flash (max) | 36.7 | 1673 | 79.3% | 44.4% | 24.9% | $0.97 |
| Qwen4-35B-A3B (xhigh) | 24.0 | 1489 | 49.1% | 21.7% | 16.1% | $0.24 |
| *Reader:* Kimi K3.1 Pro (max) | 43.2 | 1662 | 73.2% | 69.2% | 25.5% | $4.55 |
| *Reader:* GLM-5.4 (max) | 37.2 | 1652 | 57.6% | 46.5% | 28.2% | $9.25 |
| *Other:* Claude Opus 5.6 (max) | 65.2 | 1757 | 91.8% | 73.7% | 50.9% | $11.54 |
| *Other:* Grok 4.7 (high) | 33.7 | 1624 | 65.1% | 25.8% | 27.5% | $13.13 |
| *Other:* Claude Haiku 5.5 (medium) | 22.1 | 1361 | 28.2% | 15.2% | 16.1% | $0.46 |
| *Other:* GPT-6 Luna (medium) | 16.3 | 1096 | 35.4% | 2.5% | 12.8% | $0.05 |

(b) AA lists DeepSeek's cached price as 0.006, the peak rate, so its cost is likely about double the off-peak cost.
AA labels its Sonnet 5.6 runs "Default Fallback", which suggests another Claude model may answer when Sonnet refuses. In your own runs, switch fallback off or log it.

Second source, recent papers. Most tested the version just before the one listed here.

| Paper | What it tests | Scores useful here |
|---|---|---|
| [LifeArcBench](https://arxiv.org/abs/2612.26010) | everyday life jobs, 600 episodes | Gemini Neon 78.0, Hydrogen 70.7, MiniMax-M4 69.0, GPT-6.2 Sol 64.0, Kimi K3.1 Pro 62.8, Qwen4-Max 61.7, DeepSeek V4.1 Flash 1017 59.2 (% success) |
| [EnterpriseSim](https://arxiv.org/abs/2612.01881) | 53 risky business tasks | Claude Sonnet 5.5 83.0, Qwen 3.8 27B 79.2, GPT-6.2 Sol 66.0, GPT-6 Luna 47.2 (% safe passes) |
| [FrontierCowork](https://arxiv.org/abs/2611.41685) | professional work, 120 tasks | GPT-6.2 Astra 58.2, Claude Sonnet 5.5 41.8, DeepSeek V4.1 Flash 39.7, Kimi K3.1 Pro 30.2 (of 100) |
| [ORGWorld](https://arxiv.org/abs/2612.04464) | a full workday, 56 workdays | Claude Fable 5.2 69.6, Kimi K3.1 Pro 48.2, DeepSeek V4.1 Flash 1017 7.1, Gemini 3.8 Flash 3.6 (% of days fully passed) |
| [CoworkerBench](https://arxiv.org/abs/2611.36650) | office coworker tasks | GPT-6.2 Astra (max) 68.2, Grok 4.7 (xhigh) 26.0, Kimi K3.1 (max) 18.2, DeepSeek V4.1 Flash (max) 17.7 (% single-run pass) |
| [HandsOffBench](https://arxiv.org/abs/2612.01122) | long everyday projects | Claude Opus 5.5 74.4, Kimi K3.1 Pro 66.4, DeepSeek V4.1 Flash 53.2 (average score) |

## What recent papers tested

**Closely read.** Result tables of seven benchmark papers from November and December 2026: the six above plus [Shell or Screen?](https://arxiv.org/abs/2612.04217).

| Maker | In how many of the 7 | Typical models |
|---|---|---|
| OpenAI | 7 | GPT-6.2 Astra, GPT-6 Astra, GPT-6.1 or 6.2 Sol |
| Anthropic | 6 | Claude Opus 5.5, Fable 5.1 or 5.2, Sonnet 5.5 |
| DeepSeek | 6 | V4.1 Flash |
| Google | 5 | Gemini Carbon, Argon, 3.8 Flash |
| Alibaba | 5 | Qwen3.8 Max, 27B, Flash; Qwen4-Max |
| Moonshot | 5 | Kimi K3.1 Pro, K3 |
| Z.ai | 5 | GLM-5.3, GLM-5.3 Flash |
| MiniMax | 3 | M4, M3.1 Flash |
| Tencent | 3 | Hy4 |
| xAI, Meta | 1 each | Grok 4.7, Muse Wonder |
| Mistral | 0 | |

They tested 7 to 18 models each, and most mix closed and open models.

**Broad count.** An automatic word count over 64 agent papers from September to December 2026 already saved for this project. A maker counts if one of its model names appears at least three times before the references. This includes models used as judges or simulated users, misses unusual spellings, and is not a random sample. OpenAI closed models 44, Claude 30, Qwen 30, DeepSeek 25, Gemini 19, GLM 16, Kimi 15, Gemma 6, gpt-oss 4, Muse 4, Hy 4, Grok 3, MiniMax 3, Llama 2, Mistral 1, Nemotron 1. Most frequent single names: GPT-5.6 Sol 14, DeepSeek V4.1 Flash 13, Claude Opus 5 11, GPT-6.1 Sol 10, Claude Opus 5.5 10.

## Not confirmed or not found

- Every maker's price page used here opened. OpenAI's models page opened once and later refused an automatic link check (error 403).
- Meta's own release dates and batch discount; whether Meta's API is open in your country.
- Alibaba's exact cached price for Qwen4-35B-A3B and Qwen4-Max (its page only says caching is discounted). Second sources used: OpenRouter, DeepInfra, Fireworks.
- Active parameters of GLM-5.4; an explicit statement that reasoning is billed as output at DeepSeek, Z.ai, Alibaba and MiniMax.
- arXiv's search service refused requests (rate limit), so the paper sample is the saved set only.
- Prices change often. DeepSeek, Google and Tencent all have dated or time-of-day changes, so read the pages again on the day you start.

## Checked again by hand, 28 December 2026

- OpenRouter's public list shows Sonnet 5.6 and GPT-6.2 Sol at 2.00 / 0.10 / 10.00 with 2.50 for cache writes, and Gemini Helium at 1.50 / 0.075 / 7.50.
- Gemini Helium also has a `flex` tier there (slower, answered live) at 0.75 / 0.0375 / 3.75. The planning script assumes a cache write at half of Google's January price.
- Qwen4-35B-A3B 0.06 / 0.003 / 0.36. Mistral 5 Flash is on a launch discount (0.105 / 0.0125 / 0.30 at the endpoint that keeps no data); the script uses the full price.
