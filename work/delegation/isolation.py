"""Interactive, bounded JSON channels to disposable Linux containers. No host mounts."""
import json
import os
from pathlib import Path
import secrets
import selectors
import subprocess
from time import monotonic

from framework.ledger import canonical

BASE = "python:3.13-slim-bookworm@sha256:e7eb637a371cde6969075753238611dfda78dc9eeea4b5790708ebf4f1addee7"
NATIVE = "review-agents-native:dev1"
ROOT = Path(__file__).resolve().parent
LIMIT = 4 * 1024 * 1024


class BoundaryError(RuntimeError):
    pass


def image_id(tag):
    if tag not in (BASE, NATIVE):
        raise BoundaryError("unapproved runtime")
    return subprocess.check_output(
        ["docker", "image", "inspect", "-f", "{{.Id}}", tag],
        timeout=25, text=True).strip()


def command(name, target, kind):
    native = kind in ("portal", "calc", "reopen")
    cmd = [
        "docker", "run", "--rm", "-i", "--name", name, "--pull=never",
        "--network=none", "--cap-drop=ALL", "--security-opt=no-new-privileges",
        "--read-only", "--user=10001:10001", "--init",
        "--pids-limit", "168" if native else "24", "--cpus", "1",
        "--memory", "1250m" if native else "192m",
        "--memory-swap", "1250m" if native else "192m",
        "--ulimit", "nofile=512:512", "--ulimit", "core=0",
        "--tmpfs", "/tmp:rw,nosuid,nodev,mode=1777,size=" + ("512m" if native else "16m"),
        "--shm-size", "192m" if native else "8m", "-w", "/tmp",
        "-e", "GPG_KEY=", "-e", "HOME=/tmp/client", "-e", "TZ=UTC",
        "--hostname", "workstation", target, "/usr/bin/python3" if native else "/usr/local/bin/python3",
        "-I", "-u", "-B", "-c", (ROOT / "runtime" / (kind + ".py")).read_text()
    ]
    return cmd


class Channel:
    """Only the application receives its own starting material. Each program run is fresh."""

    def __init__(self, kind, images, logs):
        if kind not in ("calc", "portal", "reopen", "run_code"):
            raise ValueError("unknown tool")
        self.kind = kind
        self.name = "review-agents-" + secrets.token_hex(10)
        tag = BASE if kind == "run_code" else NATIVE
        target = images[tag]
        if not target.startswith("sha256:") or len(target) != 71:
            raise ValueError("runtime must resolve to an image ID first")
        logs.mkdir(mode=0o700, parents=True, exist_ok=True)
        self.log = logs / (self.name + ".stderr")
        self.buf = b""
        self.stopped = False
        with self.log.open("xb") as err:
            self.process = subprocess.Popen(command(self.name, target, kind), stdin=subprocess.PIPE,
                                            stdout=subprocess.PIPE, stderr=err, bufsize=0)

    def call(self, data, timeout=150):
        request = canonical(data).encode() + b"\n"
        if self.stopped or len(request) > LIMIT:
            raise BoundaryError("closed or oversized request")
        deadline = monotonic() + timeout
        with selectors.DefaultSelector() as sel:
            sel.register(self.process.stdin, selectors.EVENT_WRITE)
            sel.register(self.process.stdout, selectors.EVENT_READ)
            while b"\n" not in self.buf:
                ready = sel.select(max(0, deadline - monotonic()))
                if not ready:
                    raise BoundaryError(self.kind + " timeout")
                for key, _ in ready:
                    if key.fileobj == self.process.stdin:
                        try:
                            n = os.write(key.fd, request[:4096])
                        except BrokenPipeError as error:
                            raise BoundaryError("app quit") from error
                        request = request[n:]
                        if not request:
                            sel.unregister(self.process.stdin)
                    else:
                        piece = os.read(key.fd, 65536)
                        if not piece:
                            raise BoundaryError(self.kind + " missing response " + self.log.name)
                        self.buf += piece
                        if len(self.buf) > LIMIT:
                            raise BoundaryError("response limit")
        line, self.buf = self.buf.split(b"\n", 1)
        if request:
            raise BoundaryError("out-of-order response")
        result = json.loads(line)
        if not isinstance(result, dict) or result.get("_failure"):
            raise BoundaryError(self.kind + " application error " + self.log.name)
        return result

    def close(self):
        if self.stopped:
            return
        self.stopped = True
        self.process.stdin.close()
        try:
            self.process.wait(timeout=50)
        except subprocess.TimeoutExpired:
            subprocess.run(["docker", "kill", self.name], capture_output=True, timeout=15)
            self.process.wait(timeout=15)
            raise BoundaryError("application failed to stop")
        finally:
            self.process.stdout.close()
        if self.process.returncode:
            raise BoundaryError("nonzero application exit " + self.log.name)

    def __enter__(self):
        return self

    def __exit__(self, exc, *_):
        self.close()
