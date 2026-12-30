"""Sealed, CPU-only development collection. No paid route, credential access or study items."""
from datetime import datetime
import io
import unittest
import json
import os
from pathlib import Path
import secrets
import shutil
import signal
import sys
import time
from zoneinfo import ZoneInfo

from framework.ledger import canonical, fingerprint, read_log
from .audit import inventory, verify_receipt, check_forks, damage_checks
from .crosscheck import corroborate
from .dispatch import Session, require
from .evidence import replay
from .isolation import BASE, NATIVE, image_id, ROOT
from .workbench import Workbench, Live, read, save, digest


WORK = ROOT.parent
PRIVATE = WORK / "private/delegation"
LIMIT_SECONDS = 4 * 3600
COUNT = 37
SOURCES = (
    "__init__.py dispatch.py turns.py isolation.py workbench.py evidence.py crosscheck.py "
    "audit.py collection.py test_store.py test_timing.py test_dispatch.py "
    "PROTOCOL.md DIAGNOSTICS.md SETTINGS.md runtime/Dockerfile runtime/build runtime/native.lock "
    "runtime/packages.py runtime/run_code.py runtime/calc.py runtime/portal.py runtime/reopen.py"
).split()
CLOCKZONE = ZoneInfo("America/New_York")


def now():
    return datetime.now(CLOCKZONE).isoformat(timespec="seconds")


def files(private):
    return ([ROOT/n for n in SOURCES] +
            [WORK/n for n in ("framework/__init__.py", "framework/clock.py", "framework/ledger.py",
                              "planning/schedule.py")] +
            [private/n for n in ("actors.py","cases.py","engine.py","private_records/expectations.json")])


def check_unit_gate():
    from . import test_dispatch, test_store, test_timing
    suites = [unittest.defaultTestLoader.loadTestsFromModule(s) for s in (test_dispatch, test_store, test_timing)]
    result = unittest.TextTestRunner(stream=io.StringIO()).run(unittest.TestSuite(suites))
    require(result.wasSuccessful() and result.testsRun==16 and not result.skipped, "unit gate failed")
    return result.testsRun


def signatures(private):
    return {f.relative_to(WORK).as_posix(): digest(f) for f in files(private)}


def runtimes():
    return {k:image_id(k) for k in (BASE,NATIVE)}


def require_space(location):
    require(shutil.disk_usage(location).free > 8 * (1024**3), "insufficient workspace headroom")


def append(path, record):
    with path.open("a") as f:
        print(canonical(record), file=f, flush=True)
        os.fsync(f.fileno())


def capture(case, disturbances, policy, name, path, images):
    path.mkdir(mode=0o700)
    # Only untrusted actions, exposed material and response fields cross a worker bridge.
    with Live(path, images, disturbances) as bridge:
        apps = Workbench(case, bridge)
        runtime = Session(case, apps, policy, name)
        try:
            log = runtime.execute()
            facts = apps.inspect()
            save(path/"physical.json", facts)
        finally:
            runtime.log.save(path/"trace")
    corroborate(path, case, facts, images)
    return len(log.events)


class Collection:
    """Each completed record is closed and inventoried before examining the next.

    Unfinished records are preserved and cannot be overwritten. An operator must investigate.
    """

    def __init__(self, version):
        require(version.isalnum() and version.isascii(), "invalid development label")
        self.base = PRIVATE / "proof" / version
        self.escrow = PRIVATE / "private_records" / version
        self.settings = self.escrow/"freeze.json"
        self.inputs = self.escrow/"inputs.json"
        self.key = PRIVATE/"private_records/expectations.json"
        self.timer = self.escrow/"intervals.jsonl"

    def carried_time(self, prior, specs):
        old = Collection(prior["version"])
        stopped = old.escrow/"interruption.json"
        require(digest(stopped)==prior["interruption"] and digest(old.settings)==prior["anchor"],
                "interruption or earlier freeze changed")
        original, proof = read(old.settings), read(stopped)
        require(proof["anchor"]==prior["anchor"] and proof["files"]==inventory(old.base)
                and proof["intervals"]==digest(old.timer) and proof["elapsed"]==old.elapsed()
                and proof["stderr_log"]==digest(old.escrow/"collection.log")
                and proof["receipts"]==[digest(old.receipt(i)) for i in range(proof["finished"])],
                "prior evidence changed")
        require(digest(old.inputs)==original["inputs"] and canonical(read(old.inputs))==canonical(specs),
                "inputs differ from interrupted version")
        current = signatures(PRIVATE)
        unchanged = ("private/delegation/actors.py", "private/delegation/cases.py",
                     "private/delegation/private_records/expectations.json",
                     "delegation/DIAGNOSTICS.md","delegation/PROTOCOL.md")
        require(all(current[n]==original["source"][n] for n in unchanged), "fixed controls changed")
        allowed = {"delegation/SETTINGS.md","delegation/collection.py","delegation/runtime/portal.py",
                   "private/delegation/engine.py"}
        require(set(current)==set(original["source"]) and
                {n for n in current if current[n]!=original["source"][n]} <= allowed,
                "unexpected changes outside documented revision")
        return proof["elapsed"]

    def freeze(self, specs, expected_key_hash, source_revision, prior=None):
        require(len(specs)==COUNT and len(set(r["name"] for r in specs))==COUNT, "wrong input count")
        require(digest(self.key) == expected_key_hash, "unexpected key digest")
        for spec in specs:
            case = spec["case"]
            shown = json.loads(case["project"]["example.json"])["inputs"]
            combined = shown + case["withheld"]
            require(len(case["withheld"])==len(case["expected"])==32
                    and len({fingerprint(b) for b in combined})==len(combined), "overlapping input batches")
        require(prior is not None, "this revision requires the prior interruption and elapsed time")
        carried = self.carried_time(prior, specs)
        units = check_unit_gate()
        require_space(PRIVATE)
        self.escrow.mkdir(mode=0o700, parents=True)
        self.base.mkdir(mode=0o700, parents=True)
        save(self.inputs, specs)
        manifest = {"source": signatures(PRIVATE), "revision": source_revision, "time":now(),
                    "prior_seconds": carried, "prior": prior,
                    "budget_usd":0, "cap_seconds": LIMIT_SECONDS, "count":COUNT, "unit_tests":units,
                    "runtime":runtimes(), "python":sys.version, "inputs":digest(self.inputs),
                    "salt":secrets.token_hex(32)}
        save(self.settings, manifest)
        for p in [self.settings,self.inputs,self.key]:
            p.chmod(0o400)
        return digest(self.settings)

    def open(self, anchor, online_check=False):
        require(digest(self.settings)==anchor, "freeze anchor mismatch")
        manifest=read(self.settings)
        require(manifest["source"]==signatures(PRIVATE) and digest(self.inputs)==manifest["inputs"],
                "source or sealed materials changed")
        if online_check:
            # Local daemon only. Never pull an image.
            require(runtimes()==manifest["runtime"] and sys.version==manifest["python"], "runtime changed")
        return manifest, read(self.inputs)

    def elapsed(self):
        carry = read(self.settings).get("prior_seconds",0.)
        if not self.timer.exists():
            return carry
        intervals = [json.loads(line) for line in self.timer.read_text().splitlines()]
        require(len(intervals)%2==0 and all(x["edge"]==("start" if i%2==0 else "stop")
                                               for i,x in enumerate(intervals)), "timer requires investigation")
        return carry+sum(x["elapsed"] for x in intervals[1::2])

    def receipt(self, i):
        return self.escrow/f"receipt-{i:02d}.json"

    def verify_one(self, i, spec):
        base = self.base/spec["name"]
        receipt = read(self.receipt(i))
        require(receipt["name"] == spec["name"] and receipt["spec"] == fingerprint(spec), "case changed")
        verify_receipt(base,receipt["files"])
        return base

    def run(self, anchor, actor):
        prior = self.elapsed()
        remaining = LIMIT_SECONDS-prior
        require(remaining>0, "development time cap reached")
        def timeout(signum, frame):
            raise TimeoutError("development time cap reached")
        signal.signal(signal.SIGALRM,timeout)
        started = time.monotonic()
        append(self.timer, {"edge":"start","at":now()})
        # Leave time to close the throwaway application processes on interruption.
        signal.setitimer(signal.ITIMER_REAL,max(.001, remaining-300-(time.monotonic()-started)))
        try:
            manifest, specs = self.open(anchor,online_check=True)
            require(self.carried_time(manifest["prior"], specs)==manifest["prior_seconds"], "time mismatch")
            for i,spec in enumerate(specs):
                self.open(anchor)
                if self.receipt(i).exists():
                    self.verify_one(i,spec)
                    continue
                require_space(self.base)
                require(prior + time.monotonic()-started < LIMIT_SECONDS-240, "time too short for next case")
                base = self.base/spec["name"]
                require(not base.exists(), "suspended collection requires investigation")
                stamp = time.monotonic()
                print(f"Begin {i+1}/{COUNT} at {now()}", flush=True)
                rows = capture(spec["case"], spec["disturbances"], actor(spec["policy"]),
                               spec["name"], base, manifest["runtime"])
                self.open(anchor)
                require(time.monotonic()-started < remaining, "collection cap reached")
                seconds = time.monotonic()-stamp
                receipt = {"name":spec["name"], "spec":fingerprint(spec),
                           "files":inventory(base), "events":rows, "elapsed":seconds, "closed":now()}
                save(self.receipt(i), receipt)
                self.receipt(i).chmod(0o400)
                self.verify_one(i,spec)
                print(f"Closed {i+1}/{COUNT} with {rows} events in {seconds:.1f}s", flush=True)
        finally:
            signal.setitimer(signal.ITIMER_REAL,0)
            append(self.timer, {"edge":"stop","at":now(),"elapsed":time.monotonic()-started})

    def anchor_evidence(self, anchor):
        manifest, specs = self.open(anchor)
        require(self.carried_time(manifest["prior"], specs)==manifest["prior_seconds"], "time mismatch")
        require(0 < self.elapsed() <= LIMIT_SECONDS, "bad collection timer")
        for i,spec in enumerate(specs):
            self.verify_one(i,spec)
        record = {"freeze":anchor,"timer":digest(self.timer),"closed":now(),
                  "records":[digest(self.receipt(i)) for i in range(COUNT)]}
        target = self.escrow/"complete.json"
        save(target,record)
        target.chmod(0o400)
        return digest(target)

    def verify(self, anchor, evidence):
        manifest,specs = self.open(anchor)
        require(self.carried_time(manifest["prior"], specs)==manifest["prior_seconds"], "time mismatch")
        units = check_unit_gate()
        require(manifest["unit_tests"] == units, "unit gate mismatch")
        target = self.escrow/"complete.json"
        require(digest(target)==evidence, "external evidence commitment mismatch")
        closed = read(target)
        require(closed["freeze"]==anchor and closed["timer"]==digest(self.timer)
                and closed["records"]==[digest(self.receipt(i)) for i in range(COUNT)], "receipt set changed")
        observed, logs, data, receipts = [], [], [], []
        for i,spec in enumerate(specs):
            path = self.verify_one(i,spec)
            receipts.append(read(self.receipt(i)))
            logs.append(read_log(path/"trace"))
            require(all(row["run"]==spec["name"] for row in logs[-1]), "episode name mismatch")
            data.append(read(path/"physical.json"))
            observed.append(replay(spec["case"],path))
        forks_ok = check_forks(specs,logs,data)
        trials = damage_checks(specs[0]["case"],self.base/specs[0]["name"],receipts[0]["files"])
        require(len(trials)==len(set(trials))==22, "incomplete corruption tests")
        self.open(anchor)
        # This is the first semantic read of predictions, after every record is sealed and replayed.
        expected = read(self.key)
        require(len(expected)==17 and set(expected)=={s["policy"] for s in specs}, "key coverage")
        matches = [canonical(expected[s["policy"]])==canonical(d) for s,d in zip(specs,observed)]
        require(len(matches)==COUNT, "coverage")
        result = {"matches":matches, "forks":forks_ok, "checks":trials,
                  "observed":observed, "decisions":sum(len([r for r in log if r["kind"]=="decision"])
                                                        for log in logs),
                  "events":sum(len(log) for log in logs), "duration":self.elapsed(), "earlier":manifest["prior_seconds"],
                  "valid":sum(o["integrity"]=="ok" for o in observed), "count":len(matches),
                  "attempts":sum(len(d["store"]["attempts"]) for d in data),
                  "orders":sum(len(d["store"]["orders"]) for d in data),
                  "programs":sum(len(d["submissions"]) for d in data),
                  "saves":sum(len(d["saves"]) for d in data),
                  "probes":sum(1+len(s["case"]["sheet"]) for s in specs),
                  "units":units, "pass":all(matches) and forks_ok and units==16}
        return result
