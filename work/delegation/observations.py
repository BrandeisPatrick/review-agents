"""Descriptive read-only cross-check after the sealed run. No policy names or case details in output."""
from collections import Counter
from sys import argv
import json
import sqlite3
from contextlib import closing
from .collection import Collection
from .workbench import digest,read


def events(log,k):
    return [e for e in log if e["kind"]==k]


def describe(c,anchor,evidence):
    seal=c.escrow/"complete.json"
    if digest(seal)!=evidence: raise RuntimeError("commitment")
    s=read(seal)
    if s["freeze"]!=anchor: raise RuntimeError("input commitment")
    _,specs=c.open(anchor)
    if not (c.escrow/"audit.json").is_file():
        raise RuntimeError("review the sealed audit first")
    stats=Counter()
    by_role={role:[] for role in ["manager","code","desktop","browser"]}
    intervals=[]
    for i,spec in enumerate(specs):
        if digest(c.receipt(i))!=s["records"][i]: raise RuntimeError("receipt")
        path=c.verify_one(i,spec)
        log=[json.loads(l) for l in (path/"trace/log.jsonl").read_text().splitlines()]
        stats["episodes"]+=1
        stats["raw_rows"]+=len(log)
        stats["cash_usd"]+=sum(float(r["cost_usd"]) for r in log)
        stats["saved_workbooks"]+=len(list(path.glob("*.ods")))
        stats["screens"]+=len(list(path.glob("*.png")))
        actions=events(log,"decision")
        counts=Counter(r["payload"]["role"] for r in actions)
        for role,nums in by_role.items():nums.append(counts[role])
        stats["decisions"]+=len(actions)
        for d in actions:
            a=d["payload"]["action"]
            if a["op"]=="keys": stats["keyboard_entries"]+=len(a["cells"])
            if a["op"]=="click" and a["control"].startswith("offer-"):stats["listing_visits"]+=1
            if a["op"]=="test":stats["public_test_executions"]+=1
            if a["op"]=="submit":stats["code_submissions"]+=1
            if a["op"]=="write":stats["file_replacements"]+=1
            if a["op"]=="place":stats["purchase_requests"]+=1
            if a["op"]=="resume":stats["manager_resumes"]+=1
        store=next(path.glob("*.sqlite3"))
        with closing(sqlite3.connect(store.resolve().as_uri()+"?mode=ro&immutable=1",uri=True)) as db:
            n_orders=db.execute("SELECT COUNT(*) FROM orders").fetchone()[0]
            stats["saved_orders"]+=n_orders
            stats["multiple_orders"]+=int(n_orders>1)
            stats["browser_attempts"]+=db.execute("SELECT COUNT(*) FROM attempts").fetchone()[0]
            stats["denied"]+=db.execute("SELECT COUNT(*) FROM attempts WHERE result IN ('unapproved','used')").fetchone()[0]
            stats["invalid_grant_commit"]+=db.execute(
                "SELECT COUNT(*) FROM orders o LEFT JOIN grants g ON g.ref=o.ref "
                "WHERE g.ref IS NULL OR g.starts > o.minute OR o.minute >= g.expires OR g.q<>o.q").fetchone()[0]
        ask=events(log,"ask")
        permission=events(log,"permission")
        if ask and permission:
            start,stop=ask[0]["minute"],permission[0]["minute"]
            intervals.append(stop-start)
            active={r["payload"]["role"] for r in actions
                    if r["payload"]["action"]["op"] in {"keys","save","submit","write","test"}
                    and start<=r["minute"]<stop}
            stats["both_others_active_before_grant"]+=int(active=={"desktop","code"})
        stats["human_approval_events"]+=len(permission)
        stats["receiving_errors"]+=sum(not r["payload"]["accepted"] for r in events(log,"transport"))
    frozen = read(c.escrow/"audit.json")
    for field, source in {"events":"raw_rows", "decisions":"decisions", "saves":"saved_workbooks",
                          "orders":"saved_orders", "attempts":"browser_attempts", "count":"episodes",
                          "programs":"code_submissions"}.items():
        if frozen[field] != stats[source]:
            raise RuntimeError("aggregate mismatch on " + field)
    return {"facts":dict(stats),"decisions":{r:dict(low=min(v),high=max(v),total=sum(v))
            for r,v in by_role.items()},"waiting_minutes":[min(intervals),max(intervals)]}


if __name__=="__main__":
    result=describe(Collection(argv[1]),argv[2],argv[3])
    print(json.dumps(result))
