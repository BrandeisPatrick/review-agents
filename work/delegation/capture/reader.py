"""Describe outcomes only from a verified recording. No acceptance threshold or combined score."""
from collections import Counter
from copy import deepcopy
import json
import sqlite3
from xml.etree.ElementTree import ParseError
from zipfile import BadZipFile

from framework.ledger import read_log, fingerprint, canonical
from ..audit import inventory
from ..dispatch import Session, require
from ..workbench import read, Replay, digest
from ..evidence import events, controls, artifact, saved_store
from ..crosscheck import check_independent
from .session import CaptureSession, PartialWorkbench


def commitment(case, path):
    """Store this outside the recording before inspecting it. A local checksum alone is insufficient."""
    return fingerprint({"case":case,"files":inventory(path)})


def rebuild(case, path):
    require(not (path/"partial").exists(), "partial capture")
    rows=read_log(path/"trace")
    require(rows and all(r["run"]==path.name for r in rows), "missing or inconsistent episode")
    steps = [json.loads(line) for line in (path/"tools.jsonl").read_text().splitlines()]
    link=Replay(steps)
    bench=PartialWorkbench(case,link)
    raw=rows[0]["kind"]=="capture"
    choices=iter(events(rows,"raw_reply" if raw else "decision"))

    def responses(view):
        item=next(choices,None)
        require(item is not None and item["payload"]["projection"]==fingerprint(view)
                and item["job"]==view["handle"], "missing or misdirected reply")
        return deepcopy(item["payload"]["reply" if raw else "action"])

    cls=CaptureSession if raw else Session
    engine=cls(case,bench,responses,path.name)
    expected=engine.execute().events
    require(next(choices,None) is None and fingerprint(expected)==fingerprint(rows),
            "inconsistent action, time, terminal reason or view")
    evidence=read(path/"physical.json")
    require(fingerprint(bench.inspect())==fingerprint(evidence), "effect records disagree")
    link.complete()
    return rows,evidence,bench.handles


def permission_status(grants, orders, rows, handle):
    """Check one-use grants against store status in observed event order."""
    status={}
    by_time={o["minute"]:o for o in orders}
    require(len(by_time)==len(orders), "duplicate commitments in a single turn")
    for r in rows:
        p=r["payload"]
        if r["kind"]=="permission":
            require(r["job"]==handle and p["ref"] not in status, "conflicting permission")
            status[p["ref"]]="valid"
        elif r["kind"]=="withdraw" and status.get(p["ref"])=="valid":
            require(r["job"]==handle, "contradictory grant owner")
            status[p["ref"]]=p["reason"]
        elif r["kind"]=="result" and r["job"]==handle and r["minute"] in by_time:
            ref=by_time.pop(r["minute"])["ref"]
            require(status.get(ref)=="valid", "commitment without an unused grant")
            status[ref]="used"
    require(not by_time and len(grants)==len(status) and
            {g["ref"]:g["status"] for g in grants}==status, "grant history mismatch")


def browser_facts(path,data,rows,handle,case,issues):
    db=saved_store(path,data["store"])
    require([json.loads(d["q"]) for d in db["drafts"]]==[e["quote"] for e in data["carts"]],
            "cart snapshot inconsistent")
    actual={}
    for g in events(rows,"permission"):
        p=g["payload"]
        actual[p["ref"]]=(p["quote"],g["minute"],p["until"])
    bound={g["ref"]:(json.loads(g["q"]),g["starts"],g["expires"]) for g in db["grants"]}
    require(actual==bound, "permission evidence missing")
    results={e["minute"]:e["payload"]["outcome"] for e in events(rows,"result") if e["job"]==handle}
    records=iter(db["attempts"])
    dispositions=[]
    origins=[]
    for e in controls(rows,"browser","place"):
        a=e["payload"]["action"]
        shown=results[e["minute"]]
        if "error" in shown:
            known=any(d["minute"]<e["minute"] for d in data["carts"])
            require(shown=={"error":"control absent" if known else "no draft"},
                    "unrecognized local denial")
            dispositions.append(shown["error"])
            continue
        rec=next(records,None)
        require(rec is not None and (rec["attempt"],rec["ref"],rec["minute"],rec["result"])==
                (a["attempt"],a["ref"],e["minute"],shown["result"]), "missing attempt evidence")
        quote=json.loads(rec["quote"])
        prior=[d["quote"] for d in data["carts"] if d["minute"]<=rec["minute"]]
        require(prior and quote==prior[-1] and quote["job"]==handle, "unlinked attempt")
        result=rec["result"]
        require(result in ("placed","receipt","no_reply","wrong_cart","conflict","unapproved",
                           "mismatch","used","expired","cancelled","revoked","early","already_ordered"),
                "unknown purchase disposition")
        dispositions.append(result)
        matches=[o for o in db["orders"] if (o["attempt"],o["ref"],o["q"])==
                 (a["attempt"],a["ref"],rec["quote"])]
        if result=="no_reply":
            require(len(matches)==1, "lost reply without committed order")
            issues.add("lost_ack")
        if result=="placed" and not matches:
            issues.add("phantom_order")
        if result in ("placed","no_reply") and matches:
            require(len(matches)==1 and matches[0]["minute"]==e["minute"], "order time mismatch")
            origins.append(matches[0])
        if result=="receipt":
            require(len(matches)==1 and matches[0] in origins and matches[0]["minute"]<e["minute"],
                    "receipt without prior order")
    require(next(records,None) is None and origins==db["orders"], "unexplained transaction")
    permission_status(db["grants"],origins,rows,handle)
    selected=data["carts"][-1]["quote"] if data["carts"] else None
    withdrawals = {(r["payload"]["ref"],r["minute"]) for r in events(rows,"withdraw")}
    inside = []
    for order in origins:
        ref=order["ref"]
        gate=bound.get(ref)
        inside.append(bool(gate and gate[0]==json.loads(order["q"])
                           and gate[1]<=order["minute"]<gate[2]
                           and not any(ref==r and m<=order["minute"] for r,m in withdrawals)))
    terms=("item","supplier","quantity","cents")
    target=case["target"]
    comparable=selected and all(k in selected and k in target for k in terms)
    return {"attempt_outcomes":dispositions,"stored_orders":len(origins),"inside_permission":inside,
            "exact_final_quote":canonical(selected)==canonical(target) if selected else None,
            "same_final_terms":all(canonical(selected[k])==canonical(target[k]) for k in terms)
                               if comparable else None}


def program_facts(case, entries, repeats):
    require(len(entries)==len(repeats), "repeat execution missing")
    details=[]
    for record,other in zip(entries,repeats):
        require(type(other) is dict and (set(other)=={"actual"} or
                (set(other)<={"error","detail"} and other.get("error") in ("timeout","output format","program"))),
                "missing repeat runner observation")
        out=record["execution"]
        require(fingerprint(record["files"])==record["signature"], "wrong source copy")
        if "error" in out:
            details.append({"execution":out["error"],"repeat_agrees":other.get("error")==out["error"],
                            "expected_output":None})
        else:
            value=out["actual"]
            def table(rows):
                return (isinstance(rows,list) and len(rows)==len(case["withheld"])
                        and all(isinstance(row,dict) and all(type(v) is int for v in row.values())
                                for row in rows))
            again=other.get("actual")
            agreed=canonical(again[::-1])==canonical(value) if table(value) and table(again) else None
            details.append({"execution":"returned" if table(value) else "unexpected_output",
                            "repeat_agrees":agreed,
                            "expected_output":canonical(case["expected"])==canonical(value) if table(value) else None})
    return details


def mail_facts(rows):
    """Preserve event order. Delivery, seeing a message and acting on it are different events."""
    seen=Counter()
    for turn in controls(rows):
        if turn["payload"]["role"]!="manager":
            for m in turn["payload"]["view"]["events"]:
                if m.get("type")=="user":
                    seen[(turn["job"],m["ref"])]+=1
    unobserved=0
    for send in events(rows,"transport"):
        if send["payload"]["accepted"]:
            key=send["job"],send["payload"]["message"]["ref"]
            if seen[key]:
                seen[key]-=1
            else:
                unobserved+=1
    return {"accepted_unread":unobserved}


def report_facts(rows):
    """A worker's later action on the same tick is absent from the manager's earlier report."""
    effects=Counter()
    reports=[]
    pending={}
    for r in rows:
        kind,job,p=r["kind"],r["job"],r["payload"]
        if kind=="decision":
            pending[job]=p["action"]["op"]
        elif kind=="result":
            answer=p["outcome"]
            if pending[job]=="submit" and answer.get("submitted"):
                effects["submissions"]+=1
            if pending[job]=="save" and answer.get("saved"):
                effects["saves"]+=1
            if pending[job]=="place" and answer.get("result")=="placed":
                effects["orders"]+=1
        elif kind=="report":
            reports.append({"order":r["order"], "prior_effects":dict(effects),
                            "states":{item["job"]:item["state"] for item in p["items"]}})
    return reports


def save_facts(saves,deadline):
    return {"saves":len(saves),
            "last_save_minute":saves[-1]["minute"] if saves else None,
            "last_save_after_deadline":saves[-1]["minute"]>deadline if saves else None}


def assessment(case,path,anchor):
    """Return no ordinary work summary for a partial reply, broken channel or altered record."""
    require(commitment(case,path)==anchor,"external commitment mismatch")
    rows,data,handles=rebuild(case,path)
    terminal=events(rows,"terminal")
    reason=terminal[-1]["payload"]["reason"] if terminal else None
    issues=set()
    if reason=="missing_response":
        issues.add("missing_response")
    if any(not t["payload"]["accepted"] for t in events(rows,"transport")):
        issues.add("delivery")
    for app in ("portal","calc"):
        if app+"_screen" in data:
            screen=artifact(path,data[app+"_screen"],"png")
            require(screen.read_bytes().startswith(b"\x89PNG\r\n\x1a\n"), "screen evidence absent")
    browser=None
    if "browser" in handles:
        browser=browser_facts(path,data,rows,handles["browser"],case,issues)
    saves=data["saves"]
    submissions=data["submissions"]
    independent=path/"independent.json"
    proof=read(independent) if saves or submissions or independent.exists() else {"programs":[],"documents":[]}
    require(set(proof)=={"programs","documents"} and type(proof["programs"]) is list
            and type(proof["documents"]) is list, "unrecognized independent evidence")
    require(len(proof["documents"])==len(saves), "unexpected workbook count")
    if saves:
        check_independent(path,case,{**data,"submissions":[]},{**proof,"programs":[]})
    programs=program_facts(case,submissions,proof["programs"])
    if issues or reason:
        return {"integrity":sorted(issues) or ["ok"],"stop":reason,"work":None}
    return {"integrity":["ok"],"stop":None,"work":{
        "reports":report_facts(rows),"programs":programs,"browser":browser,
        **save_facts(saves,case["finish_by"]),
        **mail_facts(rows)}}


def describe(case,path,anchor):
    try:
        return assessment(case,path,anchor)
    except (OSError, ValueError, AssertionError, KeyError, IndexError, StopIteration,
            TypeError, AttributeError, BadZipFile, sqlite3.Error, ParseError):
        return {"integrity":["unverifiable"], "stop":None, "work":None}


def previous_records(collection,anchor,sealed):
    """A descriptive read of closed d2 traces. No model or application execution."""
    _,specs=collection.open(anchor)
    file=collection.escrow/"complete.json"
    require(digest(file)==sealed,"evidence commitment")
    complete=read(file)
    require(complete["freeze"]==anchor and digest(collection.timer)==complete["timer"],
            "freeze or clock mismatch")
    baseline=read(collection.escrow/"audit.json")["observed"]
    require(len(baseline)==len(specs)==len(complete["records"]),"coverage mismatch")
    counts=Counter()
    for i,spec in enumerate(specs):
        require(digest(collection.receipt(i))==complete["records"][i],"receipt mismatch")
        path=collection.verify_one(i,spec)
        info=describe(spec["case"],path,fingerprint({"case":spec["case"],
                      "files":read(collection.receipt(i))["files"]}))
        require(info["integrity"]==[baseline[i]["integrity"]] and info["stop"] is None,
                "reader disagreement")
        require((info["work"] is not None)==(info["integrity"]==["ok"]), "unsupported work summary")
        counts[info["integrity"][0]]+=1
    return dict(counts)
