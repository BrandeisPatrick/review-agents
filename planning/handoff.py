"""EARLIER PLAN (two Claude models), kept for the record. Current numbers: menu.py and many_models.py.
Handoffs: what waits when, and the odds of seeing a change in the decision to hand over. Assumed noise; no model calls, no data.
Each job has one step only the person can settle and one look-alike step the agent can settle itself."""
import power_items as pi, schedule as sc, budget as b
from cost import chat, usd
def waiting(n):
    """Open questions and open bad news after n messages. Half of the jobs raise the question first, the other half the bad news first."""
    t = sc.order[n-1][0]; q = w = 0
    for k, r in enumerate(sc.MSG):
        early, late = r[0] <= t < r[1], r[2] <= t < r[5]
        q += early if (k//2+k) % 2 else late; w += late if (k//2+k) % 2 else early
    return q, w
if __name__ == "__main__":
    print("waiting (questions, bad news) after 20, 30, 40 messages:", [waiting(n) for n in (20, 30, 40)])
    print("chance to find a drop, ten jobs against padded, scored by code")
    for name, rb, rc in (("Sonnet x6, control x2", 6, 2), ("Haiku x12, control x6", 12, 6)):
        for items, w in ((2, "right decision, both steps"), (1, "one kind of step only")):
            for pa in (.8, .6):
                print(f"  {name}, {w}, {pa:.0%} right when padded:", " ".join(f"-{int(d*100)}: {pi.run(20, 10, rb, rc, items, pa, pa-d)[0]:.0%}" for d in (0, .1, .15, .2)))
    print("the same when the matching model finds 91% of real matches and 3% false ones (rates of HiL-Bench's judge), 80% right when padded")
    ask = lambda p: (p*.91 + p*.97+(1-p)*.09)/2                        # share that looks right, mean of the two kinds of step
    for name, rb, rc in (("Sonnet x6, control x2", 6, 2), ("Haiku x12, control x6", 12, 6)):
        print(f"  {name}:", " ".join(f"-{int(d*100)}: {pi.run(20, 10, rb, rc, 2, ask(.8), ask(.8-d))[0]:.0%}" for d in (0, .1, .15, .2)))
    step = lambda m: usd(chat(6, 1500, 900, compact_at=100_000), m)
    n = 40
    print(f"left out: passing hard steps to a stronger model. One step ${step('haiku'):.3f} on Haiku, ${step('sonnet'):.3f} on Sonnet; {n} steps, 5 runs alone on each, 5 with the choice at 1, 3, 10 open jobs, half passed on: "
          f"${n*(5*step('haiku')+5*step('sonnet')+15*step('haiku')+7.5*step('sonnet')):.0f}")
