"""EARLIER PLAN (two Claude models), kept for the record. Current numbers: menu.py and many_models.py.
Smallest gap a design can show. Pure simulation with made-up effect sizes: no model calls, no data.

Finished-work score per job run is in [0, 1] (share of code checks passed).
Side A: every job alone. Side B: chats that each hold `load` jobs from a pool of `n_jobs`.
Random parts: job difficulty, job-by-side effect, chat effect shared by all jobs in one chat, run noise.
Analysis: per-job paired difference is not enough because jobs in a chat share fate, so the
standard error comes from a two-way cluster rule (job and chat), as in Cameron, Gelbach and Miller 2011.
"""
import numpy as np, json, sys

def simulate(n_jobs, load, reps, gap, sd_job_side, sd_chat, sd_run, sims, seed):
    rng = np.random.default_rng(seed)
    chats_per_rep = n_jobs // load
    est, se = np.empty(sims), np.empty(sims)
    job = np.tile(np.arange(n_jobs), reps)
    for s in range(sims):
        js = rng.normal(0, sd_job_side, n_jobs)
        chat = np.empty(n_jobs * reps, int)
        for r in range(reps):
            perm = rng.permutation(n_jobs)
            c = np.empty(n_jobs, int); c[perm] = np.arange(n_jobs) // load
            chat[r*n_jobs:(r+1)*n_jobs] = c + r * chats_per_rep
        ce = rng.normal(0, sd_chat, chats_per_rep * reps)
        a = rng.normal(0, sd_run, n_jobs * reps)                       # job mean cancels in the pair
        b = -gap + js[job] + ce[chat] + rng.normal(0, sd_run, n_jobs * reps)
        d = b - a
        m = d.mean(); e = d - m; N = len(d)
        vj = np.sum(np.bincount(job, e) ** 2) * n_jobs / (n_jobs - 1)
        G = chats_per_rep * reps
        vc = np.sum(np.bincount(chat, e) ** 2) * G / (G - 1)
        v = max(vj + vc - np.sum(e ** 2), vj, vc) / N ** 2
        est[s], se[s] = m, np.sqrt(v)
    from scipy.stats import t
    df = min(n_jobs, chats_per_rep * reps) - 1
    q = t.ppf(0.975, df)
    return dict(worse=float(np.mean(est + q * se < 0)), halfwidth=float(np.mean(q * se)),
                as_good=float(np.mean(est - q * se > -0.10)))

def mde(design, noise, sims=1500, target=0.8):
    lo, hi = 0.0, 0.8
    for _ in range(9):
        mid = (lo + hi) / 2
        if simulate(**design, gap=mid, **noise, sims=sims, seed=1)["worse"] < target: lo = mid
        else: hi = mid
    return round(hi, 3)

if __name__ == "__main__":
    noises = {"pass/fail score": dict(sd_job_side=.15, sd_chat=.08, sd_run=.42),
              "share-of-checks score": dict(sd_job_side=.10, sd_chat=.06, sd_run=.25)}
    designs = {"10 jobs x2, load 10": dict(n_jobs=10, load=10, reps=2), "10 jobs x4, load 10": dict(n_jobs=10, load=10, reps=4),
               "20 jobs x4, load 10": dict(n_jobs=20, load=10, reps=4), "20 jobs x6, load 10": dict(n_jobs=20, load=10, reps=6),
               "30 jobs x2, load 10": dict(n_jobs=30, load=10, reps=2), "30 jobs x4, load 10": dict(n_jobs=30, load=10, reps=4),
               "30 jobs x6, load 10": dict(n_jobs=30, load=10, reps=6), "30 jobs x4, load 3": dict(n_jobs=30, load=3, reps=4),
               "40 jobs x4, load 10": dict(n_jobs=40, load=10, reps=4)}
    for nn, noise in noises.items():
        print("\n##", nn, noise)
        for dn, d in designs.items():
            z = simulate(**d, gap=0.0, **noise, sims=2000, seed=2)
            print(f"{dn:22s} smallest gap at 80% power {mde(d, noise):.2f} | false alarm {z['worse']:.3f} | "
                  f"half-width {z['halfwidth']:.2f} | says 'as good' if truly equal {z['as_good']:.2f}")
