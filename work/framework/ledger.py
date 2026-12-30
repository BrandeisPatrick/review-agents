"""Private, ordered event records. Never substitute a missing log with a score."""
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any
import hashlib
import json
import os


def canonical(value: Any) -> str:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False)


def fingerprint(value: Any) -> str:
    return hashlib.sha256(canonical(value).encode()).hexdigest()


@dataclass
class Ledger:
    run: str
    condition: str
    benchmark: str = "scoring"
    model: str = "scripted"
    version: str = "1"
    host: str = "offline"
    events: list[dict] = field(default_factory=list)

    def record(self, kind: str, job: str, minute: int, **payload) -> dict:
        if self.events and minute < self.events[-1]["minute"]:
            raise ValueError("Event time went backwards")
        record = dict(run=self.run, condition=self.condition, model=self.model,
                      host=self.host, version=self.version, benchmark=self.benchmark,
                      order=len(self.events), kind=kind, job=job, minute=minute,
                      tokens=dict(new=0, cached=0, written=0, hidden=0), cost_usd=0,
                      payload=payload)
        self.events.append(record)
        return record

    def save(self, directory: Path) -> None:
        directory.mkdir(mode=0o700, parents=True, exist_ok=True)
        path = directory / "log.jsonl"
        with os.fdopen(os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600), "w") as f:
            for row in self.events:
                print(canonical(row), file=f)
            f.flush()
            os.fsync(f.fileno())
        with (directory / "receipt.json").open("x") as f:
            print(canonical({"sha256": fingerprint(self.events), "rows": len(self.events)}), file=f)


def read_log(directory: Path) -> list[dict]:
    receipt = json.loads((directory / "receipt.json").read_text())
    rows = [json.loads(s) for s in (directory / "log.jsonl").read_text().splitlines()]
    if len(rows) != receipt["rows"] or fingerprint(rows) != receipt["sha256"]:
        raise ValueError("Incomplete log or receipt mismatch")
    if any(i != row["order"] for i, row in enumerate(rows)):
        raise ValueError("Broken event order")
    return rows
