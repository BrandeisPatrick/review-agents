"""Budget by stage, from cost.py. All numbers are estimates before any run; the pilot replaces them."""
from cost import chat, usd
import argparse
CALLS, NEW_IN, OUT, COMPACT = 35, 1500, 600, 100_000   # per job: model calls; tokens of new input and output per call

def arm(load, job_runs, m, calls=CALLS):
    c = chat(calls*load, NEW_IN, OUT, compact_at=COMPACT); return usd(c, m)/load*job_runs, c["compactions"]
def padded(job_runs, m, pad=200_000):
    """Job alone; after the facts are planted, `pad` tokens of prewritten filler are added in 10 pieces; same shortening rule."""
    base = chat(CALLS, NEW_IN, OUT, compact_at=COMPACT)
    fill = chat(10, pad//10, 100, compact_at=COMPACT, start=30_000)
    return (usd(base, m)+usd(fill, m))*job_runs
def person(messages, m="haiku"):  # one small choice per agent question or delivery
    return usd(dict(write=3000, read=0, out=200), m)*messages
def judge(items, inp, out, tokens_in=6000, tokens_out=500):
    return items*(tokens_in*inp+tokens_out*out)/1e6
def night(m, calls=200): return usd(chat(calls, 700, 450, compact_at=COMPACT), m)

def stage(name, m, a, b3, b10, pad, nights, judged):
    rows = {"side A, one chat per job": arm(1, a, m)[0], "side B, 3 jobs": arm(3, b3, m)[0], "side B, 10 jobs": arm(10, b10, m)[0],
            "same job alone, padded": padded(pad, m), "nights (idea 3)": nights*night(m),
            "simulated person": person(12*(a+b3+b10+pad)), "two judges": judge(judged, 2, 10)+judge(judged, 1, 5)}
    t = sum(rows.values()); print(f"\n{name} [{m}]"); [print(f"  {k:28s} ${v:7.1f}") for k, v in rows.items()]
    print(f"  {'sum':28s} ${t:7.1f}   with 30% spare ${1.3*t:7.1f}")
if __name__ == "__main__":
    for m in ("sonnet", "opus"):
        stage("Pilot: 10 jobs", m, 20, 9, 20, 5, 3, 100)
        stage("Main: 30 jobs x4", m, 120, 120, 120, 30, 20, 400)
        stage("Lean main: 20 jobs x4, load 10 first", m, 80, 0, 80, 20, 20, 300)
