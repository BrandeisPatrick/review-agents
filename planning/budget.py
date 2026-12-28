"""Budget by stage, from cost.py. All numbers are estimates before any run; the pilot replaces them."""
from cost import chat, usd, P
CALLS, NEW_IN, OUT, COMPACT = 35, 1500, 600, 100_000   # per job: model calls; tokens of new input and output per call
HELPER = 1.2                                           # assumed extra tokens on side B for briefs to helpers and their reports
SPARE = 1.3

def arm(load, job_runs, m, calls=CALLS):
    extra = HELPER if load > 1 else 1.0
    return usd(chat(calls*load, NEW_IN, OUT, compact_at=COMPACT), m)/load*job_runs*extra
def padded(job_runs, m, pad=200_000):
    """Job alone; after the items are planted, `pad` tokens of prewritten filler are added in 10 pieces; same shortening rule."""
    base = chat(CALLS, NEW_IN, OUT, compact_at=COMPACT)
    fill = chat(10, pad//10, 100, compact_at=COMPACT, start=30_000)
    return (usd(base, m)+usd(fill, m))*job_runs
def person(messages): return usd(dict(write=3000, read=0, out=200), "haiku")*messages    # small model only picks the card item
def judges(items, tin=6000, tout=500):                     # Opus 5.6 in batch ($2/$10) plus GPT-6.1 Terra ($1/$5)
    return items*((tin*2+tout*10)+(tin*1+tout*5))/1e6
def probes(n, m): return n*(100_000*P[m]["read"]+300*P[m]["out"])/1e6   # throwaway copies, cached
def night(m, calls=120): return usd(chat(calls, 700, 450, compact_at=COMPACT), m)

def stage(name, m, a, b3, b10, plain10, pad, nights, judged, asked):
    rows = {"side A, one chat per job": arm(1, a, m), "side B, 3 jobs": arm(3, b3, m), "side B, 10 jobs": arm(10, b10, m),
            "side B, 10 jobs, no helpers": arm(10, plain10, m)/HELPER, "same job alone, padded": padded(pad, m),
            "memory questions on copies": probes(asked, m), "nights (idea 3)": nights*night(m),
            "simulated person": person(12*(a+b3+b10+plain10+pad)), "two judges": judges(judged)}
    t = sum(rows.values()); print(f"\n{name} [{m}]"); [print(f"  {k:28s} ${v:7.1f}") for k, v in rows.items()]
    print(f"  {'sum':28s} ${t:7.1f}   with 30% spare ${SPARE*t:7.1f}"); return t

if __name__ == "__main__":
    for m in ("sonnet", "opus", "haiku"):
        print(f"\nper job run [{m}]: alone {arm(1,1,m):.3f}, chat of 3 {arm(3,1,m):.3f}, chat of 10 {arm(10,1,m):.3f}, padded {padded(1,m):.3f}, one night {night(m):.3f}")
        stage("Stage 1: 10 jobs", m, 20, 9, 20, 0, 5, 3, 100, 60)
        stage("Stage 2: 20 jobs, 4 repeats", m, 80, 36, 80, 0, 40, 25, 300, 300)
        stage("Stage 2 larger: 20 jobs, 6 repeats", m, 120, 36, 120, 0, 40, 25, 300, 300)
    c = chat(CALLS*10, NEW_IN, OUT, compact_at=COMPACT); print("\nten-job chat:", c, "| total new tokens", CALLS*10*(NEW_IN+OUT))
    print("one job alone:", chat(CALLS, NEW_IN, OUT, compact_at=COMPACT))
