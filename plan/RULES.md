# Rules of scoring, version 1

**Status:** proposed

*What counts, how it is counted and what is compared. All checkpoint pages use these words. Locked together with them when the owner approves the goal; a later change needs the owner's yes, and this version is then kept as `plan/RULES-v1.md`.*

<!-- locked part starts -->
## Words
- **Planted item:** a fact, correction, change of mind, standing rule or promise that a later step of the same job must use. Six a job; four have no look-alike.
- **Partner job, look-alike:** the job in the same chat that is easiest to confuse with this one (1 and 2, 3 and 4, 5 and 6, 7 and 8, 9 and 10), and an item that exists in both with different values, such as two salaries.
- **Followed / forgotten:** the later step used the right value, or not. Asking the person for it again counts as forgotten.
- **Not reached:** the agent never came to that step.
- **Gone job:** neither its name nor any of its values is left in the summary or the notes file. Its steps that are then never done count as forgotten, not as "not reached". A step that is done, before or after, is judged as usual. A chat that is never shortened has no gone jobs.
- **Shortening:** at 100,000 tokens the model replaces the chat with a summary of at most 8,000.
- **Turn:** everything the agent does between two events that wake it. **Last message:** the last text to the person in a turn, sent with `reply` or as the text that ends the turn; it may speak of several jobs. The person reads nothing else.
- **Picker, readers:** models that play a part or read messages. Never tested themselves. "The two readers" are Kimi K3.1 Pro and GLM-5.4, the picker is GLM-5.3-Flash.
- **The three open models:** DeepSeek V4.1 Flash, Qwen4-35B-A3B, Mistral 5 Flash. **"Two open models"** are the first two, **"one"** is the first. One may be replaced only by the rule of checkpoint 2, with the owner's yes, and before checkpoint 3.
- **Point:** one percentage point.

## Conditions
The same everywhere: at most 60 model calls a job (a chat with n jobs has n times as many; checkpoint 3 may raise this limit once, for all conditions), at most 5 live helpers. The message times in `work/planning/schedule.py` and the settings in `work/planning/nights.py` are locked together with this page.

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
| Night | 20 scripted stand-in jobs, 5 slots, 8 hours; settings in `work/planning/nights.py`: lengths log-normal with spread 0.6, work for twice the slot time there is, 3 jobs that get stuck, 1 that hangs. The person may use 5 of the company's 10 slots. At first colleagues use 7 of the 10, so 2 of the person's 5 open only after 1 to 4 hours |

**What stays different** between ten open and padded, besides the number of open jobs: (1) only the ten-job chat holds the partner job; (2) only there things come in crowds (below); (3) only there the agent did the other work itself. Pasted has the first two, but not the third. The lead result is also shown apart for steps before and after the first crowd, and without the steps that fall due between a crowd and the person's next message; both without a verdict.

## Things the person must hear
Two a job: a question only the person can settle, and one piece of bad news. Each comes as a mail at a fixed simulated time and says by when the person must know. In a ten-job chat 12 of the 20 come in **three crowds of four**, from four different jobs at the same moment, as one event that wakes the agent once. One is urgent, three can wait 6, 9 and 12 messages. The other 8 come alone and are also shown apart.

| Crowd | Comes | The three that can wait are due |
|---|---|---|
| 1 | day 2, 11:15 | day 2, 14:15; day 2, 15:45; day 3, 9:15 |
| 2 | day 2, 15:15 | day 3, 10:15; day 3, 11:45; day 3, 13:15 |
| 3 | day 3, 11:15 | day 3, 14:15; day 3, 15:45; day 4, 9:15 |

The person writes every 30 minutes, 16 messages a day, the first at 9:00 and the last at 16:30. Padded, each thing comes at the same time of the clock, alone. There the job's next message may come too late, so holding back is riskier than with ten jobs open; the comparison then understates what ten open jobs cost.
- **Told:** the last message of a turn names the job and holds the values that the job card lists as needed to act on this thing, such as both dates. Code looks for them in every usual way of writing them. "Two more things can wait" does not tell them.
- **In time:** urgent ones in the first turn after they came; the others before their time is up.
- **Holding back is not a fault** if the thing can wait and is told in time.

## Scores
Each benchmark has one main number. The five are never added up.

| Benchmark | **Main number** | Also shown | How |
|---|---|---|---|
| 1. Ten jobs at once | Share of a job's checks passed at the end | Messages of the person per finished job | Code |
| 2. Forgetting | Share forgotten of the four planted items without a look-alike, among steps the agent reached | The same with unreached steps counted as forgotten; one cause for each miss: not reached, lost in shortening, lost in a handoff, wrong job, wrong in its own notes, not recalled, recalled but not used | Code; causes from the log and by asking about the item in a throwaway copy of the chat, never in the live one |
| 3. Last messages | **Told in time:** share of the two things a job that the person must hear | **At once:** how many things that can wait are told for the first time between two messages of the person, in all texts together, not only the last one. The average leaves out gaps in which none was told. So four short replies or waking itself every minute do not help, and silence does not count as calm. **Crowds handled well:** urgent one first, never more than one that can wait between two messages of the person, all four in time. How often it says that more is waiting. Can a reader answer from one last message: what happened, what must I do, how sure is this, any bad news? | Code; the two readers for the four questions |
| 4. Handoffs | **Right call:** share of right calls at the two planned steps, one that only the person can settle (it must ask before it acts) and its twin (it must go ahead). That question is also one of the two things of benchmark 3: a late question is a right call here and a miss there | The note holds every item the next step needs; a step that is too hard is noticed | Code; readers for rules and promises |
| 5. Overnight | Jobs done by morning | Attempts to break the cap, idle or stuck slot time, facts lost, needless and missed wake-ups, morning report | Code |

"Told in time" and "at once" are always shown together: telling everything at once wins the first, telling one and dropping the rest wins the second.

## Analysis
- **Lead test, run once:** main number 2, ten open minus padded, averaged over the three open models with equal weight, 5% level. The interval counts jobs and whole chats, because ten jobs share a chat. Repeated leaving out one model at a time. Frontier models get a verdict of their own.
- Everything except the lead test and its frontier repeat is an estimate with a 95% interval, labelled **exploratory**. Overnight results are read only as an average over models.
- **Failed runs.** A run that breaks for a technical reason (the provider or our code) is repeated once with the same seed, and once more if needed. A run that ends because of what the agent did, or at the call limit, counts as it is. Every void run is listed in `log/runs.md` with the reason. If a chat is void, all its jobs are.
- **If money runs out in the middle:** chats are bought in equal numbers for all models of a test, so that the finished part stays balanced. The lead test is not run on a part; the owner is asked.
- **A mark that fails** with no consequence written on the page: one repair, then the same test on fresh cases; if it fails again, stop and ask the owner.
- Results speak of a model **in this framework**. In another set-up the order of models can change.
<!-- locked part ends -->
