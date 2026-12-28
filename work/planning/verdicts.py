"""EARLIER PLAN (two Claude models), kept for the record. Current numbers: menu.py and many_models.py.
Odds of each verdict on finished work, and power for the lead forgetting test. Simulation with assumed noise: no model calls, no data.
Unequal repeats: side A `ra`, side B `rb` ten-job chats per job. Jobs are reshuffled into chats at every repeat.
Per-job means are compared; two-way cluster standard error (job, chat); t with min(jobs, chats)-1 degrees of freedom."""
import numpy as np
from scipy.stats import t, nct
import power_items as pi

def verdict(n, load, ra, rb, loss, sj=.10, sc=.06, sr=.25, sims=4000, seed=5):
    rng = np.random.default_rng(seed); per = n//load; G = per*rb; job = np.tile(np.arange(n), rb); out = np.zeros(3); hw = 0
    for _ in range(sims):
        chat = np.concatenate([np.argsort(rng.permutation(n))//load + r*per for r in range(rb)])
        b = -loss + rng.normal(0, sj, n)[job] + rng.normal(0, sc, G)[chat] + rng.normal(0, sr, n*rb)
        a = rng.normal(0, sr/np.sqrt(ra), n); bm = np.bincount(job, b)/rb; d = bm-a; m = d.mean()
        e = b-bm[job]; vc = np.sum(np.bincount(chat, e)**2)*G/(G-1)/len(b)**2; vr = np.sum(e**2)/len(b)**2
        q = t.ppf(.975, min(n, G)-1)*np.sqrt(d.var(ddof=1)/n+max(vc-vr, 0)); hw += q
        good, worse = m-q > -.10, m+q < 0
        out += [good, worse, not good and not worse]
    return out/sims, hw/sims

if __name__ == "__main__":
    for name, n, ra, rb in (("20 jobs, A x4, B x4", 20, 4, 4), ("20 jobs, A x4, B x6", 20, 4, 6), ("20 jobs, A x12, B x12", 20, 12, 12)):
        for loss in (0, .05, .10, .15):
            o, h = verdict(n, 10, ra, rb, loss)
            print(f"{name:24s} true loss {loss*100:3.0f}: as good {o[0]:.0%}, worse {o[1]:.0%}, cannot tell {o[2]-0:.0%} (both true at once counts as good) | half-width {h*100:.0f} points")
    print("\nLead test: planted items without look-alikes, ten jobs against padded; chance to find a drop")
    for name, rb, rc in (("B x4, control x2", 4, 2), ("B x6, control x2", 6, 2), ("B x6, control x3", 6, 3), ("B x12, control x6", 12, 6)):
        for pa in (.9, .75):
            print(f"{name:20s} followed when padded {pa:.0%}:", " ".join(f"-{int(round(d*100))}:{pi.run(20, 10, rb, rc, 4, pa, pa-d)[0]:.0%}" for d in (0, .05, .08, .10, .12, .15, .20)))
    print("\nNights: smallest mean gain found 4 times in 5, paired, 20 nights")
    for sd in (2, 3):
        d = next(x for x in np.arange(.3, 1.2, .005) if 1-nct.cdf(t.ppf(.975, 19), 19, x*np.sqrt(20)) >= .8); print(f"  spread {sd} jobs: {d*sd:.1f} jobs of 20")
