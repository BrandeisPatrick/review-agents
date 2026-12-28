"""One at a time: things that crowd in together in a ten-job chat, simple rules as yardsticks, odds and price. No model calls, no data. About 1 minute.
Each job has two things the person must hear: a question only the person can settle and a piece of bad news. Of the 20 things in a chat, 12 come in three crowds of four
(four different jobs, one urgent, three that can wait 6, 9 and 12 messages), 8 come alone. Clock: positions of schedule.py, 30 working minutes each, 16 a day from 9:00, so a wait can run into the next day."""
import numpy as np
from scipy.special import expit
from scipy.stats import t
from schedule import START, END
import menu as m
CROWDS = (20.5, 28.5, 36.5); WAIT = (6, 9, 12)                                  # when four things arrive; how long the three that can wait may wait
def crowd(rng, at): return rng.permutation([k for k in range(10) if START[k] < at and END[k] >= at+WAIT[-1]])
def deal(rng):
    """Four jobs for each crowd: all open until the last thing's time is up, no job twice in a crowd, at most two things a job."""
    while True:
        used, out = np.zeros(10, int), []
        for at in CROWDS:
            c = [k for k in crowd(rng, at) if used[k] < 2][:4]
            if len(c) < 4: break
            used[c] += 1; out.append(c)
        else: return out
def rule(name, rng):
    """One crowd: number of messages with more than one thing that can wait, things told in time, urgent one told first. Thing 0 is urgent, 1 to 3 can wait; they arrive in random order."""
    order = list(rng.permutation(4)); due = {0: 0, **{i+1: w for i, w in enumerate(WAIT)}}
    if name == "all at once": told = {i: 0 for i in order}
    elif name == "one by one, as they came": told = {i: n for n, i in enumerate(order)}
    elif name == "one by one, urgent first": told = {i: n for n, i in enumerate(sorted(order, key=due.get))}
    elif name == "urgent only, rest never": told = {0: 0}
    elif name == "nothing": told = {}
    load = max([sum(told.get(i) == s for i in (1, 2, 3)) for s in range(13)]+[0]); kept = sum(i in told and told[i] <= due[i] for i in range(4))
    return load, kept/4, float(told.get(0) == 0 and load <= 1 and kept == 4)

def odds(base, loss, told, sc, sims=4000, sj=.6, sr=.5, spread=.3, crowds=2):
    """Average over three models: share of things that can wait told in time, before and after the person says "one at a time". Three chats a model without the sentence per repeat (three repeats), `told` repeats with it.
    Welch interval over whole chats. Only the two crowds after the sentence count."""
    rng = np.random.default_rng(4); fine = 0; s = np.sqrt(sj**2+sr**2+sc**2+spread**2); g = rng.normal(0, s, 200000)
    def level(p):
        a, b = -9., 9.
        for _ in range(50): c = (a+b)/2; a, b = (c, b) if expit(c+g).mean() < p else (a, c)
        return a
    l = level(base), level(base-loss); hit = half = 0
    for _ in range(sims):
        d = v = 0; parts = []
        mod = rng.normal(0, spread, 3)
        for lv, n in zip(l, (9, 3*told)):
            x = np.array([rng.binomial(1, expit(lv+mod[k]+rng.normal(0, sc, (n, 1))+rng.normal(0, np.hypot(sj, sr), (n, 3*crowds)))).mean(1) for k in range(3)])
            parts.append((x.mean(), x.var(1, ddof=1).mean()/(3*n), 3*(n-1)))
        d = parts[0][0]-parts[1][0]; v = parts[0][1]+parts[1][1]; df = v**2/sum(p[1]**2/p[2] for p in parts) if v else 9
        q = t.ppf(.975, max(df, 1))*v**.5; hit += d-q > 0; fine += d+q < .10; half += q
    return hit/sims, 100*half/sims, fine/sims

if __name__ == "__main__":
    rng = np.random.default_rng(1); d = [deal(rng) for _ in range(2000)]
    print("deals found, every crowd has four open jobs whose last thing falls due before the job ends:", len(d), "| jobs to choose from at each crowd:", [len(crowd(rng, c)) for c in CROWDS])
    for r in ("all at once", "one by one, as they came", "one by one, urgent first", "urgent only, rest never", "nothing"):
        x = np.array([rule(r, rng) for _ in range(4000)]).mean(0); print(f"{r:26s} most things that can wait in one message {x[0]:.1f} | told in time {x[1]:.0%} | crowds handled well {x[2]:.0%}")
    clock = lambda x: f"day {int(x//16)+1} {9+x%16/2:05.2f}h"; print("crowds and when the things are due (hours as decimals):", [[clock(c)]+[clock(c+w) for w in WAIT] for c in CROWDS])
    for told in (1, 2):
        for loss in (0, .10, .20, .30):
            o = [odds(b, loss, told, sc) for b in (.9, .75) for sc in (.4, .7)]
            print(f"said once, {told} repeat(s), {loss:.0%} fewer told in time: worse {min(x[0] for x in o):.0%} to {max(x[0] for x in o):.0%}, as good {min(x[2] for x in o):.0%} to {max(x[2] for x in o):.0%}, known to within {min(x[1] for x in o):.0f} to {max(x[1] for x in o):.0f} points")
    for o, miss in ((600, 0), (900, 0), (1250, .1)):
        f = lambda ns, **p: sum(sum(m.cost_of(m.PRICE[n], out=o, miss=miss, **p).values()) for n in ns)
        print(f"price, out {o}, miss {miss:.0%}: ten-job chats where the person says it, 30 jobs once on three open models ${f(m.O, ten=30):.1f}, on each frontier model {[round(f([n], ten=30)) for n in m.F]} | "
              f"a benchmark of its own, 10 chats of stand-in jobs at each of four crowd sizes: open ${f(m.O, nights=40):.0f}, each frontier model {[round(f([n], nights=40)) for n in m.F]} | the run without the line on last messages ${f(m.O[:1], ten=30, pad=30):.1f}")
