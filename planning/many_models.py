"""Odds for a benchmark with several models. Simulation with assumed noise: no model calls, no data.
Lead test: share of planted items followed, ten open jobs against the same job alone and padded, averaged over all models tested.
All models get the same jobs, dealt afresh into chats for each model and repeat, so jobs are the unit: differences are averaged per job over models, then tested with t (jobs-1).
Repeats may differ by model: `mix` is a list of (ten-job repeats, padded repeats), one per model. Every model has the same weight."""
import numpy as np
from scipy.stats import t
from scipy.special import expit, logit

def sim(mix, drop, pa=.85, jobs=30, items=4, sims=3000, seed=4, sj=.6, sr=.5, sc=.4, sjc=.3, smc=.3, spread=.6):
    """sj job, sr job run, sc chat, sjc how much more some jobs suffer than others, smc the same between models, spread: how good models are (log-odds)."""
    rng = np.random.default_rng(seed); k = 1/np.sqrt(1+.346*(sj**2+sr**2+sc**2+spread**2)); eff = (logit(pa-drop)-logit(pa))/k
    q95 = t.ppf(.975, jobs-1)/np.sqrt(jobs); hit = 0; hw = []; one = {}; pair = []; M = len(mix)
    for _ in range(sims):
        u = rng.normal(0, sj, jobs); jx = rng.normal(0, sjc, jobs)*(drop > 0); d = np.zeros((M, jobs)); bs = []
        for m, (rb, rc) in enumerate(mix):
            v = logit(pa)/k+u+rng.normal(0, spread); e = eff+jx+rng.normal(0, smc)*(drop > 0)
            a = rng.binomial(items, expit(v[:, None]+rng.normal(0, np.hypot(sr, sc), (jobs, rc)))).mean(1)/items
            chat = np.stack([rng.permutation(jobs)//10 for r in range(rb)], 1); c = rng.normal(0, sc, (jobs//10, rb))
            b = rng.binomial(items, expit((v+e)[:, None]+rng.normal(0, sr, (jobs, rb))+np.take_along_axis(c, chat, 0))).mean(1)/items
            d[m] = b-a; bs.append(b); one.setdefault((rb, rc), []).append(q95*d[m].std(ddof=1))
        x = d.mean(0); q = q95*x.std(ddof=1); hit += x.mean()+q < 0; hw.append(q); pair.append(q95*(bs[0]-bs[1]).std(ddof=1) if M > 1 else 0)
    return hit/sims, 100*np.mean(hw), {k: 100*np.mean(v) for k, v in one.items()}, 100*np.mean(pair)

def work(mix, loss, n=30, sj=.10, sc=.06, sr=.25, sm=.05, sims=4000, seed=5):
    """Finished work, average over models: chance of 'as good' (interval above -10 points), 'worse' (interval below 0), 'cannot tell'. mix: (side A repeats, ten-job repeats)."""
    rng = np.random.default_rng(seed); out = np.zeros(3); hw = 0; q95 = t.ppf(.975, n-1)/np.sqrt(n)
    for _ in range(sims):
        jx = rng.normal(0, sj, n); d = np.zeros(n)
        for ra, rb in mix:
            b = np.mean([rng.normal(0, sr, n)+rng.normal(0, sc, n//10)[rng.permutation(n)//10] for _ in range(rb)], 0)
            d += (-loss+rng.normal(0, sm)*(loss > 0)+jx+b-rng.normal(0, sr/np.sqrt(ra), n))/len(mix)
        q = q95*d.std(ddof=1); hw += q; g, w = d.mean()-q > -.10, d.mean()+q < 0; out += [g, w and not g, not g and not w]
    return out/sims, 100*hw/sims

F, O = (2, 1), (3, 2)                                                       # frontier, open
if __name__ == "__main__":
    print("Lead test. Chance to find a drop of 0, 5, 10 points | known to within: average; one model's drop; two frontier models compared at ten jobs")
    for name, mix in (("3 open", [O]*3), ("2 frontier + 2 open", [F]*2+[O]*2), ("3 frontier + 3 open", [F]*3+[O]*3), ("4 frontier + 3 open", [F]*4+[O]*3), ("3 frontier alone", [F]*3)):
        for pa in (.9, .75):
            r = [sim(mix, d, pa) for d in (0, .05, .10)]
            print(f"  {name:20s} followed when padded {pa:.0%}: " + " ".join(f"{x[0]:.0%}" for x in r) + f" | ±{r[2][1]:.1f} | " + ", ".join(f"{'frontier' if k == F else 'open'} ±{v:.0f}" for k, v in r[2][2].items()) + f" | ±{r[2][3]:.0f}")
    print("Finished work, average over models (side A repeats 1 frontier, 2 open): as good / worse / cannot tell")
    for name, mix in (("one frontier model", [(1, 2)]), ("one open model", [(2, 3)]), ("2 + 2", [(1, 2)]*2+[(2, 3)]*2), ("3 + 3", [(1, 2)]*3+[(2, 3)]*3)):
        for loss in (0, .05, .10, .15):
            o, h = work(mix, loss); print(f"  {name:20s} true loss {100*loss:3.0f}: " + " / ".join(f"{x:.0%}" for x in o) + f" | ±{h:.0f}")
    six = [F]*3+[O]*3
    print("Two checks a job, average of six models, drop of 5 and 10 points. Handoffs: ask or go ahead. Last messages: two replies, effect cut by the reader errors we would accept (10% missed, 3% wrongly flagged)")
    for name, cut in (("handoffs", 1), ("last messages", .87)):
        print(f"  {name:14s}", {pa: [f"{sim(six, d*cut, pa, items=2, sims=1500)[0]:.0%}" for d in (.05, .10)] for pa in (.9, .75)})
    print("3 or 6 open jobs once, padded twice, average of three open models:", {pa: [f"{sim([(1, 2)]*3, d, pa, sims=1500)[0]:.0%}" for d in (.05, .10)] for pa in (.9, .75)})
