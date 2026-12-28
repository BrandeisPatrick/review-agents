"""Budget by stage, from cost.py. All numbers are estimates before any run; the first job runs replace them.
Output per call is the main unknown: 600 (light), 900 (used), 1,250 (mean of the four Sonnet 5 set-ups in arXiv 2612.11030), 1,800 (their highest)."""
from cost import chat, usd, P
CALLS, NEW_IN, COMPACT = 30, 1500, 100_000    # calls a job; new input tokens a call; the chat is shortened above COMPACT
HELPER = 1.2                                  # assumed extra tokens on side B for briefs to helpers and their reports
INSIDE = 0.58                                 # share of the ten-job chat that falls inside one job's life, from the staggered schedule

def arm(load, m, out): return usd(chat(CALLS*load, NEW_IN, out, compact_at=COMPACT), m)/load*(HELPER if load > 1 else 1)
def padded(m, out, turns=35):
    """Job alone; recorded turns from finished, unrelated tasks are pasted between its messages, as many tokens as other jobs would add."""
    pad = int(CALLS*10*(NEW_IN+out)*INSIDE); fill = chat(turns, pad//turns, 60, compact_at=COMPACT, start=30_000)
    return usd(chat(CALLS, NEW_IN, out, compact_at=COMPACT), m)+usd(fill, m), pad, fill["compactions"]
def night(m, out, calls=120): return usd(chat(calls, 700, int(out*.75), compact_at=COMPACT), m)
def person(job_runs): return usd(dict(write=3000, read=0, out=200), "haiku")*12*job_runs
def judges(n, tin=6000, tout=500): return n*((tin*2+tout*10)+(tin*1+tout*5))/1e6        # Opus 5.6 in batch, GPT-6.1 Terra
def probes(n, m): return n*(100_000*P[m]["read"]+300*P[m]["out"])/1e6                   # memory questions on throwaway copies

def stage(name, m, out, a, b3, b10, pad, nights, judged, asked, b6=0):
    rows = {"Side A": arm(1, m, out)*a, "Side B, 3 jobs": arm(3, m, out)*b3, "Side B, 6 jobs": arm(6, m, out)*b6, "Side B, 10 jobs": arm(10, m, out)*b10,
            "Alone, padded": padded(m, out)[0]*pad, "Nights": night(m, out)*nights,
            "Person, judges, copies": person(a+b3+b6+b10+pad)+judges(judged)+probes(asked, m)}
    return sum(rows.values()), rows

if __name__ == "__main__":
    plans = {"Stage 1 rehearsal": ("haiku", 20, 6, 20, 4, 2, 0, 60), "Stage 1": ("sonnet", 20, 6, 20, 4, 2, 100, 60),
             "Stage 2 Sonnet": ("sonnet", 80, 18, 80, 40, 20, 300, 300), "Stage 2 Sonnet, more repeats": ("sonnet", 80, 18, 120, 40, 20, 300, 300),
             "Stage 2 Haiku": ("haiku", 240, 108, 240, 120, 20, 300, 300, 108), "Opus, sides A and B at ten jobs": ("opus", 80, 0, 80, 0, 0, 0, 0)}
    for name, (m, *n) in plans.items():
        print(f"\n{name} [{m}] " + "  ".join(f"out {o}: ${stage(name, m, o, *n)[0]:.0f}" for o in (600, 900, 1250, 1800)))
        print("   ", {k: round(v, 1) for k, v in stage(name, m, 900, *n)[1].items() if v})
    for o in (600, 900, 1250):
        c = chat(CALLS*10, NEW_IN, o, compact_at=COMPACT); p = padded("sonnet", o)
        print(f"out {o}: job alone {6000+CALLS*(NEW_IN+o):,} tokens ${arm(1,'sonnet',o):.2f}; in ten-job chat ${arm(10,'sonnet',o):.2f}; ten-job chat {CALLS*10*(NEW_IN+o):,} tokens, {c['compactions']} shortenings; "
              f"padded ${p[0]:.2f}, {p[1]:,} tokens, {p[2]} shortenings; night ${night('sonnet',o):.2f}")
