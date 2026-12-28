"""Cost of each benchmark set per model. Estimates before any run; the first runs replace them.
Token counts are the ones in budget.py: 30 calls a job, 1,500 new input tokens and 900 output tokens a call, shortening at 100,000 tokens.
`miss`: share of re-read text that is not found in the provider's cache and is billed as new input. Prices (USD per million tokens) read 28 Dec 2026; sources in paper/models.md."""
import budget, cost
from budget import CALLS, NEW_IN, COMPACT, HELPER, INSIDE, TURNS
from cost import chat
#            name: (input, cache write, cached read, output, open weights)
PRICE = {"Claude Sonnet 5.6": (2, 2.5, .10, 10, 0), "GPT-6.2 Sol": (2, 2.5, .10, 10, 0), "Gemini Helium": (1.5, 1.875, .075, 7.5, 0),
         "Gemini Helium, slow lane": (.75, .9375, .0375, 3.75, 0),
         "DeepSeek V4.1 Flash": (.15, .15, .003, .60, 1), "Qwen4-35B-A3B": (.06, .06, .003, .36, 1), "Mistral 5 Flash": (.21, .21, .025, .60, 1),
         "Claude Haiku 5.5": (.10, .125, .01, .50, 0), "GPT-6 Luna": (.10, .125, .01, .50, 0), "Muse Ember 1.1": (.07, .07, .002, .35, 0), "MiniMax-M4": (.80, .80, .05, 3.10, 0),
         "GPT-6.1 Terra": (1, 1.25, .05, 5, 0), "GLM-5.3-Flash": (.15, .15, .03, .50, 1),
         "Kimi K3.1 Pro": (2, 2, .20, 10, 1), "Grok 4.7": (2, 2, .50, 6, 0), "Claude Opus 5.6": (4, 5, .20, 20, 0), "Gemini Carbon": (4, 5, .20, 20, 0),
         "Claude Fable 5.2": (8, 10, .20, 40, 0), "GPT-6.3 Astra": (8, 10, .40, 40, 0)}
READER = {"Kimi K3.1 Pro": (2, 10), "GLM-5.4": (1.4, 4.4)}                       # the two readers, never tested themselves
READ = sum((700*i+600*o)/1e6 for i, o in READER.values()); PICK = 12*(3000*.15+200*.5)/1e6   # one message read by both; GLM-5.3-Flash picks card lines for one job

def usd(u, p, miss): i, w, r, o, _ = p; return (u["write"]*w+u["read"]*((1-miss)*r+miss*w)+u["out"]*o)/1e6
def job(load, p, out, miss): return usd(chat(CALLS*load, NEW_IN, out, compact_at=COMPACT), p, miss)/load*(HELPER if load > 1 else 1)
def fill(load, p, out, miss):
    """Pasted turns that make a chat of `load` jobs as long as a ten-job chat; for one job, only for the part of the ten-job chat it would live through."""
    k = 10*INSIDE if load == 1 else 10-load; n = TURNS if load == 1 else 6*k; pad = CALLS*k*(NEW_IN+out)
    return usd(chat(int(n), int(pad//n), 60, compact_at=COMPACT, start=30_000), p, miss)/load
def night(p, out, miss): return usd(chat(120, 700, int(out*.75), compact_at=COMPACT), p, miss)
def cost_of(p, out=900, miss=0, alone=0, three=0, six=0, ten=0, pad=0, nights=0, msgs=None, equal=True):
    runs = alone+three+six+ten+pad; msgs = 2*(ten+pad)+4*ten/10*3 if msgs is None else msgs
    return dict(alone=alone*job(1, p, out, miss), three=three*(job(3, p, out, miss)+(fill(3, p, out, miss) if equal else 0)), six=six*(job(6, p, out, miss)+fill(6, p, out, miss)),
                ten=ten*job(10, p, out, miss), pad=pad*(job(1, p, out, miss)+fill(1, p, out, miss)), nights=nights*night(p, out, miss), readers=msgs*READ+runs*PICK)
CORE = dict(alone=30, ten=60, pad=30, nights=5)                                 # a frontier model: 30 jobs, ten-job chats twice
FULL = dict(alone=60, three=30, six=30, ten=90, pad=60, nights=10)              # an open model: adds the curve at 3 and 6 jobs and more repeats
def bare(p, out=900, miss=0, ten=30, pad=30):
    """Ten-job chats and padded jobs with no shortening at all: about 720,000 tokens, which fits in a window of a million."""
    k = 10*INSIDE; big = 10**9; n = int(TURNS); extra = int(CALLS*k*(NEW_IN+out)//n)
    return ten/10*usd(chat(CALLS*10, NEW_IN, out, compact_at=big), p, miss)*HELPER+pad*(job(1, p, out, miss)+usd(chat(n, extra, 60, compact_at=big, start=30_000), p, miss))
# Framework checks, 30 jobs each: pasted instead of lived (two open models); no shortening (ten open and padded, twice, on two open models); no line on last messages (ten open and padded) on DeepSeek. Readers only where last messages are the point.
# Dropped after review: runs without notes and without helpers on one model (about $7). Once each, they would find a 10-point change less than half the time.
# Added 28 Dec: ten-job chats in which the person once says "one thing at a time, urgent ones first" (PACED), twice on every open model. Odds in pacing.py.
PARTS_RUNS = 2*30+2*2*60+60
PACED = dict(ten=60)
def pasted(open_, jobs, out=900, miss=0):
    """One job done live inside a recorded ten-job chat whose other turns are pasted. Same length as a padded job. Two open models."""
    return sum(sum(cost_of(PRICE[n], out=out, miss=miss, pad=jobs, msgs=0).values()) for n in open_[:2])
def parts(open_, out=900, miss=0):
    p = PRICE[open_[0]]; f = lambda **k: sum(cost_of(p, out=out, miss=miss, **k).values())
    return 2*sum(bare(PRICE[n], out, miss) for n in open_[:2])+f(ten=30, pad=30)
TESTS = 3; OUTSIDE = 15                                                         # stage 1: readers and card picker on written messages; stage 2: rough guess for AssistantEval's 34 tasks and one open agent, both on the cheapest models
# Stage 1 is bought in this order: ten jobs alone on all six models, one repair round, then on the open models only: ten-job chats, padded jobs, pasted jobs, one night each.
# Frontier models meet a ten-job chat only at the start of checkpoint 9 (TRY).
S1_OPEN = dict(alone=20, ten=20, pad=10, nights=1); S1_FRONT = dict(alone=10); TRY = dict(ten=10, pad=1); FEE = 1.055
def total(name, plan, **k): return sum(cost_of(PRICE[name], **plan, **k).values())

F = ["Claude Sonnet 5.6", "GPT-6.2 Sol", "Gemini Helium, slow lane"]; O = ["DeepSeek V4.1 Flash", "Qwen4-35B-A3B", "Mistral 5 Flash"]
def study(front=F, open_=O, **k):
    s1o = sum(total(n, S1_OPEN, **k) for n in open_)+pasted(open_, 10, **k); s1f = sum(total(n, S1_FRONT, **k) for n in front)
    so = sum(total(n, FULL, **k)+total(n, PACED, **k) for n in open_)+pasted(open_, 30, **k)+parts(open_, **k); sf = [total(n, CORE, **k)+total(n, TRY, **k) for n in front]
    return s1o+TESTS, s1f, so+OUTSIDE, sf, s1o+s1f+so+sum(sf)+TESTS+OUTSIDE
def runs(plan): return sum(v for a, v in plan.items() if a != "nights")

if __name__ == "__main__":
    grid = [(600, 0), (900, 0), (900, .1), (1250, 0), (1250, .1), (1800, .1)]
    print("job runs: stage 1", len(O)*runs(S1_OPEN)+len(F)*runs(S1_FRONT)+20, "nights", len(O)*S1_OPEN["nights"]+len(F)*S1_FRONT.get("nights", 0), "| stage 2", len(O)*(runs(FULL)+runs(PACED))+PARTS_RUNS+len(F)*(runs(CORE)+runs(TRY)), "nights", len(O)*FULL["nights"]+len(F)*CORE["nights"])
    for title, plan in (("CORE set, one model", CORE), ("FULL set, one model", FULL), ("STAGE 1 open", S1_OPEN), ("STAGE 1 frontier", S1_FRONT)):
        print("\n"+title, plan, grid)
        for n in PRICE: print(f"  {n:26s}", " ".join(f"${total(n, plan, out=o, miss=m):7.1f}" for o, m in grid), {k: round(v, 1) for k, v in cost_of(PRICE[n], **plan).items() if v} if n in ("GPT-6.2 Sol", "DeepSeek V4.1 Flash") else "")
    for c in (30, 50):
        budget.CALLS = CALLS = c
        for o, m in grid:
            a, b, so, sf, tot = study(out=o, miss=m); four = study(F[:2], O[:2], out=o, miss=m)[4]; none = study([], O, out=o, miss=m)[4]
            print(f"{c} calls, out {o}, miss {m:.0%}: stage 1 open ${a:.0f} + frontier ${b:.0f} = ${a+b:.0f} | stage 2 open ${so:.0f}, frontier {[round(x) for x in sf]} | six models ${tot:.0f}, four models ${four:.0f}, open only ${none:.0f}")
    budget.CALLS = CALLS = 30
    print("adding 3 and 6 open jobs to a frontier model:", {n: round(sum(v for k, v in cost_of(PRICE[n], three=30, six=30).items())) for n in F})
    import json; print(json.dumps({n: [round(total(n, S1_FRONT if not PRICE[n][4] else S1_OPEN), 1), round(total(n, CORE)), round(total(n, CORE, out=600)), round(total(n, CORE, out=1250, miss=.1)), round(total(n, FULL))] for n in PRICE}))
    from scipy.stats import t
    sd = 2.5; n = dict(front=5, open=10); se = (3*sd**2/5+3*sd**2/10)**.5/6
    print("nights, gain over the parking rule known to within: average over six models %.1f jobs, one open model %.1f, one frontier model %.1f (spread 2.5 jobs assumed, every model has its own nights)" % (2.05*se, t.ppf(.975, 9)*sd/10**.5, t.ppf(.975, 4)*sd/5**.5))
    print("stage 1 with card fee | the ten jobs alone once more on all six models (a full repair) | both | and checkpoint 3 run again too || whole study without full frontier runs, before the fee")
    for o, m in grid:
        a, b, *_ = study(out=o, miss=m); again = sum(total(n, dict(alone=10), out=o, miss=m) for n in F+O); three = a-TESTS-sum(total(n, dict(alone=20), out=o, miss=m) for n in O); print(f"   out {o}, miss {m:.0%}: ${FEE*(a+b):.0f} | ${FEE*again:.0f} | ${FEE*(a+b+again):.0f} | ${FEE*(a+b+again+three):.0f} || ${a+b+_[0]:.0f}")
    print("framework checks:", [round(parts(O, out=o, miss=m), 1) for o, m in grid])
    print("checkpoints: 2 and 3 with card fee, the others before it")
    for o, m in grid:
        k = dict(out=o, miss=m); one = lambda ns, **p: sum(sum(cost_of(PRICE[n], **p, **k).values()) for n in ns)
        c = {2: FEE*(one(O, alone=20)+one(F, alone=10)+TESTS), "repair": FEE*(one(O, alone=10)+one(F, alone=10)), 3: FEE*(one(O, ten=20, pad=10, nights=1)+pasted(O, 10, **k)), 4: one(O, alone=60, ten=90, pad=60)+pasted(O, 30, **k),
             "4, of which alone": one(O, alone=60),
             5: 2*sum(bare(PRICE[n], **k) for n in O[:2]), 6: one(O[:1], ten=30, pad=30)+one(O, **PACED), "6, of which one at a time": one(O, **PACED), 7: one(O, three=30, six=30), 8: one(O, nights=10), "outside test": OUTSIDE, "4 to 8 and outside test": study(**k)[2]}
        print(f"   out {o}, miss {m:.0%}: " + " | ".join(f"{i}: ${x:.0f}" for i, x in c.items()) + " | frontier, first look and full: " + ", ".join(f"${one([n], **TRY):.0f}+{one([n], **CORE):.0f}" for n in F) + f" | one more ten-job and padded repeat ${one(O, ten=30, pad=30):.0f}, on frontier " + ", ".join(f"${one([n], ten=30, pad=30):.0f}" for n in F))
