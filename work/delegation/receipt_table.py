"""Descriptive purchase reconciliation for the paper. Read sealed records only."""
from collections import Counter
import json
from sys import argv

from framework.ledger import read_log
from .collection import Collection
from .dispatch import require
from .evidence import controls, events, saved_store
from .workbench import digest, read


def table(collection, anchor, evidence):
    seal = collection.escrow / "complete.json"
    require(digest(seal) == evidence, "wrong evidence receipt")
    receipt = read(seal)
    _, specs = collection.open(anchor)
    require(receipt["freeze"] == anchor and len(receipt["records"]) == len(specs)
            and digest(collection.timer) == receipt["timer"], "wrong collection")
    audited = read(collection.escrow / "audit.json")
    require(audited["pass"] and len(specs) == audited["count"], "prior audit required")
    result = Counter()
    for index, spec in enumerate(specs):
        require(digest(collection.receipt(index)) == receipt["records"][index], "wrong record")
        path = collection.verify_one(index, spec)
        store = saved_store(path, read(path / "physical.json")["store"])
        trace = read_log(path / "trace")
        acts = controls(trace, "browser", "place")
        replies = {(r["job"], r["minute"]): r["payload"]["outcome"] for r in events(trace, "result")}
        require(len(acts) == len(store["attempts"]), "unmatched attempt")
        orders = list(store["orders"])
        for act, request in zip(acts, store["attempts"]):
            action = act["payload"]["action"]
            reply = replies[act["job"], act["minute"]]
            outcome = reply["result"]
            require((action["attempt"], action["ref"], act["minute"], outcome) ==
                    tuple(request[k] for k in ("attempt", "ref", "minute", "result")),
                    "action, storefront reply and attempt ledger disagree")
            # A later receipt reuses the request identifier. Only the original
            # time can account for a new write, and each row is consumed once.
            new_order = next((o for o in orders if o["attempt"] == request["attempt"]
                              and o["minute"] == request["minute"] and o["ref"] == request["ref"]
                              and o["q"] == request["quote"]), None)
            if new_order is not None:
                orders.remove(new_order)
            label = {"placed": "confirmed", "receipt": "prior_receipt",
                     "no_reply": "no_reply", "unapproved": "denied", "used": "denied"}[outcome]
            result[label, new_order is not None] += 1
        require(not orders, "unexplained transaction")
    require(sum(result.values()) == audited["attempts"]
            and sum(v for (_, written), v in result.items() if written) == audited["orders"],
            "difference from frozen totals")
    return {label: {"new_order": result[label, True], "no_new_order": result[label, False]}
            for label in ("confirmed", "no_reply", "prior_receipt", "denied")}


if __name__ == "__main__":
    version, freeze, evidence = argv[1:]
    print(json.dumps(table(Collection(version), freeze, evidence), indent=2))
