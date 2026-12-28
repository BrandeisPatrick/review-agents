"""Odds quoted on the pages in checkpoints/. Simulation with assumed noise (many_models.py): no model calls, no data. Takes about 5 minutes.
Each line gives the lowest and highest value over four settings: 90% or 75% of items followed when padded, chats that differ by 0.4 or 0.7 (log-odds)."""
import numpy as np, many_models as mm
from scipy.stats import binom, t
from scipy.special import expit
from nights import night
SET = [(pa, sc) for pa in (.9, .75) for sc in (.4, .7)]; OPEN = [(3, 2)]*3; TWO = [(2, 2)]*2; FRONT = [(2, 1)]*3   # (ten-job repeats, padded repeats) per model
def span(x, f="{:.0%}"): return f.format(min(x))+" to "+f.format(max(x))

def verdicts(mix, rise, pa, sc, sims=1500):
    """Shares of rise found, no 10-point rise, unclear, with the rules of checkpoint 4 (one count)."""
    keep, w = [], mm.width
    def record(y, *a):
        o = w(y, *a)
        if len(y) == len(mix): keep.append(o)
        return o
    mm.width = record; mm.sim(mix, rise, pa, sc=sc, sims=sims); mm.width = w
    a = np.array([(-x, q) for x, _, q in keep]); up = a[:, 0]-a[:, 1] > 0; no = (a[:, 0]+a[:, 1] < .10) & ~up
    return up.mean(), no.mean(), 1-up.mean()-no.mean()

def change(pa, sc, with_, without, J=30, I=4, sims=1500, sj=.6, sr=.5, sjc=.3, spread=.6):
    """Two models: is (rise with shortening, 3 and 2 repeats) minus (rise without, 2 and 2) found to be above zero?"""
    rng = np.random.default_rng(2); s0 = np.sqrt(sj**2+sr**2+sc**2+spread**2); b = mm.level(pa, s0); hit = []
    e = [mm.level(pa-d, np.sqrt(s0**2+.18))-b if d else 0. for d in (with_, without)]
    for _ in range(sims):
        u = rng.normal(0, sj, J); d_, q_ = [], []
        for a, (rb, rc) in enumerate(((3, 2), (2, 2))):
            jx = rng.normal(0, sjc, J)*(e[a] != 0); ys, as_, cs = [], [], []
            for m in range(2):
                v = b+u+rng.normal(0, spread*.3); as_.append(rng.binomial(I, expit(v[:, None]+rng.normal(0, np.hypot(sr, sc), (J, rc)))).mean(1)/I)
                ch = np.stack([rng.permutation(J)//10 for _ in range(rb)], 1); c = rng.normal(0, sc, (J//10, rb)); cs.append(ch)
                ys.append(rng.binomial(I, expit((v+e[a]+jx)[:, None]+rng.normal(0, sr, (J, rb))+np.take_along_axis(c, ch, 0)))/I)
            x, _, q = mm.width(ys, as_, cs, J); d_.append(-x); q_.append(q)
        hit.append(d_[0]-d_[1]-np.hypot(*q_) > 0)
    return np.mean(hit)

if __name__ == "__main__":
    print("1. False alarms, three open models:")
    for sc in (.4, .7, 1.0): print(f"   chats differ by {sc}: right analysis", span([mm.sim(OPEN, 0, pa, sc=sc, sims=4000)[0] for pa in (.9, .75)], "{:.1%}"), "| ignoring chats", span([mm.sim(OPEN, 0, pa, sc=sc, sims=4000, plain=True)[0] for pa in (.9, .75)], "{:.1%}"))
    print("   60 faults all caught: true miss rate under", f"{1-.05**(1/60):.1%}", "| 180:", f"{1-.05**(1/180):.1%}")
    print("2 and 3. A mark is passed if the code is really wrong in 2%, 5%, 10%, 15%:", {f"{k} of {n}": [f"{binom.cdf(k, n, p):.0%}" for p in (.02, .05, .10, .15)] for n, k in ((100, 5), (40, 2))}, "| picker 95 of 100, true 93%, 96%, 98%:", [f"{1-binom.cdf(94, 100, p):.0%}" for p in (.93, .96, .98)])
    print("3. Pilot gap (ten jobs, 2 ten-job and 1 padded repeat) known to within", span([mm.sim([(2, 1)]*3, .1, pa, jobs=10, sc=sc, sims=800)[1] for pa, sc in SET], "{:.0f}"), "points")
    for name, mix in (("4. Lead test, three open models", OPEN), ("5. Rise left without shortening, two models", TWO), ("9. Three frontier models", FRONT)):
        for r in (0, .05, .10, .15):
            v = np.array([verdicts(mix, r, *s) for s in SET]); print(f"{name}, true rise {r:.0%}: found {span(v[:, 0])}, no 10-point rise {span(v[:, 1])}, unclear {span(abs(v[:, 2]))}", flush=True)
    print("4. Pasted against lived, two models once, true gap 10 and 20:", [span([mm.sim([(1, 1)]*2, d, pa, sc=sc, sims=1000)[0] for pa, sc in SET]) for d in (.10, .20)])
    print("4. Pasted against padded, two models, once and twice, true gap 10 and 20:", [span([mm.sim([(1, 2)]*2, d, pa, sc=sc, sims=1000)[0] for pa, sc in SET]) for d in (.10, .20)])
    for a, b in ((.20, .05), (.10, 0), (.10, .05)): print(f"5. Rise falls from {a:.0%} to {b:.0%} without shortening: seen", span([change(pa, sc, a, b) for pa, sc in SET]))
    for name, cut in (("handoffs", 1), ("last messages (reader errors counted)", .87)): print(f"6. Loss of 5 and 10 points, {name}:", [span([mm.sim(OPEN, d*cut, pa, items=2, sims=1000, sc=sc)[0] for pa, sc in SET]) for d in (.05, .10)])
    for loss in (0, .05, .10): print(f"7. Finished work, true loss {loss:.0%}: as good, worse, cannot tell", [f"{x:.0%}" for x in mm.work([(2, 3)]*3, loss)[0]])
    rng = np.random.default_rng(3); r = np.array([night(rng, .6, 2.0, 3, 1, 2) for _ in range(20000)]); g = r[:, 2]-r[:, 1]
    for sd in (g.std(), 2.5):
        z = rng.normal(g.mean()/2, sd, (20000, 10, 3)).mean(2); print(f"8. Half the gain of shortest first ({g.mean()/2:.1f} jobs), nights differ by {sd:.1f}: found {(z.mean(1)-t.ppf(.975, 9)*z.std(1, ddof=1)/10**.5 > 0).mean():.0%}")
