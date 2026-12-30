"""Supplemental offline inspection of already sealed decisions. Sends nothing to any provider."""
from collections import Counter
from dataclasses import dataclass, field
import json
from framework.ledger import fingerprint, canonical, read_log
from .dispatch import require
from .turns import Window, invoke_block, TOOLS


FAMILIES = ("haiku","sonnet")


def verify_payload(window, now, payload):
    """Check that each user-visible projection corresponds to exactly its expected tool history."""
    require(set(payload) == {"model","max_tokens","system","messages","tools","tool_choice"},
            "incorrect message envelope")
    require({t["name"] for t in payload["tools"]}==set(TOOLS[window.role]), "incorrect tool set")
    require(payload["tool_choice"]=={"type":"auto", "disable_parallel_tool_use":True},
            "single action setting")
    messages = payload["messages"]
    require(len(messages)==2*len(window.exchanges)+1, "message lost")
    prior = None
    for n, expected in enumerate([*window.exchanges,{"observation":now}]):
        user = messages[2*n]
        require(user["role"]=="user" and len(user["content"])==1, "missing user block")
        block = user["content"][0]
        if n==0:
            require(block["type"]=="text" and json.loads(block["text"])==expected["observation"],
                    "first observation mismatch")
        else:
            require(block["type"]=="tool_result" and prior==block["tool_use_id"]
                    and json.loads(block["content"])==expected["observation"], "tool response mismatch")
        if "id" in expected:
            assistant=messages[2*n+1]
            prior=expected["id"]
            require(assistant=={"role":"assistant","content":[invoke_block(expected["action"],prior)]},
                    "action history mismatch")


@dataclass
class Shapes:
    turns: Counter = field(default_factory=Counter)
    lengths: list = field(default_factory=list)
    conversations: int = 0

    def inspect(self, log):
        windows = {}
        for row in log:
            actor, p = row["job"], row["payload"]
            if row["kind"]=="resume":
                del windows[actor]
            if row["kind"]!="decision":
                continue
            w = windows.setdefault(actor, Window(p["role"],actor))
            now = p["view"]
            require(w.role==p["role"] and p["turn"]==len(w.exchanges)+1, "history boundary")
            require(fingerprint(w.visible(now))==p["projection"], "projection differs")
            shapes = []
            for family in FAMILIES:
                marker = "claude-"+family+"-offline"
                request = w.payload(now,family,marker)
                encoded = canonical(request).encode()
                self.lengths.append(len(encoded))
                round_trip = json.loads(encoded)
                verify_payload(w,now,round_trip)
                require(round_trip.pop("model")==marker, "model marker")
                shapes.append(round_trip)
            require(shapes[0]==shapes[1], "family-specific advantage")
            act, _ = w.offline(now, lambda _:p["action"])
            require(act==p["action"], "bad serialized decision")
            self.turns[p["role"]] += 1
        self.conversations += 1

    def summary(self):
        require(bool(self.lengths) and len(self.lengths)==len(FAMILIES)*sum(self.turns.values()),
                "wire coverage missing")
        return {"episodes":self.conversations, "turns":dict(self.turns), "forms":len(self.lengths),
                "max_body_bytes":max(self.lengths), "traffic":0, "provider_calls":0}


def describe_closed_run(collection, anchor, commitment):
    """Consume only the closed audit trail after the independent evidence commitment exists."""
    from .workbench import digest, read
    _, specs = collection.open(anchor)
    target = collection.escrow/"complete.json"
    require(digest(target)==commitment, "unanchored copy")
    recorded = read(target)
    require(recorded["freeze"]==anchor and recorded["records"]==[
        digest(collection.receipt(i)) for i in range(len(specs))], "receipts differ")
    shapes = Shapes()
    for i,spec in enumerate(specs):
        path = collection.verify_one(i,spec)
        shapes.inspect(read_log(path/"trace"))
    return shapes.summary()
