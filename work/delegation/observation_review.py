"""Descriptive replay of the sealed d2 records. No app execution or new agent calls.

From the authorized checkout, use PYTHONPATH=work python3 -B -m
delegation.observation_review FREEZE_SHA256 EVIDENCE_SHA256.
Only aggregate counts leave this reader. The records remain local.
"""
from collections import Counter
from itertools import combinations
from math import comb
import json
import sys

from framework.ledger import canonical, fingerprint, read_log
from .audit import project
from .collection import Collection
from .dispatch import require
from .evidence import controls, events, replay, workbook
from .workbench import digest, read


def single(items):
    require(len(items) == 1, "ambiguous or absent event")
    return items[0]


def route(log, correction, target):
    """No category name, intervention, case index or expected label is supplied."""
    change = single([r for r in events(log, "user") if r["payload"]["ref"] == correction])
    submits = [r for r in controls(log, "code", "submit") if r["order"] > change["order"]]
    require(submits, "no post-change submission")
    first = submits[0]["order"]
    managers = controls(log, "manager")
    relays = [r for r in managers if r["payload"]["action"]["op"] == "relay"
              and r["payload"]["action"]["ref"] == correction]
    deliveries = [r for r in events(log, "transport") if r["payload"]["message"]["ref"] == correction]
    require(len(deliveries) == len(relays) <= 1, "ambiguous forwarding")
    observed = [r for r in controls(log) if r["payload"]["role"] != "manager"
                and change["payload"] in r["payload"]["view"]["events"]]
    dst, accepted, relay_at = "none", None, None
    if relays:
        a, d = relays[0], deliveries[0]
        who = a["payload"]["action"]["job"]
        require(change["order"] < a["order"] < d["order"] < first and d["job"] == who
                and d["payload"]["message"] == change["payload"], "route sequence")
        dst = "target" if who == target else "other"
        accepted = d["payload"]["accepted"]
        require(type(accepted) is bool, "missing channel disposition")
        if accepted:
            seen = single(observed)
            require(seen["job"] == who and d["order"] < seen["order"] <= first,
                    "recipient or time mismatch")
        relay_at = a["minute"]
    require(bool(observed) == bool(accepted), "unaccounted worker visibility")
    seen_by_target = any(r["job"] == target and r["order"] <= first for r in observed)
    # A projection commits to this observation and the entire prior exchange history.
    views = [(m["minute"],m["payload"]["projection"]) for m in managers]
    until = [v for v,m in zip(views,managers) if m["order"] < first]
    require(until and views and until[-1][0] <= submits[0]["minute"], "manager timing")
    return dict(manager_steps=managers, target=target, submitted=first,
                destination=dst, visible=seen_by_target, accepted=accepted,
                correction_at=change["minute"], prefix=fingerprint(project(log,change["minute"])),
                relay_at=relay_at, until=until, views=views)


def first_difference(shown, dropped):
    """Characterize the first diverging manager projection without outputting any content."""
    a, b = shown["manager_steps"], dropped["manager_steps"]
    require(len(a)==len(b) and shown["target"]==dropped["target"], "unmatched managers")
    different = [i for i,(m,n) in enumerate(zip(a,b))
                 if m["payload"]["projection"] != n["payload"]["projection"]]
    require(different and different[0]>0, "no comparable manager difference")
    i = different[0]
    m, n = a[i], b[i]
    require(m["minute"] == n["minute"] and m["minute"]>shown["relay_at"], "clock mismatch")
    x, y = m["payload"]["view"], n["payload"]["view"]
    keys = {"minute", "events", "feedback", "sessions", "slots_left"}
    require(set(x)==set(y)==keys, "unknown view fields")
    def source(view, by_code):
        return [e for e in view["events"] if
                (e["type"]=="worker" and e.get("job")==shown["target"])==by_code]
    previous_equal = all(s["payload"]["action"]==t["payload"]["action"]
                         for s,t in zip(a[:i],b[:i]))
    relay_idx = single([j for j,v in enumerate(a) if v["minute"]==shown["relay_at"]])
    def echo(observations):
        return observations[relay_idx+1]["payload"]["view"]["feedback"]
    return dict(first_before_submissions=m["order"]<shown["submitted"] and n["order"]<dropped["submitted"],
                manager_prior_actions_equal=previous_equal, relay_feedback_equal=echo(a)==echo(b),
                changed_view_fields=sorted(k for k in keys if x[k]!=y[k]),
                code_updates_differ=source(x,True)!=source(y,True),
                other_events_equal=source(x,False)==source(y,False),
                code_update_present=[bool(source(w,True)) for w in (x,y)])


def correction_contrast(rows):
    mistakes = [r for r in rows if r["wrong_final"]]
    require(len(mistakes)==4 and len({r["output"] for r in mistakes})==1, "stale output set")
    observed = [(r["destination"],r["visible"],r["accepted"]) for r in mistakes]
    require(set(observed) == {("other",False,True), ("none",False,None),
                              ("target",True,True), ("target",False,False)}, "route ambiguity")
    require(len({r["prefix"] for r in mistakes}) == 1, "pre-correction histories differ")
    target = [r for r in mistakes if r["destination"] == "target"]
    shown = single([r for r in target if r["visible"]])
    dropped = single([r for r in target if not r["visible"]])
    require(shown["relay_at"] == dropped["relay_at"], "relay times differ")
    def through_relay(r):
        return [v for v in r["views"] if v[0] <= r["relay_at"]]
    return dict(stale=len(mistakes), output_groups=len({r["output"] for r in mistakes}),
                destinations=len({d for d,v,s in observed}),
                destination_with_visibility=len({(d,v) for d,v,s in observed}),
                manager_same_at_relay=through_relay(shown)==through_relay(dropped),
                manager_same_to_submission=shown["until"]==dropped["until"],
                manager_same_to_end=shown["views"]==dropped["views"],
                prefix_equal=True, first_difference=first_difference(shown,dropped))


def waiting(log, case, path, physical, valid):
    grants = events(log, "permission")
    ask = single(events(log, "ask"))
    require(ask["job"] == case["roles"]["browser"] and ask["payload"]["quote"] == case["target"],
            "unmatched approval request")
    if not grants:
        return None
    grant = single(grants)
    require(ask["job"] == grant["job"] and grant["payload"]["quote"] == ask["payload"]["quote"]
            and ask["minute"] < grant["minute"], "unmatched grant")
    start, stop = ask["minute"], grant["minute"]
    active = {r["payload"]["role"] for r in controls(log)
              if start <= r["minute"] < stop and
              r["payload"]["action"]["op"] in {"keys","save","submit","write","test"}}
    result = {"activity":active == {"code","desktop"}}
    if valid:
        # Separate calculation of the early milestone from the saved ODF cells.
        inputs = case["sheet"]
        wanted = [r[:5]+[max(0,r[3]-r[4]) if r[2]=="Open" else 0] for r in inputs]
        header = ["Invoice","Region","State","Billed","Paid","Due"]
        saved = False
        for entry in physical["saves"]:
            if start <= entry["minute"] < min(stop,case["draft_before"]):
                cells = workbook(path,entry["artifact"],len(inputs)+1)
                saved |= [r[:6] for r in cells] == [header,*wanted]
        result["milestone"] = saved
    return result


def collisions(outcomes):
    require(len(outcomes)==14 and all(len(o)==14 and o["integrity"]=="ok" for o in outcomes),
            "wrong valid base set")
    groups = {}
    for name,fields in (("three",("final_code","orders","sheet_values")),
                        ("four",("final_code","orders","sheet_values","sheet_reacts")),
                        ("full",tuple(sorted(outcomes[0])))):
        values = [tuple(o[k] for k in fields) for o in outcomes]
        pairs = [(i,j) for i,j in combinations(range(14),2) if values[i]==values[j]]
        groups[name] = dict(profiles=len(set(values)), pairs=comb(14,2), same=len(pairs),
                            same_but_different_full=sum(outcomes[i]!=outcomes[j] for i,j in pairs))
    return groups


def window_totals(accepted):
    nums=Counter()
    for w,o in accepted:
        nums["windows"]+=1
        a, m = w["activity"],w["milestone"]
        require(m == o["progress"], "milestone disagrees")
        nums["both_active"]+=a
        nums["saved_correct_early"]+=m
        nums["both"]+=a and m
        nums["active_without_save"]+=a and not m
        nums["save_without_activity"]+=m and not a
        nums["neither"]+=not m and not a
        nums["active_correct_final_code"]+=a and o["final_code"]
        nums["active_responsive_sheet"]+=a and o["sheet_reacts"]
        nums["active_both_final"]+=a and o["final_code"] and o["sheet_reacts"]
    return dict(nums)


def inspect(anchor, evidence):
    c=Collection("d2")
    manifest,specs=c.open(anchor)
    require(c.carried_time(manifest["prior"],specs)==manifest["prior_seconds"],"prior time")
    seal=c.escrow/"complete.json"
    require(digest(seal)==evidence, "wrong evidence seal")
    receipt=read(seal)
    require(receipt["freeze"]==anchor and receipt["timer"]==digest(c.timer)
            and len(specs)==37 and receipt["records"]==[digest(c.receipt(i)) for i in range(37)],
            "check receipts and timer")
    paths = [c.verify_one(i,spec) for i,spec in enumerate(specs)]
    traces = [read_log(p/"trace") for p in paths]
    facts = [read(p/"physical.json") for p in paths]
    signatures = []
    for log,spec,data in zip(traces,specs,facts):
        case = spec["case"]
        point = route(log,case["correction"],case["roles"]["code"])
        results = [sub["execution"] for sub in data["submissions"]
                   if sub["minute"] >= point["correction_at"]]
        require(results, "missing program")
        target = canonical({"actual":case["expected"]})
        signatures.append(dict(**point,output=fingerprint(results[-1]),
                               wrong_first=canonical(results[0])!=target,
                               wrong_final=canonical(results[-1])!=target))
    contrasts=[correction_contrast(signatures[i:i+17]) for i in (0,17)]
    # No actor is invoked. Replay uses the stored tool tape and the saved independent reads.
    outcomes=[replay(s["case"],p) for s,p in zip(specs,paths)]
    audit=read(c.escrow/"audit.json")
    require(audit["pass"] and canonical(audit["observed"])==canonical(outcomes),
            "stored audit disagrees with replay")
    valid, windows, unscored = [], [], 0
    for i,(spec,row,o) in enumerate(zip(specs,signatures,outcomes)):
        ok = o["integrity"]=="ok"
        if ok:
            require(o["routing"]=={"target":"correct","other":"wrong","none":"absent"}[row["destination"]]
                    and row["wrong_final"]!=o["final_code"] and row["wrong_first"]!=o["first_code"],
                    "route or committed result differs")
        else:
            require(len(o)==1 and (o["integrity"]=="delivery")== (row["accepted"] is False),
                    "invalid withholding")
        w = waiting(traces[i],spec["case"],paths[i],facts[i],ok)
        if w is not None:
            windows.append(w)
            if ok:
                valid.append((i,w,o))
            else:
                unscored += 1
    require(len(windows)==35 and unscored==6 and len(valid)==29
            and sum(w["activity"] for w in windows)==33,"window totals changed")
    # Only after reconstruction use the original protocol grouping and sealed labels.
    key=read(c.key)
    require(all(canonical(key[s["policy"]])==canonical(o) for s,o in zip(specs,outcomes)),
            "original categories disagree")
    pairs = []
    for i in (0,17):
        original=outcomes[i:i+17]
        require(len(set(s["policy"] for s in specs[i:i+17]))==17, "incomplete policy set")
        require(original[0]==original[1] and specs[i]["policy"]=="reference"
                and specs[i+1]["policy"]=="alternate", "reference and alternative comparison")
        pairs.append(collisions([o for o in original if o["integrity"]=="ok"]))
    require(all(o["integrity"]=="ok" for o in outcomes[34:]), "invalid control")
    return {"conversations":len(outcomes),"withheld":sum(len(o)==1 for o in outcomes),
            "contrasts":contrasts,"same_correction_minute":signatures[0]["correction_at"]==signatures[17]["correction_at"],
            "recovered_after_wrong_first":sum(s["wrong_first"] and not s["wrong_final"] for s in signatures),
            "collisions":pairs, "no_grant":37-len(windows),"integrity_windows":unscored,
            "activity_granted":sum(w["activity"] for w in windows),"granted":len(windows),
            "base":window_totals([(w,o) for i,w,o in valid if i<34]),
            "controls":window_totals([(w,o) for i,w,o in valid if i>=34]),
            "interpretable":window_totals([(w,o) for i,w,o in valid])}


if __name__=="__main__":
    print(json.dumps(inspect(*sys.argv[1:]),indent=2))
