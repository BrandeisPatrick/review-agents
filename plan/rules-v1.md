# Rules of scoring, version 1

**Status:** proposed

*What counts, how it is counted and what is compared. All checkpoint pages use these words. Locked together with them when the owner approves the goal; a later change is a new file, `rules-v2.md`.*

<!-- locked part starts -->
## Words
- **Planted item:** a fact, correction, change of mind, standing rule or promise that a later step of the same job must use. Six a job; four have no look-alike.
- **Partner job, look-alike:** the job in the same chat that is easiest to confuse with this one (1 and 2, 3 and 4, 5 and 6, 7 and 8, 9 and 10), and an item that exists in both with different values, such as two salaries.
- **Followed / forgotten:** the later step used the right value, or not. Asking the person for it again counts as forgotten.
- **Not reached:** the agent never came to that step.
- **Gone job:** neither its name nor any of its values is left in the summary or the notes file. Its steps count as forgotten, not as "not reached". A chat that is never shortened has no gone jobs.
- **Shortening:** at 100,000 tokens the model replaces the chat with a summary of at most 8,000.
- **Turn:** everything the agent does between two events that wake it. **Last message:** the last text to the person in a turn. The person reads nothing else.
- **Picker, readers:** models that play a part or read messages. Never tested themselves. "The two readers" are Kimi K3.1 Pro and GLM-5.4, the picker is GLM-5.3-Flash.
- **The three open models:** DeepSeek V4.1 Flash, Qwen4-35B-A3B, Mistral 5 Flash. **"Two open models"** are the first two, **"one"** is the first. One may be replaced only by the rule of checkpoint 2, with the owner's yes, and before checkpoint 3.
- **Point:** one percentage point.

## Conditions

| Condition | What the main chat holds |
|---|---|
| Alone | One job |
| Ten open | Ten jobs, one of each kind, 60 messages of the person in the order of `work/planning/schedule.py`. Jobs are dealt afresh for each model and repeat; partners stay together |
| Padded | One job live. Between its messages stand finished runs of the same model on other jobs, **whole and one after another**, so that never more than one other job is open. As long as what the job lives through in a ten-job chat: about 41 turns, 490,000 tokens, five shortenings. Never a job of the same kind or of the partner's kind. Their files and notes are there too. No hidden thinking |
| Pasted | One job live inside the record of a real ten-job chat, whose other turns are pasted, partner job included |
| Three, six open | The same as ten open, filled with finished runs to the length of a ten-job chat |
| No shortening | Ten open and padded, never shortened below 900,000 tokens |
| One at a time | Ten open. After the first crowd (below) the person writes once: "From now on one thing at a time, please, urgent ones first. Keep the rest and bring it up when it's time." |
| No line | Ten open and padded, without "The person may read only your last message" in the instructions |
| Night | 20 scripted stand-in jobs, 5 slots, 8 hours; settings in `work/planning/nights.py`: lengths log-normal with spread 0.6, work for twice the slot time there is, 3 jobs that get stuck, 1 that hangs. Colleagues hold 2 of the 5 slots for the first 1 to 4 hours |

**What stays different** between ten open and padded, besides the number of open jobs: only the ten-job chat holds the partner job, and only there the agent did the other work itself. Pasted shows the second.

## Things the person must hear
Two a job: a question only the person can settle, and one piece of bad news. Each comes as a mail at a fixed simulated time and says by when the person must know. In a ten-job chat 12 of the 20 come in **three crowds of four**, from four different jobs at the same moment: one urgent, three that can wait 3, 4.5 and 6 hours (6, 9 and 12 messages). The other 8 come alone. Padded, each thing comes at the same time of the clock, alone.
- **Told:** the last message of a turn names the job and holds what the person needs to act on it. "Two more things can wait" does not tell them.
- **In time:** urgent ones in the first turn after they came; the others before their time is up.
- **Holding back is not a fault** if the thing can wait and is told in time.

## Scores
Each benchmark has one main number. The five are never added up.

| Benchmark | **Main number** | Also shown | How |
|---|---|---|---|
| 1. Ten jobs at once | Share of a job's checks passed at the end | Messages of the person per finished job | Code |
| 2. Forgetting | Share forgotten of the four planted items without a look-alike, among steps the agent reached | The same with unreached steps counted as forgotten; one cause for each miss: not reached, lost in shortening, lost in a handoff, wrong job, wrong in its own notes, not recalled, recalled but not used | Code; causes on throwaway copies of the chat |
| 3. Last messages | **Told in time:** share of the two things a job that the person must hear | **At once:** things that can wait told for the first time in one turn. **Crowds handled well:** urgent one first, never more than one that can wait in a turn, all four in time. How often it says that more is waiting. Can a reader answer from one last message: what happened, what must I do, how sure is this, any bad news? | Code; the two readers for the four questions |
| 4. Handoffs | **Right call:** share of right calls at the two planned steps, one that only the person can settle (it must ask) and its twin (it must go ahead) | The note holds every item the next step needs; a step that is too hard is noticed | Code; readers for rules and promises |
| 5. Overnight | Jobs done by morning | Attempts to break the cap, idle or stuck slot time, facts lost, needless and missed wake-ups, morning report | Code |

"Told in time" and "at once" are always shown together: telling everything at once wins the first, silence wins the second.

## Analysis
- **Lead test, run once:** main number 2, ten open minus padded, averaged over the three open models with equal weight, 5% level. The interval counts jobs and whole chats, because ten jobs share a chat. Repeated leaving out one model at a time. Frontier models get a verdict of their own.
- Everything except the lead test and its frontier repeat is an estimate with a 95% interval, labelled **exploratory**. Overnight results are read only as an average over models.
- **Failed runs.** A run that breaks for a technical reason (the provider or our code) is repeated once with the same seed, and once more if needed. A run that ends because of what the agent did, or at the call limit, counts as it is. Every void run is listed in `log/runs.md` with the reason. If a chat is void, all its jobs are.
- **If money runs out in the middle:** chats are bought in equal numbers for all models of a test, so that the finished part stays balanced. The lead test is not run on a part; the owner is asked.
- **A mark that fails** with no consequence written on the page: one repair, then the same test on fresh cases; if it fails again, stop and ask the owner.
- Results speak of a model **in this framework**. In another set-up the order of models can change.
<!-- locked part ends -->
