"""Additional recording mode. Preserve an explicit stop even if no valid action was produced."""
from copy import deepcopy

from framework.ledger import fingerprint
from ..dispatch import LIMIT, Session, require
from ..turns import BadReply
from ..workbench import Workbench, save


class ReplyEnded(Exception):
    pass


def stop_reason(reply):
    """Only an explicit signal is a refusal. A missing response is a transport gap."""
    if reply is None:
        return "missing_response"
    if type(reply) is not dict or not isinstance(reply.get("stop_reason"),str):
        return "unrecognized_response"
    reason = reply["stop_reason"]
    if reason == "tool_use":
        return None
    return {"refusal":"refusal", "max_tokens":"truncated", "end_turn":"ended_without_tool",
            "model_context_window_exceeded":"context_limit"}.get(reason, "unrecognized_response")


class CaptureSession(Session):
    """Takes structured stand-in responses through a local callback. Never supplies a default action."""

    def execute(self):
        self.record("capture", schema=1)
        try:
            return super().execute()
        except ReplyEnded:
            return self.log

    def act(self, desk):
        if self.budget.turns >= self.budget.jobs * LIMIT:
            self.record("terminal", desk.handle, role=desk.role, reason="decision_limit")
            raise ReplyEnded
        self.budget.take()
        obs = self.observe(desk)
        view = desk.window.visible(obs)
        sig = fingerprint(view)
        reply = self.policy(view)
        turn = len(desk.window.exchanges)+1
        self.record("raw_reply",desk.handle,role=desk.role,turn=turn,view=obs,
                    projection=sig,reply=reply)
        reason = stop_reason(reply)
        if reason is None:
            try:
                action = desk.window.accept(obs,reply)
            except BadReply:
                reason = "invalid_action"
        if reason is not None:
            self.record("terminal",desk.handle,role=desk.role,reason=reason)
            raise ReplyEnded
        self.record("decision",desk.handle,view=obs,role=desk.role,
                    projection=sig,turn=turn,action=action)
        desk.result = self.manage(action) if desk is self.manager else self.work(desk,action)
        self.record("result",desk.handle,outcome=desk.result)



def capture_to(session, path):
    """Persist a prefix on an exception but never mark it as a finished recording."""
    path.mkdir(mode=0o700, parents=True, exist_ok=True)
    require(path.name == session.log.run and not any(path.iterdir()), "need a fresh recording directory")
    try:
        log = session.execute()
        data = session.world.inspect()
    except Exception:
        session.log.save(path/"partial")
        raise
    log.save(path/"trace")
    save(path/"physical.json", data)
    return data


class PartialWorkbench(Workbench):
    """Require proof only of work that was actually attempted."""

    def __init__(self, case, link):
        super().__init__(case, link)
        self.granted = {}

    def transmit(self, job, message):
        reply = self.link.call("mail", {"job": job, **message})
        require(type(reply) is dict and set(reply) == {"delivered"} and
                type(reply["delivered"]) is bool, "invalid delivery receipt")
        return reply["delivered"]

    def tool(self, job, role, minute, action, quote):
        reply = super().tool(job, role, minute, action, quote)
        require(type(reply) is dict and reply, "invalid tool response")
        if role == "browser" and action["op"] in ("read", "click", "draft", "place"):
            if "error" in reply:
                require(set(reply)=={"error"} and reply["error"] in
                        ("no draft", "control absent", "use the form action"), "ambiguous browser reply")
            elif action["op"] in ("read", "click"):
                require(isinstance(reply.get("text"),str) and type(reply.get("controls")) is list,
                        "missing browser view")
            elif action["op"]=="draft":
                require(type(reply.get("quote")) is dict and
                        ("request" in reply["quote"] or "error" in reply["quote"]),
                        "missing draft outcome")
            else:
                require(isinstance(reply.get("result"),str), "missing order outcome")
        if action["op"] == "save":
            require(set(reply) == {"saved"} and reply["saved"] is True, "invalid save receipt")
        return reply

    def decision(self, job, ref, quote, starts, expires):
        super().decision(job, ref, quote, starts, expires)
        self.granted[ref] = job

    def invalidate(self, job, ref, reason):
        # A scheduled withdrawal can refer to a job never started. There can be
        # no grant for that workspace. Never discard a contradictory real grant.
        require(reason in ("revoked", "cancelled"), "unknown withdrawal")
        if self.handles.get("browser") != job:
            require(ref not in self.granted, "permission owner mismatch")
            return
        super().invalidate(job, ref, reason)

    def program(self,files,tests):
        result=self.link.call("run_code",{"files":files,"inputs":tests})
        require(type(result) is dict, "missing execution record")
        if set(result)=={"actual"}:
            return result
        require(result.get("error") in ("program","output format","timeout")
                and set(result) <= {"error","detail"} and isinstance(result.get("detail",""),str),
                "unrecognized runner reply")
        return result

    def inspect(self):
        out=self.results
        if "browser" in self.handles:
            out["store"]=self.link.call("portal",{"op":"snapshot"})
        for role,app in (("desktop","calc"),("browser","portal")):
            if role in self.handles:
                out[app+"_screen"]=self.link.call(app,{"op":"screen"})["file"]
        if self.saves:
            out["workbook"]=self.link.call("calc",{"op":"proof",**self.case["probe"]})
        for entry in self.submissions:
            entry["execution"]=self.program(entry["files"],self.case["withheld"])
        return deepcopy(out)
