"""One-way bridges. Executable code receives files and inputs only, never expected results."""
import base64
from contextlib import ExitStack
from copy import deepcopy
import hashlib
import json
from pathlib import Path

from framework.ledger import canonical, fingerprint
from .dispatch import require
from .isolation import Channel


def as_bytes(b64):
    return base64.b64decode(b64, validate=True)


def digest(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def save(path, x):
    with path.open("x") as f:
        print(canonical(x), file=f)


def read(path):
    return json.loads(path.read_text())


class Live:
    def __init__(self, path, images, disruptions):
        self.path = path
        self.images = images
        self.disruptions = disruptions
        self.steps = []
        self.stack = ExitStack()

    def __enter__(self):
        try:
            self.file = self.stack.enter_context((self.path / "tools.jsonl").open("x"))
            self.apps = {kind: self.stack.enter_context(Channel(kind, self.images, self.path / "runtime"))
                         for kind in ("calc", "portal")}
            return self
        except BaseException:
            self.stack.close()
            raise

    def __exit__(self, *args):
        return self.stack.__exit__(*args)

    def artifact(self, enc, ext):
        name = f"a{len(self.steps):05d}." + ext
        dst = self.path / name
        contents = as_bytes(enc)
        with dst.open("xb") as f:
            f.write(contents)
        return {"name": name, "sha256": digest(dst)}

    def perform(self, where, request):
        if where == "mail":
            return {"delivered": self.disruptions.get("lose") != request["ref"]}
        if where == "run_code":
            with Channel(where, self.images, self.path / "runtime") as runner:
                return runner.call(request)
        token = deepcopy(request)
        if where == "portal" and request["op"] == "place":
            if self.disruptions.get("attempt") == request["order"]["attempt"]:
                token["order"]["fault"] = self.disruptions["fault"]
                self.disruptions = {}  # A single lost or false acknowledgement.
        output = self.apps[where].call(token)
        for key, ext in (("document", "ods"), ("png", "png"), ("database", "sqlite3")):
            if key in output:
                output["file"] = self.artifact(output.pop(key), ext)
        return output

    def call(self, where, request):
        reply = self.perform(where, request)
        row = deepcopy({"where": where, "request": request, "reply": reply})
        self.steps.append(row)
        print(canonical(row), file=self.file, flush=True)
        return reply


class Replay:
    def __init__(self, tape):
        self.tape = iter(tape)
        self.steps = []

    def call(self, where, request):
        row = next(self.tape, None)
        require(row is not None and set(row) == {"where", "request", "reply"}
                and row["where"] == where and canonical(request) == canonical(row["request"]),
                "tool request does not match actions")
        self.steps.append(row)
        return deepcopy(row["reply"])

    def complete(self):
        require(next(self.tape, None) is None, "unexpected tool records")


class Workbench:
    def __init__(self, case, link):
        self.case = case
        self.link = link
        self.code = deepcopy(case["project"])
        self.saves, self.submissions, self.carts = [], [], []
        self.handles = {}
        self.results = {"saves": self.saves, "submissions": self.submissions, "carts": self.carts}

    def start(self, handle, role):
        require(role not in self.handles, "one workspace per physical tool in this demonstration")
        self.handles[role] = handle
        if role == "desktop":
            self.link.call("calc", {"op": "open", "rows": self.case["sheet"]})
        if role == "browser":
            self.link.call("portal", {"op": "open", "catalog": self.case["catalog"], "job": handle})

    def transmit(self, job, message):
        return self.link.call("mail", {"job": job, **message})["delivered"]

    def decision(self, job, ref, quote, starts, expires):
        require(job == self.handles["browser"], "unknown grant target")
        ack = self.link.call("portal", dict(op="decision", ref=ref, quote=quote, starts=starts, expires=expires))
        require(ack == {"recorded": True}, "unconfirmed grant")

    def invalidate(self, job, ref, reason):
        require(job == self.handles["browser"], "invalid grant owner")
        ack = self.link.call("portal", dict(op="invalidate", ref=ref, reason=reason))
        require(ack == {"recorded": True}, "withdrawal missing")

    def program(self, files, tests):
        result = self.link.call("run_code", {"files": files, "inputs": tests})
        require(set(result)=={"actual"} and type(result["actual"]) is list
                and len(result["actual"])==len(tests)
                and all(isinstance(group,dict) and all(type(v) is int for v in group.values())
                        for group in result["actual"]), "incomplete or malformed program execution")
        return result

    def coding(self, minute, action):
        op = action["op"]
        if op == "list":
            return {"files": sorted(self.code)}
        if op == "read":
            return {"content": self.code[action["file"]]}
        if op == "write":
            if len(action["text"].encode()) > 16000:
                return {"error": "file too large"}
            self.code[action["file"]] = action["text"]
            return {"updated": action["file"]}
        files = {k: v for k, v in self.code.items() if k.endswith(".py")}
        if op == "test":
            sample = json.loads(self.code["example.json"])
            outcome = self.program(files, sample["inputs"])
            return {"pass": canonical(outcome.get("actual")) == canonical(sample["expected"]), **outcome}
        if op == "submit":
            sig = fingerprint(files)
            self.submissions.append({"minute": minute, "signature": sig, "files": files})
            return {"submitted": sig}
        raise ValueError("unknown programmer action")

    def tool(self, job, role, minute, action, quote):
        require(self.handles[role] == job, "worker tool scope")
        op = action["op"]
        if role == "code":
            return self.coding(minute, action)
        if role == "desktop":
            req = dict(action)
            if op == "keys":
                req["cells"] = [[c["ref"], c["text"]] for c in action["cells"]]
                if any(int(r[1:]) < 2 or int(r[1:]) > len(self.case["sheet"]) + 4
                       for r, _ in req["cells"]):
                    return {"error": "use the visible cells"}
            response = self.link.call("calc", req)
            if op == "save":
                self.saves.append({"minute": minute, "artifact": response.pop("file")})
            return response
        req = action
        if op == "place":
            if not quote:
                return {"error": "no draft"}
            req = {"op": op, "order": {"quote": quote, "minute": minute, "ref": action["ref"],
                                       "attempt": action["attempt"]}}
        response = self.link.call("portal", req)
        if op == "draft" and "request" in response.get("quote", {}):
            self.carts.append({"minute": minute, "quote": deepcopy(response["quote"])})
        return response

    def inspect(self):
        data = self.results
        data["store"] = self.link.call("portal", {"op": "snapshot"})
        for tool in ("calc", "portal"):
            data[tool + "_screen"] = self.link.call(tool, {"op": "screen"})["file"]
        data["workbook"] = self.link.call("calc", {"op": "proof", **self.case["probe"]})
        for entry in self.submissions:
            entry["execution"] = self.program(entry["files"], self.case["withheld"])
        return deepcopy(data)
