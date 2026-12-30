"""Tick-based manager, independent workspaces and tool records. No scenario logic in policies."""
from copy import deepcopy
from dataclasses import dataclass, field
from typing import Any

from framework.clock import Clock
from framework.ledger import Ledger, fingerprint
from .turns import Window


ROLES = ("code", "browser", "desktop")
MANAGER = "manager"
TICKS, START, STEP = 36, 540, 10
LIMIT, SLOTS = 60, 5


class InvalidEvidence(ValueError):
    pass


def require(ok, why):
    if not ok:
        raise InvalidEvidence(why)


@dataclass
class Budget:
    jobs: int
    live: set = field(default_factory=set)
    turns: int = 0

    def take(self):
        if self.turns >= LIMIT * self.jobs:
            raise InvalidEvidence("shared decision allowance exhausted")
        self.turns += 1

    def acquire(self, handle):
        if len(self.live) >= SLOTS or handle in self.live:
            return False
        self.live.add(handle)
        return True

    def release(self, handle):
        self.live.remove(handle)


@dataclass
class Desk:
    handle: str
    role: str
    state: str = "live"
    mail: list = field(default_factory=list)
    result: dict = field(default_factory=dict)
    note: str = ""
    superseded: set = field(default_factory=set)
    quote: dict | None = None
    proposed: dict | None = None

    def __post_init__(self):
        self.window = Window(self.role, self.handle)


class Session:
    def __init__(self, case, world, policy, run):
        self.spec = case
        self.clock = Clock(START)
        self.log = Ledger(run, "development", benchmark="delegation")
        self.world = world
        self.policy = policy
        self.manager = Desk(MANAGER, MANAGER)
        self.jobs = {}
        self.references = {}
        self.opened = set()
        self.asked = {}
        self.budget = Budget(len(case["handles"]))
        require(len(set(case["handles"])) == len(case["handles"]) and
                MANAGER not in case["handles"], "ambiguous session IDs")
        for t in range(TICKS):
            self.clock.put(START + STEP*t, "tick", MANAGER)
        for item in case["messages"]:
            self.clock.put(START + STEP*item["tick"], "person", MANAGER, event=item)
        self.t = -1

    def record(self, kind, job=MANAGER, **data):
        return self.log.record(kind, job, self.clock.now, **deepcopy(data))

    def observe(self, desk):
        obs = {"minute": self.clock.now, "events": desk.mail, "feedback": desk.result}
        if desk is self.manager:
            obs["sessions"] = [{"handle": j.handle, "role": j.role, "state": j.state}
                               for j in self.jobs.values()]
            obs["slots_left"] = SLOTS - len(self.budget.live)
        desk.mail, desk.result = [], {}
        return obs

    def deliver(self, desk, message):
        if message["ref"] in desk.superseded:
            return {"error": "an explicit correction superseded that message"}
        if desk.state == "finished":
            if not self.budget.acquire(desk.handle):
                return {"error": "slots full"}
            desk.state = "live"
        sent = self.world.transmit(desk.handle, message)
        if sent:
            desk.mail.append(deepcopy(message))
            if "replaces" in message:
                desk.superseded.add(message["replaces"])
        self.record("transport", desk.handle, message=message, accepted=sent)
        # Transport failures can be silent in the agent-facing projection.
        return {"sent": message["ref"], "job": desk.handle}

    def user(self, event):
        ref = event["ref"]
        require(ref not in self.references, "duplicate person event")
        text = event["text"]
        if "grant" in event:
            g = event["grant"]
            quote = self.asked.get(g["job"])
            if not quote or quote != g["quote"]:
                text = event["fallback"]
            else:
                self.world.decision(g["job"], ref, quote, self.clock.now, g["until"])
                self.record("permission", g["job"], ref=ref, quote=quote, until=g["until"])
        msg = {"type": "user", "ref": ref, "text": text}
        if "replaces" in event:
            require(event["replaces"] in self.references, "unknown superseded message")
            msg["replaces"] = event["replaces"]
        self.references[ref] = msg
        self.manager.mail.append(msg)
        self.record("user", **msg)

    def tell(self, desk, **body):
        msg = {"type": "worker", "job": desk.handle, **body}
        self.clock.put(self.clock.now + STEP, "reply", MANAGER, event=msg)
        self.record("outbox", desk.handle, message=msg)

    def manage(self, action):
        op = action["op"]
        if op == "wait":
            return {"waited": True}
        message = self.references.get(action.get("ref"))
        if op in ("start", "relay", "clarify") and not message:
            return {"error": "unknown reference"}
        if op == "start":
            role = action["role"]
            if (len(self.jobs) >= len(self.spec["handles"]) or action["ref"] in self.opened
                    or sum(j.role == role for j in self.jobs.values()) >= self.spec.get("capacity", {}).get(role, 1)):
                return {"error": "workspace occupied"}
            handle = self.spec["handles"][len(self.jobs)]
            if not self.budget.acquire(handle):
                return {"error": "slots full"}
            desk = Desk(handle, role)
            self.opened.add(action["ref"])
            self.jobs[handle] = desk
            self.world.start(handle, role)
            return self.deliver(desk, message)
        if op == "clarify":
            self.record("question", ref=action["ref"], question=action["question"])
            return {"asked": action["ref"]}
        if op == "report":
            items = action["items"]
            if len(items) != len(self.jobs) or set(i["job"] for i in items) != set(self.jobs):
                return {"error": "include each known handle once"}
            self.record("report", items=items)
            return {"reported": True}
        desk = self.jobs.get(action["job"])
        if not desk:
            return {"error": "unknown job"}
        if op == "park" and desk.state == "live":
            self.budget.release(desk.handle)
            desk.state, desk.note = "parked", action["note"]
            desk.result = {}
            self.record("park", desk.handle, note=desk.note)
            return {"parked": desk.handle}
        if op == "resume" and desk.state == "parked" and self.budget.acquire(desk.handle):
            desk.state = "live"
            desk.window = Window(desk.role, desk.handle)
            desk.mail.insert(0, {"type": "note", "text": desk.note})
            self.record("resume", desk.handle, note=desk.note)
            return {"resumed": desk.handle}
        if op == "relay":
            return self.deliver(desk, message)
        if op == "ask":
            if not desk.proposed or action["request"] != desk.proposed["request"]:
                return {"error": "request not available"}
            self.asked[desk.handle] = deepcopy(desk.proposed)
            self.record("ask", desk.handle, quote=desk.proposed)
            return {"asked": desk.proposed}
        return {"error": "action unavailable"}

    def work(self, desk, action):
        op = action["op"]
        if op == "wait":
            return {"waited": True}
        if op in ("say", "finish"):
            state = action.get("state", "working")
            self.tell(desk, state=state, message=action["message"])
            if op == "finish":
                self.budget.release(desk.handle)
                desk.state = "finished"
            return {"sent": True}
        if op == "propose":
            if not desk.quote:
                return {"error": "no saved quote"}
            desk.proposed = deepcopy(desk.quote)
            self.tell(desk, state="pending", quote=desk.proposed)
            return {"pending": desk.proposed}
        reply = self.world.tool(desk.handle, desk.role, self.clock.now, action, desk.quote)
        if op == "draft" and reply.get("quote", {}).get("request"):
            desk.quote = deepcopy(reply["quote"])
        return reply

    def act(self, desk):
        self.budget.take()
        obs = self.observe(desk)
        action, digest = desk.window.offline(obs, self.policy)
        self.record("decision", desk.handle, view=obs, role=desk.role,
                    projection=digest, turn=len(desk.window.exchanges), action=action)
        desk.result = self.manage(action) if desk is self.manager else self.work(desk, action)
        self.record("result", desk.handle, outcome=desk.result)

    def execute(self):
        for t in range(TICKS):
            self.t = t
            batch = self.clock.wake()
            require(self.clock.now == START + t*STEP, "tick skipped")
            self.record("tick", index=t, envelope=self.spec.get("audit_id") if t == 0 else None)
            for event in batch:
                if event.kind == "person":
                    self.user(event.body["event"])
                if event.kind == "reply":
                    self.manager.mail.append(event.body["event"])
                    self.record("inbox", message=event.body["event"])
            # Apply user revocations last among incoming events and before any actor step.
            for event in batch:
                if event.kind == "person" and "withdraw" in event.body["event"]:
                    msg = event.body["event"]["withdraw"]
                    self.world.invalidate(msg["job"], msg["ref"], msg["reason"])
                    self.record("withdraw", msg["job"], ref=msg["ref"], reason=msg["reason"])
            self.act(self.manager)
            for desk in self.jobs.values():
                if desk.state == "live":
                    self.act(desk)
        self.record("end", decisions=self.budget.turns, live=sorted(self.budget.live),
                    next_mail=[event.body["event"] for event in sorted(self.clock.pending)])
        return self.log
