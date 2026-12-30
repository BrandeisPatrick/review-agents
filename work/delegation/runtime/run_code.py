"""One request in an unconnected disposable runner. All program outputs are untrusted."""
import json
import os
from pathlib import Path
import resource
import subprocess as sp
import sys


def bounds():
    resource.setrlimit(resource.RLIMIT_CPU, (2, 3))
    resource.setrlimit(resource.RLIMIT_FSIZE, (65536, 65536))
    resource.setrlimit(resource.RLIMIT_AS, (1024 ** 2 * 108,) * 2)
    resource.setrlimit(resource.RLIMIT_NOFILE, (48, 48))


def execute(request):
    source = request["files"]
    if set(source) != {"rules.py", "merge.py", "entry.py"}:
        raise ValueError("unexpected source file")
    for name, content in source.items():
        if not isinstance(content, str) or len(content.encode()) > 16000:
            raise ValueError("program size")
        with Path(name).open("x") as dest:
            dest.write(content)
    with open("out", "x+b") as out, open("err", "x+b") as err:
        child = sp.Popen([sys.executable, "-I", "-B", "-S", "-c",
                          "import sys; sys.path.insert(0,'/tmp'); import entry"],
                         stdin=sp.PIPE, stdout=out, stderr=err, env={"LANG": "C.UTF-8"},
                         preexec_fn=bounds, start_new_session=True)
        try:
            child.communicate(input=json.dumps(request["inputs"]).encode(), timeout=5)
        except sp.TimeoutExpired:
            os.killpg(child.pid, 9)
            child.wait()
            return {"error": "timeout"}
        if child.returncode != 0:
            err.seek(0)
            return {"error": "program", "detail": err.read(2048).decode("utf8", errors="replace")}
        out.seek(0)
        try:
            response = json.loads(out.read(65536), parse_constant=lambda _: None)
            json.dumps(response, allow_nan=False)
        except (ValueError, RecursionError, UnicodeDecodeError):
            return {"error": "output format"}
        return {"actual": response}


print(json.dumps(execute(json.loads(sys.stdin.readline())), allow_nan=False), flush=True)
