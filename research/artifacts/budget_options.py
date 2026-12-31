"""Arithmetic scenarios only. Uses the repository's historical menu, never a provider.

From the root: PYTHONPATH=work/planning python3 -B research/artifacts/budget_options.py
All amounts are USD at the project planning assumptions. No change to an approved plan.
"""
import json
from math import isclose

import menu

OPTIONS = [(30,3,2), (30,4,3), (40,3,2), (50,3,2), (60,3,2), (30,6,4)]


def allocation(jobs, live, padded):
    if jobs < 30 or jobs % 10 or live < 1 or padded < 1:
        raise ValueError("require whole groups of ten and positive repeats")
    pairs=jobs//2
    chats=3*jobs*live//10
    blocks=3*jobs*padded//10
    donors=10*blocks
    available=6*jobs
    return dict(jobs=jobs,live=live,padded=padded,pairs=pairs,live_chats=chats,
                padded_blocks=blocks,df=min(pairs,chats,blocks)-1,
                lead_rows=10*(chats+blocks),new_jobs=jobs-10,
                new_owner_checks=2*(jobs-10),pasted_recipients=2*jobs,
                donors=donors,alone=available,extra_donors=max(0,donors-available),
                whole_groups_for_3_and_6=(jobs%6==0))


def prices(row, out, miss):
    models=menu.O
    def cost(group, **kw):
        return sum(menu.total(n,kw,out=out,miss=miss) for n in group)
    j,l,p = (row[k] for k in ("jobs","live","padded"))
    extra=row["extra_donors"]//3
    # Conditional on every alone run being a suitable donor. Price the deficit
    # as additional unscored complete runs using the same per-run overhead.
    tip=cost(models,alone=extra)
    alone=cost(models,alone=2*j)
    lead=cost(models,ten=j*l,pad=j*p)
    replay=menu.pasted(models,j,out=out,miss=miss)
    primary=alone+lead+replay+tip
    # Sensitivity if the revised set were used in all open-model follow-ups.
    # Three/six-job loads are linear equivalent costs for sets not divisible by six.
    no_short=2*sum(menu.bare(menu.PRICE[n],out,miss,ten=j,pad=j) for n in models[:2])
    reporting=cost(models,ten=2*j)+cost(models[:1],ten=j,pad=j)
    loads=cost(models,three=j,six=j)
    other=cost(models,nights=10)+menu.OUTSIDE
    later=primary+no_short+reporting+loads+other
    if (j,l,p)==OPTIONS[0] and not isclose(later,menu.study(out=out,miss=miss)[2],rel_tol=1e-12):
        raise ArithmeticError("The 30-job baseline differs from the original menu")
    return {k:round(v,2) for k,v in dict(alone=alone,lead=lead,pasted=replay,
                extra_donors=tip,original_04=primary,with_fee_04=primary*menu.FEE,
                original_04_to_08_and_outside=later,with_fee_later=later*menu.FEE).items()}


def table():
    results=[]
    for option in OPTIONS:
        row=allocation(*option)
        for label,out,miss in (("base",900,0),("stress",1250,.1)):
            row[label]=prices(row,out,miss)
        results.append(row)
    return results


if __name__=="__main__":
    print(json.dumps(table(),indent=2))
