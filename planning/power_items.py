"""EARLIER PLAN (two Claude models), kept for the record. Current numbers: menu.py and many_models.py.
Smallest drop in 'planted item followed' that a design can show. Simulation with assumed effects: no model calls, no data.
Items sit in job runs, job runs sit in chats. Logit model with job, job-run and chat effects.
Control = same job alone, padded, possibly with fewer repeats. Per-job means are compared; two-way cluster standard error (job, chat)."""
import numpy as np
from scipy.stats import t
from scipy.special import expit, logit

def run(n_jobs, load, reps, reps_c, items, p_a, p_b, sims=1200, seed=3, sj=.6, sr=.5, sc=.4, alpha=.05):
    rng = np.random.default_rng(seed); per = n_jobs//load; G = per*reps
    job = np.tile(np.arange(n_jobs), reps); jobc = np.tile(np.arange(n_jobs), reps_c); hit = 0; hw = []
    k = 1/np.sqrt(1 + .346*(sj**2+sr**2+sc**2))
    for _ in range(sims):
        chat = np.concatenate([np.argsort(rng.permutation(n_jobs))//load + r*per for r in range(reps)])
        u = rng.normal(0, sj, n_jobs)
        a = rng.binomial(items, expit(logit(p_a)/k + u[jobc] + rng.normal(0, np.hypot(sr, sc), len(jobc))))/items
        b = rng.binomial(items, expit(logit(p_b)/k + u[job] + rng.normal(0, sr, len(job)) + rng.normal(0, sc, G)[chat]))/items
        am = np.bincount(jobc, a)/reps_c; bm = np.bincount(job, b)/reps; d = bm-am; est = d.mean()
        vj = d.var(ddof=1)/n_jobs                                             # between jobs, includes run noise of both sides
        e = b-bm[job]; cm = np.bincount(chat, e); vc = np.sum(cm**2)*G/(G-1)/len(b)**2; vr = np.sum(e**2)/len(b)**2
        se = np.sqrt(vj+max(vc-vr, 0)); q = t.ppf(1-alpha/2, min(n_jobs, G)-1)
        hit += est+q*se < 0; hw.append(q*se)
    return hit/sims, np.mean(hw)

if __name__ == "__main__":
    for name, d in {"stage 1: 10 jobs x2, control x1": dict(n_jobs=10, reps=2, reps_c=1), "20 jobs x4, control x2": dict(n_jobs=20, reps=4, reps_c=2),
                    "20 jobs x4, control x4": dict(n_jobs=20, reps=4, reps_c=4), "20 jobs x6, control x3": dict(n_jobs=20, reps=6, reps_c=3)}.items():
        for pa in (.90, .75):
            out = []
            for drop in (0, .05, .10, .15, .20):
                p, h = run(load=10, items=6, p_a=pa, p_b=pa-drop, **d); out.append(f"-{drop*100:.0f}pt:{p:.2f}")
            print(f"{name:34s} followed alone {pa:.0%}, 6 items a job | chance to detect", " ".join(out), f"| half-width {h:.3f}")
