"""How much can clever scheduling gain in one night over 'first come, first served, but park stuck jobs'? Free simulation of scripted stand-in jobs; no model calls.
20 jobs known at the start of the night, 8 hours, own cap 5, fewer slots while colleagues are busy. `stuck` jobs need the person after a hidden share of their work and
cannot finish at night. `hang` jobs run on without progress until stopped. Work is `load` times the slot time. Best plan: knows all lengths, skips stuck and hanging jobs,
shortest first (optimal for the number done with equal slots that open up over time; close to it when slots close)."""
import numpy as np
H = 480.
def night(rng, sigma, load, stuck, hang, busy, timeout=60.):
    kind = rng.permutation(np.r_[np.full(stuck, 1), np.full(hang, 2), np.zeros(20-stuck-hang)]); w = rng.lognormal(0, sigma, 20)
    start = np.zeros(5); start[:busy] = rng.uniform(60, 240, busy)             # slots colleagues hold early in the night
    w *= load*(5*H-start.sum())/w.sum(); at = w*rng.uniform(.1, .7, 20)       # when a stuck or hanging job stops moving
    def run(order, skip=False, park=True):
        free = start.copy(); done = 0
        for j in order:
            i = free.argmin(); t = free[i]
            if t >= H: break
            if kind[j] == 0: free[i] = t+w[j]; done += free[i] <= H
            elif skip: continue
            elif not park: free[i] = H
            else: free[i] = t+at[j]+(timeout if kind[j] == 2 else 0)
        return done
    o = np.arange(20); s = np.argsort(w)
    return run(o, park=False), run(o), run(s), run(s, skip=True)
if __name__ == "__main__":
    print("spread of job lengths, load, stuck, hanging, colleagues | jobs done of 20: FCFS, FCFS+parking, shortest first+parking, best plan | best minus parking (share of nights with 3 or more)")
    for sigma in (.6, 1.0, 1.4):
        for load in (1.5, 2.0):
            for stuck, hang in ((3, 1), (5, 3)):
                rng = np.random.default_rng(1); r = np.array([night(rng, sigma, load, stuck, hang, 2) for _ in range(4000)]); g = r[:, 3]-r[:, 1]
                print(f"{sigma:.1f} {load:.1f} {stuck} {hang} 2 | " + " ".join(f"{x:5.1f}" for x in r.mean(0)) + f" | {g.mean():.1f} ({(g >= 3).mean():.0%})")
