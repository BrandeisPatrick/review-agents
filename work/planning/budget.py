"""EARLIER PLAN when run on its own (two Claude models). Its token counts still feed menu.py, which has the current costs.
Budget by stage, from cost.py. All numbers are estimates before any run; the first job runs replace them.
Output per call is the main unknown: 600 (light), 900 (used), 1,250 (mean of the four Sonnet 5 set-ups in arXiv 2612.11030), 1,800 (their highest)."""
from cost import chat, usd, P
CALLS, NEW_IN, COMPACT = 30, 1500, 100_000    # calls a job; new input tokens a call; the chat is shortened above COMPACT
HELPER = 1.2                                  # assumed extra tokens on side B for briefs to helpers and their reports
from schedule import inside; INSIDE, TURNS = sum(inside)/600, round(sum(inside)/10)   # share of the ten-job chat inside one job's life, and its turns

def arm(load, m, out): return usd(chat(CALLS*load, NEW_IN, out, compact_at=COMPACT), m)/load*(HELPER if load > 1 else 1)
def padded(m, out, turns=TURNS):
    """Job alone; recorded turns from finished, unrelated tasks are pasted between its messages, as many tokens as other jobs would add."""
    pad = int(CALLS*10*(NEW_IN+out)*INSIDE); fill = chat(turns, pad//turns, 60, compact_at=COMPACT, start=30_000)
    return usd(chat(CALLS, NEW_IN, out, compact_at=COMPACT), m)+usd(fill, m), pad, fill["compactions"]
def filler(load, m, out):
    """Extra cost for one chat of `load` jobs, filled with pasted turns to the length of a ten-job chat."""
    n = 6*(10-load); f = chat(n, CALLS*(10-load)*(NEW_IN+out)//n, 60, compact_at=COMPACT, start=30_000); return usd(f, m)
def night(m, out, calls=120): return usd(chat(calls, 700, int(out*.75), compact_at=COMPACT), m)
def person(job_runs): return usd(dict(write=3000, read=0, out=200), "haiku")*12*job_runs
READ = {"small": 2*(700*.10+600*.50)/1e6, "large": ((700*2+600*10)+(700*1+600*5))/1e6}   # one last message read by two models: Haiku 5.5 and a small one from another maker, or Opus 5.6 in batch and GPT-6.1 Terra
def readers(n, size="small"): return n*READ[size]
def probes(n, m): return n*(100_000*P[m]["read"]+300*P[m]["out"])/1e6                   # memory questions on throwaway copies

def stage(name, m, out, a, b3, b10, pad, nights, msgs, asked, b6=0, fill=False):
    rows = {"Side A": arm(1, m, out)*a, "Side B, 3 jobs": arm(3, m, out)*b3, "Side B, 6 jobs": arm(6, m, out)*b6, "Side B, 10 jobs": arm(10, m, out)*b10,
            "Alone, padded": padded(m, out)[0]*pad, "Nights": night(m, out)*nights,
            "Fill 3 and 6-job chats": (filler(3, m, out)*b3/3+filler(6, m, out)*b6/6) if fill else 0,
            "Person, readers, copies": person(a+b3+b6+b10+pad)+readers(msgs)+probes(asked, m)}
    return sum(rows.values()), rows

if __name__ == "__main__":
    plans = {"Stage 1 rehearsal": ("haiku", 20, 6, 20, 4, 2, 128, 60), "Stage 1": ("sonnet", 20, 6, 20, 4, 2, 328, 60),
             "Stage 2 Sonnet": ("sonnet", 80, 18, 80, 40, 20, 572, 300), "Stage 2 Sonnet, more repeats": ("sonnet", 80, 18, 120, 40, 20, 692, 300),
             "Stage 2 Haiku": ("haiku", 240, 108, 280, 120, 20, 2100, 300, 108, True), "Opus, sides A and B at ten jobs": ("opus", 80, 0, 80, 0, 0, 0, 0)}
    for name, (m, *n) in plans.items():
        print(f"\n{name} [{m}] " + "  ".join(f"out {o}: ${stage(name, m, o, *n)[0]:.0f}" for o in (600, 900, 1250, 1800)))
        print("   ", {k: round(v, 1) for k, v in stage(name, m, 900, *n)[1].items() if v})
    print("\nIf jobs take more calls than the 30 we design for:")
    for CALLS in (30, 40, 50):
        for name in ("Stage 1", "Stage 2 Sonnet, more repeats", "Stage 2 Haiku"):
            m, *n = plans[name]; print(f"  {CALLS} calls  {name:30s}", "  ".join(f"out {o}: ${stage(name, m, o, *n)[0]:.0f}" for o in (600, 900, 1250, 1800)))
        for o in (900, 1250, 1800):
            m, *n = plans["Stage 1"]; full = stage("", m, o, *n)[0]; no3 = stage("", m, o, 20, 0, *n[2:])[0]; a1 = stage("", m, o, 10, 0, *n[2:])[0]
            print(f"     Stage 1 cuts at out {o}: full ${full:.0f}, without 3-job chats ${no3:.0f}, also one repeat of side A ${a1:.0f}, least (2 padded, 1 night) ${stage('', m, o, 10, 0, 20, 2, 1, 328, 60)[0]:.0f}")
    CALLS = 30
    for o in (600, 900, 1250):
        c = chat(CALLS*10, NEW_IN, o, compact_at=COMPACT); p = padded("sonnet", o)
        print(f"out {o}: job alone {6000+CALLS*(NEW_IN+o):,} tokens ${arm(1,'sonnet',o):.2f}; in ten-job chat ${arm(10,'sonnet',o):.2f}; ten-job chat {CALLS*10*(NEW_IN+o):,} tokens, {c['compactions']} shortenings; "
              f"padded ${p[0]:.2f}, {p[1]:,} tokens, {p[2]} shortenings; night ${night('sonnet',o):.2f}")
