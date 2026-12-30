"""Second reader. No shared process, profile, or environment with the original desktop."""
import base64
import json
import os
from pathlib import Path
import subprocess
import sys
from time import monotonic, sleep

import uno
from com.sun.star.beans import PropertyValue


def property_(name, value):
    p = PropertyValue()
    p.Name = name
    p.Value = value
    return p


def open_app():
    where = "pipe,name=evidence;urp;StarOffice.ComponentContext"
    Path("/tmp/client").mkdir(exist_ok=True)
    child = subprocess.Popen(["soffice", "--headless", "--norestore", "--nodefault", "--nologo",
                              "--nofirststartwizard", "-env:UserInstallation=file:///tmp/fresh",
                              "--accept=" + where], stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL)
    local = uno.getComponentContext()
    resolver = local.ServiceManager.createInstanceWithContext("com.sun.star.bridge.UnoUrlResolver", local)
    deadline = monotonic() + 25
    while True:
        try:
            ctx = resolver.resolve("uno:" + where)
            break
        except Exception:
            if monotonic() > deadline:
                raise
            sleep(.06)
    desktop = ctx.ServiceManager.createInstanceWithContext("com.sun.star.frame.Desktop", ctx)
    return child, desktop


def review(app, idx, book, area, tests):
    path = Path(f"/tmp/check-{idx}.ods")
    path.write_bytes(base64.b64decode(book, validate=True))
    doc = app.loadComponentFromURL(path.as_uri(), "_blank", 0, (
        property_("Hidden", True), property_("MacroExecutionMode", 0), property_("UpdateDocMode", 0)))
    sheet = doc.Sheets.getByIndex(0)
    visible = sheet.getCellRangeByName(area)
    doc.calculateAll()
    out = {"original": {"rows": visible.getDataArray(), "expressions": visible.getFormulaArray()}, "probes": []}
    for trial in tests:
        cell = sheet.getCellRangeByName(trial["ref"])
        old = cell.Value
        cell.Value = trial["value"]
        doc.calculateAll()
        out["probes"].append(visible.getDataArray())
        cell.Value = old
        doc.calculateAll()
    doc.setModified(False)
    doc.close(True)
    return out


data = json.loads(sys.stdin.readline())
office, desktop = open_app()
result = [review(desktop, i, b, data["area"], data["probes"] if i==len(data["books"])-1 else [])
          for i,b in enumerate(data["books"])]
desktop.terminate()
office.wait(timeout=10)
print(json.dumps({"readings": result}, allow_nan=False), flush=True)
