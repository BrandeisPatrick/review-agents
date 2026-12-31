"""Read the original calibration archives. No draws, generated trials, or replacement verdicts.

Run in the approved private checkout with PYTHONPATH=work. The public
recovery branch intentionally omits audit_calibration and its private inputs.
Pass the local index hash explicitly. Only aggregate quantities are printed.
"""
from collections import Counter
import json
from pathlib import Path
import sys

import numpy as np
from scipy.special import stdtrit
from audit_calibration import check, digest, frequencies, read, require


def equal(x, y):
    np.testing.assert_allclose(x, y, rtol=0., atol=1.e-13)


def verify_terms(reg, trials):
    """Independent reconstruction using the original slot order and saved registrations."""
    jobs = reg["jobs"].astype(int)
    u, g = reg["unreached"], reg["gone"]
    size = jobs.shape[0]
    miss = np.unpackbits(reg["miss"], axis=1)[:, :450].sum(axis=2)
    hist = []
    for j in range(2):
        num = np.where(u, 4*j, np.where(g, 4, miss)).astype(float)
        den = np.where(u, 4*j, 4)
        signed = np.zeros_like(num)
        groups, means, raw = [], [], []
        for sign, sl in [(-1, slice(0, 60)), (1, slice(60, 150))]:
            def select(x):
                return x.reshape(size, 3, 150)[:, :, sl]
            y, n = select(num), select(den)
            N = n.sum(axis=-1, keepdims=True)
            require((N>0).all(), "Missing denominator")
            r = y.sum(axis=-1, keepdims=True)/N
            means.append(r.mean(axis=1).ravel())
            s = sign*(y-r*n)/(3*N)
            select(signed)[:] = s
            blocks = n.reshape(size, 3, -1, 10).sum(axis=3)
            require(((blocks>0).sum(axis=2)>=2).all(), "Sparse histories")
            groups.append((blocks>0).sum(axis=(1,2)))
            raw.append(np.square(s.reshape(size, -1, 10).sum(axis=2)).sum(axis=1))
        h = groups[0]+groups[1]
        pieces = np.column_stack(raw)*((h/(h-1))[:, None])
        hist.append(pieces)
        pair = jobs//2 + 15*np.arange(size)[:, None]
        def term(scores, counts):
            ng = (counts>0).sum(axis=1)
            require((ng>1).all(), "Insufficient terms")
            return (scores**2).sum(axis=1)*ng/(ng-1), ng
        def pool(x):
            return np.bincount(pair.ravel(), weights=x.ravel(), minlength=size*15).reshape(size,15)
        vp, gp = term(pool(signed), pool(den))
        vi, _ = term(signed.reshape(size, -1, 2).sum(axis=2), den.reshape(size,-1,2).sum(axis=2))
        vc = pieces.sum(axis=1)
        equal(np.column_stack([vp,vc,vi]),trials["terms"][:,j])
        equal(means[1]-means[0],trials["estimate"][:,j])
        df = np.minimum.reduce([gp,*groups])-1
        np.testing.assert_array_equal(df, trials["df"][:,j])
        variance = np.maximum.reduce([vp, vc, vp+vc-vi])
        equal(variance,trials["variance"][:,j])
        bound=stdtrit(df,.975)*np.sqrt(variance)
        equal(trials["estimate"][:,j,None]+bound[:,None]*[-1,1],trials["bounds"][:,j,:])
    return hist[0]


def summary(rows, split, spec):
    arr = lambda name: np.concatenate([r[name] for r in rows])
    bounds = arr("bounds")
    require(arr("available").all(), "Review missing interval")
    if spec["profile"] == "A":
        equal(bounds[:,0,:], bounds[:,1,:])
    pair, chat, joint = arr("terms")[:,0,:].T
    candidates = np.column_stack([pair,chat,pair+chat-joint])
    active = candidates == candidates.max(axis=1,keepdims=True)
    unique = active.sum(axis=1)==1
    counts = list(map(int,active[unique].sum(axis=0))) + [int((~unique).sum())]
    se = np.sqrt(arr("variance")[:,0])*100
    delta = arr("estimate")[:,0]*100
    lower, upper = bounds[:,0,:].T
    primary, all_items = bounds[:,:,0].T>0
    only = [int((primary & all_items).sum()),int((primary & ~all_items).sum()),
            int((~primary & all_items).sum()),int((~primary & ~all_items).sum())]
    raw = np.concatenate(split)
    equal(raw.sum(axis=1),chat)
    return dict(cell=spec["number"],n=len(delta),gap=float(delta.mean()),sd=float(delta.std(ddof=1)),
                mean_se=float(se.mean()),rms_se=float(np.sqrt((se*se).mean())),
                mean_width=float((upper-lower).mean()*100),
                covered=int(((lower<=spec["gap"]) & (upper>=spec["gap"])).sum()),
                lower_le_zero=int((lower<=0).sum()),positive_both_primary_only_scheduled_only_neither=only,
                active_pair_history_combined_tie=counts,
                history_padded_live_in_squared_points=(raw.mean(axis=0)*10000).tolist(),
                df={int(k):int(n) for k,n in Counter(arr("df")[:,0]).items()})


def inspect(directory, index_digest):
    obj = read(directory/"result.json", index_digest)
    manifest = read(directory/"design.json", obj["design_sha256"])
    require(manifest["attempt"] == obj["attempt"] == 1 and obj["complete"]
            and obj["studies"]==200000 and len(obj["cells"])==20 and obj["cost_usd"]==0,
            "Unexpected calibration scope")
    require(digest(directory/"frequencies.md")==obj["frequencies_sha256"],"Frequency record changed")
    grid = [(b,d,s,h) for b in (.10,.25) for d in (0.,.1)
            for s in (.4,.7,1.) for h in ("A","B") if not d or s<1]
    totals, failed = [], []
    for i, (spec, row) in enumerate(zip(grid,obj["cells"]),1):
        cell = row["cell"]
        require(cell["number"]==i and row["studies"]==10000
                and tuple(cell[k] for k in ("base","gap","spread","profile"))==spec, "Wrong cell")
        home=directory/f"cell-{i:02}"
        seal=read(home/"receipt.json",obj["receipts"][str(i)])
        require(seal["result"]==row and seal["first_seed"]==[20261229,1,1,i,1]
                and seal["last_seed"]==[20261229,1,1,i,10000],"Receipt mismatch")
        expected, rows, split, evidence = 1, [], [], []
        for first,size,before,after in seal["batches"]:
            require(first==expected and size==200, "Unexpected batch")
            reg = read(home/f"before-{first:05}.npz",before)
            trials = read(home/f"trials-{first:05}.npz",after)
            evidence.append(check(trials,reg,cell,first,size))
            split.append(verify_terms(reg,trials))
            rows.append({k:trials[k] for k in ("available","bounds","variance","df","terms","estimate")})
            expected += size
        require(expected==10001, "Missing rows")
        if not frequencies(row,evidence):
            failed.append(i)
        totals.append(summary(rows,split,cell))
    require(failed==[19,20] and not obj["passed"], "Original decision changed")
    return dict(failed=failed,results=totals)


if __name__=="__main__":
    print(json.dumps(inspect(Path(sys.argv[1]), sys.argv[2]),indent=2))
