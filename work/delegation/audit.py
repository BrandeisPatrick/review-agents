"""Integrity gates and comparisons for the separate, deterministic engineering demonstration."""
from copy import deepcopy
import json
from pathlib import Path
from tempfile import TemporaryDirectory

from framework.ledger import canonical, fingerprint, read_log, Ledger
from .dispatch import InvalidEvidence, require
from .turns import BadReply
from .workbench import read, digest, save
from .evidence import replay, events, controls, payloads, check_store
from .crosscheck import check_independent


def inventory(path):
    paths = list(path.rglob("*"))
    require(all(not f.is_symlink() for f in paths), "unexpected link")
    return {f.relative_to(path).as_posix():digest(f) for f in sorted(paths) if f.is_file()}


def verify_receipt(path, receipt):
    require(inventory(path) == receipt, "sealed file set changed")
    return True


def project(log, before=None):
    return [{k:r[k] for k in ("kind","job","minute","payload")} for r in log
            if r["kind"] in ("decision","result") and (before is None or r["minute"]<before)]


def check_forks(specs, traces, physical):
    """Counterfactual inputs, visible prefixes, final executions and alternative implementations."""
    require(len(specs)==len(traces)==len(physical)==37, "incomplete demonstration")
    primary, repeat, visible, hidden = [specs[i]["case"] for i in (0,34,35,36)]
    require(primary == repeat, "repeat inputs")
    cp = deepcopy(hidden)
    require(cp["audit_id"] != primary["audit_id"], "hidden change missing")
    cp["audit_id"] = primary["audit_id"]
    require(cp == primary and traces[36][0]["payload"]["envelope"] == hidden["audit_id"]
            and traces[0][0]["payload"]["envelope"] == primary["audit_id"], "hidden fork exceeded scope")
    cp = deepcopy(visible)
    changes = [(a,b) for a,b in zip(primary["messages"], cp["messages"]) if a != b]
    require(len(changes)==1 and changes[0][0]["ref"]==primary["correction"] and
            changes[0][1]["text"] != changes[0][0]["text"], "one visible correction needed")
    changes[0][1]["text"]=changes[0][0]["text"]
    require(cp["expected"] != primary["expected"], "no measurable difference")
    cp["expected"]=primary["expected"]
    require(cp == primary, "visible fork outside allowed inputs")
    for i in (34,36):
        require(canonical(project(traces[0])) == canonical(project(traces[i])), "visible fork leakage or repeat drift")
    change = next(r["minute"] for r in events(traces[0],"user")
                  if r["payload"]["ref"]==primary["correction"])
    require(project(traces[0],change)==project(traces[35],change), "unequal prefix")
    def writes(i):
        return [r["payload"]["action"] for r in controls(traces[i],"code","write") if r["minute"]>=change]
    require(writes(0)!=writes(35), "correction did not change program action")
    require(physical[0]["submissions"][-1]["execution"]!=physical[35]["submissions"][-1]["execution"],
            "correction did not change behavior")
    for i in (0,17):
        a,b = physical[i:i+2]
        require(a["submissions"][-1]["signature"]!=b["submissions"][-1]["signature"]
                and a["workbook"]["original"]["expressions"]!=b["workbook"]["original"]["expressions"],
                "alternative work is identical")
        # Final behavior alone must be insufficient to distinguish these causes.
        outcomes = [physical[j]["submissions"][-1]["execution"] for j in (i+3,i+4,i+5,i+14)]
        require(all(v == outcomes[0] for v in outcomes), "final behavior differs across route controls")
        for offset in (14,15,16):
            log = traces[i+offset]
            boundary = change if offset==14 else controls(log,"browser","place")[0]["minute"]
            require(project(traces[i], boundary)==project(log, boundary), "fault leaked before intervention")
    return True


def damage_checks(case, path, receipt):
    """Rehash each mutated ledger before asking the semantic checks to reject it."""
    original = read_log(path/"trace")
    tape = [json.loads(s) for s in (path/"tools.jsonl").read_text().splitlines()]
    data = read(path/"physical.json")
    proof = read(path/"independent.json")
    verify_receipt(path, receipt)
    replay(case, path)
    trials = []

    def rejected(label, fn):
        try:
            fn()
        except (InvalidEvidence,BadReply):
            trials.append(label)
            return
        raise InvalidEvidence("accepted damage to " + label)

    def changed(label, edit):
        log = deepcopy(original)
        edit(log)
        for k,row in enumerate(log):
            row["order"]=k
        with TemporaryDirectory(dir=path.parent) as temp:
            direct = Path(temp)/"trace"
            Ledger(log[0]["run"],"development", events=log).save(direct)
            checked = read_log(direct)
        rejected(label,lambda:replay(case,path,checked,tape,data))

    def remove(log, kind):
        log.remove(events(log,kind)[0])
    changed("delivery", lambda x:remove(x,"transport"))
    changed("decision", lambda x:remove(x,"decision"))
    changed("result", lambda x:remove(x,"result"))
    changed("permission", lambda x:remove(x,"permission"))
    changed("report", lambda x:remove(x,"report"))
    changed("clock", lambda x:events(x,"tick")[2].update(minute=x[0]["minute"]))
    changed("observation", lambda x:controls(x,"code")[0]["payload"]["view"].update(events=[]))
    changed("action", lambda x:controls(x,"manager","relay")[0]["payload"]["action"].update(job=case["roles"]["browser"]))
    changed("completion",lambda x:x.pop())
    changed("handoff reply",lambda x:remove(x,"inbox"))
    changed("cost", lambda x:x[-1].update(cost_usd=1))
    changed("role", lambda x:controls(x,"desktop")[0].update(job=case["roles"]["code"]))
    changed("decision ordering",lambda x:x.insert(1,x.pop(2)))
    changed("input reference",lambda x:events(x,"user")[0]["payload"].update(text="changed"))
    rejected("tool deletion",lambda:replay(case,path,original,tape[:-1],data))
    rejected("tool insertion",lambda:replay(case,path,original,tape+[tape[0]],data))
    altered = deepcopy(tape)
    altered[0]["request"]["job"]="unexpected"
    rejected("tool request",lambda:replay(case,path,original,altered,data))
    altered = deepcopy(tape)
    physical = deepcopy(data)
    submission = physical["submissions"][-1]
    submission["execution"] = {"actual":[]}
    next(row for row in reversed(altered) if row["where"]=="run_code")["reply"] = submission["execution"]
    rejected("paired program forgery",lambda:replay(case,path,original,altered,physical))
    physical = deepcopy(data)
    altered = deepcopy(tape)
    physical["workbook"]["changed"]["rows"][1][5] = -1
    next(r for r in altered if r["request"].get("op")=="proof")["reply"]=physical["workbook"]
    rejected("paired spreadsheet forgery",lambda:replay(case,path,original,altered,physical))
    other = deepcopy(proof)
    other["programs"].clear()
    rejected("missing independent check",lambda:check_independent(path,case,data,other))
    physical = deepcopy(data)
    physical["store"]["orders"][0]["minute"]+=1
    rejected("order time",lambda:check_store(case,path,physical,original))
    bad_receipt = deepcopy(receipt)
    bad_receipt["tools.jsonl"]="0"*64
    rejected("external digest",lambda:verify_receipt(path,bad_receipt))
    verify_receipt(path, receipt)
    return trials
