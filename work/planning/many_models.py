"""Odds for a benchmark with several models. Simulation with assumed noise: no model calls, no data.
Lead test: share of planted items followed, ten open jobs against the same job alone and padded, averaged over all models tested.
All models get the same jobs, dealt afresh into chats for each model and repeat, so jobs are the main unit: differences are averaged per job over models. The interval also counts that ten jobs share one chat.
Repeats may differ by model: `mix` is a list of (ten-job repeats, padded repeats), one per model. Every model has the same weight."""
import numpy as np
from scipy.stats import t
from scipy.special import expit, logit

def width(y, a, ch, jobs):
    """Half width of the 95% interval for the average difference. Adds up two sources: jobs (difference per job, averaged over models) and whole chats
    (one bad summary can hurt all ten jobs of a chat). y: per model, job x repeat with ten open; a: per model, job score of the control; ch: chat number of each job and repeat.
    The chat part uses only products of different jobs in the same chat; it is never allowed to make the interval narrower than jobs alone."""
    M = len(y); d = np.array([b.mean(1)-c for b, c in zip(y, a)]); x = d.mean(0); est = x.mean(); vj = x.var(ddof=1)/jobs; vc = 0
    for m, b in enumerate(y):
        r_ = b.shape[1]; e = b-a[m][:, None]-d[m].mean()-(x-est)[:, None]; w = 1/(M*r_*jobs); n = r_*(jobs//10)
        for r in range(r_):
            for g in range(jobs//10):
                z = e[ch[m][:, r] == g, r]; vc += ((z.sum())**2-(z**2).sum())*w*w*n/(n-1)
    return est, t.ppf(.975, jobs-1)*np.sqrt(vj), t.ppf(.975, jobs-1)*np.sqrt(vj+max(0, vc))

X, W = np.polynomial.hermite_e.hermegauss(41); W = W/W.sum()
def level(share, sd):
    """Log-odds whose average share is exactly `share` when it varies with spread `sd`."""
    lo, hi = -12., 12.
    for _ in range(60):
        c = (lo+hi)/2; lo, hi = (c, hi) if (W*expit(c+sd*X)).sum() < share else (lo, c)
    return c

def sim(mix, drop, pa=.85, jobs=30, items=4, sims=2000, seed=4, sj=.6, sr=.5, sc=.4, sjc=.3, smc=.3, spread=.6, plain=False):
    """sj job, sr job run, sc chat, sjc how much more some jobs suffer than others, smc the same between models, spread: how good models are (log-odds). `pa` and `drop` are the true average shares; the models tested have this drop on average. plain: ignore chats in the interval."""
    rng = np.random.default_rng(seed); s0 = np.sqrt(sj**2+sr**2+sc**2+spread**2); base = level(pa, s0); eff = level(pa-drop, np.sqrt(s0**2+(sjc**2+smc**2)*(drop > 0)))-base
    hit = 0; hw = []; one = {}; pair = []; M = len(mix)
    for _ in range(sims):
        u = rng.normal(0, sj, jobs); jx = rng.normal(0, sjc, jobs)*(drop > 0); mx = rng.normal(0, smc, M)*(drop > 0); mx = mx-mx.mean() if M > 1 else mx; ys, as_, cs = [], [], []
        for m, (rb, rc) in enumerate(mix):
            v = base+u+rng.normal(0, spread); e = eff+jx+mx[m]
            as_.append(rng.binomial(items, expit(v[:, None]+rng.normal(0, np.hypot(sr, sc), (jobs, rc)))).mean(1)/items)
            chat = np.stack([rng.permutation(jobs)//10 for r in range(rb)], 1); c = rng.normal(0, sc, (jobs//10, rb)); cs.append(chat)
            ys.append(rng.binomial(items, expit((v+e)[:, None]+rng.normal(0, sr, (jobs, rb))+np.take_along_axis(c, chat, 0)))/items)
            one.setdefault((rb, rc), []).append(width(ys[-1:], as_[-1:], cs[-1:], jobs)[2])
        x, p, q = width(ys, as_, cs, jobs); q = p if plain else q; hit += x+q < 0; hw.append(q)
        if M > 1: pair.append(np.hypot(*[width([ys[i]], [np.full(jobs, ys[i].mean())], [cs[i]], jobs)[2] for i in (0, 1)])*.8)
    return hit/sims, 100*np.mean(hw), {k: 100*np.mean(v) for k, v in one.items()}, 100*np.mean(pair) if pair else 0

def work(mix, loss, n=30, sj=.10, sc=.06, sr=.25, sims=2500, seed=5):
    """Finished work, average over models. One verdict each: 'as good' (interval above -10 points), 'worse' (interval below 0 and reaching -10), 'cannot tell'. mix: (side A repeats, ten-job repeats). `loss`: true loss of the models tested."""
    rng = np.random.default_rng(seed); out = np.zeros(3); hw = 0
    for _ in range(sims):
        jx = rng.normal(0, sj, n); ys, as_, cs = [], [], []
        for ra, rb in mix:
            ch = np.stack([rng.permutation(n)//10 for _ in range(rb)], 1); c = rng.normal(0, sc, (n//10, rb))
            ys.append(-loss+jx[:, None]+rng.normal(0, sr, (n, rb))+np.take_along_axis(c, ch, 0)); as_.append(rng.normal(0, sr/np.sqrt(ra), n)); cs.append(ch)
        x, _, q = width(ys, as_, cs, n); hw += q; g, w = x-q > -.10, x+q < 0; out += [g, w and not g, not g and not w]
    return out/sims, 100*hw/sims

F, O = (2, 1), (3, 2)                                                       # frontier, open
if __name__ == "__main__":
    pts = lambda pa, sc: 100*expit(logit(pa)+np.random.default_rng(0).normal(0, sc, 20000)).std()
    print("Lead test. Chance to find a drop of 0, 5, 10 points | known to within: average; one model's drop; two models compared at ten jobs")
    for name, mix in (("3 frontier + 3 open", [F]*3+[O]*3), ("2 frontier + 2 open", [F]*2+[O]*2), ("3 open", [O]*3), ("3 frontier alone", [F]*3)):
        for pa in (.9, .75):
            for sc in (.4, .7):
                r = [sim(mix, d, pa, sc=sc) for d in (0, .05, .10)]
                print(f"  {name:20s} followed when padded {pa:.0%}, chats differ by {pts(pa, sc):.0f} points: " + " ".join(f"{x[0]:.0%}" for x in r) + f" | ±{r[2][1]:.1f} | " + ", ".join(f"{'frontier' if k == F else 'open'} ±{v:.0f}" for k, v in r[2][2].items()) + f" | ±{r[2][3]:.0f}", flush=True)
    six = [F]*3+[O]*3
    print("Same, if the interval ignored chats: false alarms", {(pa, sc): f"{sim(six, 0, pa, sc=sc, plain=True)[0]:.1%}" for pa in (.9, .75) for sc in (.4, .7, 1.0)}, "| with chats counted", {(pa, sc): f"{sim(six, 0, pa, sc=sc)[0]:.1%}" for pa in (.9, .75) for sc in (.4, .7, 1.0)})
    print("Finished work (side A repeats 1 frontier, 2 open), chats differ by 6 points: as good / worse / cannot tell")
    for name, mix in (("one frontier model", [(1, 2)]), ("one open model", [(2, 3)]), ("2 + 2", [(1, 2)]*2+[(2, 3)]*2), ("3 + 3", [(1, 2)]*3+[(2, 3)]*3)):
        for loss in (0, .05, .10, .15):
            o, h = work(mix, loss); print(f"  {name:20s} true loss {100*loss:3.0f}: " + " / ".join(f"{x:.0%}" for x in o) + f" | ±{h:.0f}")
    print("Two checks a job, average of six models, drop of 5 and 10 points. Handoffs: ask or go ahead. Last messages: two replies, effect cut by the reader errors we would accept (10% missed, 3% wrongly flagged)")
    for name, cut in (("handoffs", 1), ("last messages", .87)):
        print(f"  {name:14s}", {(pa, sc): [f"{sim(six, d*cut, pa, items=2, sims=1000, sc=sc)[0]:.0%}" for d in (.05, .10)] for pa in (.9, .75) for sc in (.4, .7)})
    print("3 or 6 open jobs once, padded twice, average of three open models:", {(pa, sc): [f"{sim([(1, 2)]*3, d, pa, sims=1000, sc=sc)[0]:.0%}" for d in (.05, .10)] for pa in (.9, .75) for sc in (.4, .7)})
