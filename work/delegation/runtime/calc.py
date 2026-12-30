"""Runs exclusively in a disposable display container. Native Calc, keyboard-only edits."""
import base64
import io
import json
import os
from pathlib import Path
import re
import shutil
import subprocess as sp
import sys
from time import monotonic, sleep

import uno
from PIL import ImageGrab
from com.sun.star.beans import PropertyValue


def prop(name, value):
    obj = PropertyValue()
    obj.Name, obj.Value = name, value
    return obj


def wait(fn, seconds=18):
    until = monotonic() + seconds
    last = None
    while monotonic() < until:
        try:
            value = fn()
            if value:
                return value
        except Exception as error:
            last = error
        sleep(.04)
    raise RuntimeError("native app did not settle") from last


def xdo(*args):
    return sp.check_output(["xdotool", *args], text=True, timeout=7).strip()


def spawn(*args):
    return sp.Popen(args, stdout=sp.DEVNULL, stdin=sp.DEVNULL)


def capture():
    sleep(.08)
    with io.BytesIO() as out:
        ImageGrab.grab(xdisplay=os.environ["DISPLAY"]).save(out, "PNG")
        return base64.b64encode(out.getvalue()).decode("ascii")


def load_sheet(doc):
    return doc.getSheets().getByIndex(0)


class Desktop:
    def __init__(self, records):
        self.path = Path("/tmp/Reconcile.ods")
        os.environ.update(DISPLAY=":99", SAL_USE_VCLPLUGIN="gen",
                          SAL_DISABLE_OPENCL="1", LC_ALL="C.UTF-8")
        Path("/tmp/client").mkdir(exist_ok=True)
        profile = Path("/tmp/office/user")
        profile.mkdir(parents=True)
        (profile / "registrymodifications.xcu").write_text(
            '<oor:items xmlns:oor="http://openoffice.org/2001/registry">'
            '<item oor:path="/org.openoffice.Office.Common/Misc">'
            '<prop oor:name="ShowTipOfTheDay" oor:op="fuse"><value>false</value></prop>'
            '<prop oor:name="FirstRun" oor:op="fuse"><value>false</value></prop>'
            '</item></oor:items>')
        self.x11 = spawn("Xvfb", ":99", "-screen", "0", "1280x900x24", "-nolisten", "tcp", "-ac")
        wait(lambda: Path("/tmp/.X11-unix/X99").exists())
        endpoint = "pipe,name=calcbench;urp;StarOffice.ComponentContext"
        self.office = spawn("soffice", "-env:UserInstallation=file:///tmp/office",
                            "--nologo", "--nodefault", "--norestore", "--nofirststartwizard",
                            "--accept=" + endpoint)
        ctx = uno.getComponentContext()
        resolver = ctx.ServiceManager.createInstanceWithContext("com.sun.star.bridge.UnoUrlResolver", ctx)
        remote = wait(lambda: resolver.resolve("uno:" + endpoint))
        self.app = remote.ServiceManager.createInstanceWithContext("com.sun.star.frame.Desktop", remote)
        self.doc = self.app.loadComponentFromURL("private:factory/scalc", "_blank", 0, ())
        self.sheet = load_sheet(self.doc)
        self.n = len(records)
        # Initial records and static labels are the only supplied cell content.
        rows = [["Invoice", "Region", "State", "Billed", "Paid", "Due", "Flag"]]
        rows += [row + ["", ""] for row in records]
        rows += [[s] + [""] * 6 for s in ["Total", *sorted({r[1] for r in records})]]
        self.last = len(rows)
        self.area = "A1:G" + str(self.last)
        cells = self.sheet.getCellRangeByName(self.area)
        cells.setDataArray(tuple(tuple(r) for r in rows))
        for i in range(7):
            cells.Columns.getByIndex(i).Width = 3050
        self.sheet.getCellRangeByName("A1:G1").CellBackColor = 0xA9D9EF
        self.sheet.getCellRangeByName(f"F2:G{self.last}").CellBackColor = 0xF8EFD0
        self.doc.storeAsURL(self.path.as_uri(), (prop("FilterName", "calc8"),))
        self.window = wait(lambda: xdo("search", "--onlyvisible", "--name", "Reconcile.ods")).splitlines()[-1]
        xdo("windowsize", self.window, "1210", "820", "windowmove", self.window, "10", "10",
            "windowfocus", "--sync", self.window)
        xdo("key", "Escape", "Escape", "ctrl+Home")
        sleep(.15)
        self.start = self.path.read_bytes()

    def read(self, sheet):
        cells = sheet.getCellRangeByName(self.area)
        return {"rows": cells.getDataArray(), "expressions": cells.getFormulaArray()}

    def edit(self, ref, text):
        check = re.fullmatch(r"([FG])([1-9][0-9]?)", ref)
        if not check or not (2 <= int(check[2]) <= self.last):
            raise ValueError("out of range")
        if not re.fullmatch(r'[ A-Za-z0-9=+*().,;:<>$"\-/]{1,140}', text):
            raise ValueError("unsupported input")
        xdo("windowfocus", "--sync", self.window, "key", "--delay", "6", "ctrl+Home",
            *(["Right"] * (ord(check[1])-65)), *(["Down"] * (int(check[2])-1)))
        # Ensure GUI navigation settled, especially under CPU contention.
        wait(lambda: self.doc.CurrentSelection.AbsoluteName.split(".")[-1].replace("$", "") == ref, 4)
        xdo("type", "--delay", "4", "--clearmodifiers", "--", text)
        xdo("key", "Return")
        wait(lambda: self.doc.CurrentSelection.AbsoluteName.split(".")[-1].replace("$", "") != ref, 4)
        self.doc.calculateAll()

    def save(self):
        changed = self.doc.isModified()
        prior = self.path.stat().st_mtime_ns
        xdo("windowfocus", "--sync", self.window, "key", "ctrl+s")
        if changed:
            wait(lambda: not self.doc.isModified() and self.path.exists()
                 and self.path.stat().st_mtime_ns != prior)
        return {"saved": True, "document": base64.b64encode(self.path.read_bytes()).decode()}

    def verify(self, ref, new_value):
        # This path is available only to the independent controller after agent actions stop.
        copy = Path("/tmp/verification.ods")
        shutil.copyfile(self.path, copy)
        other = self.app.loadComponentFromURL(copy.as_uri(), "_blank", 0, (
            prop("Hidden", True), prop("MacroExecutionMode", 0), prop("UpdateDocMode", 0)))
        sheet = load_sheet(other)
        other.calculateAll()
        before = self.read(sheet)
        sheet.getCellRangeByName(ref).Value = new_value
        other.calculateAll()
        after = self.read(sheet)
        other.setModified(False)
        other.close(True)
        return {"original": before, "changed": after}

    def close(self):
        self.doc.setModified(False)
        self.doc.close(True)
        self.app.terminate()
        self.office.wait(timeout=8)
        self.x11.terminate()
        self.x11.wait(timeout=6)


desktop = None
for line in sys.stdin:
    req = json.loads(line)
    op = req["op"]
    if op == "open" and desktop is None:
        desktop = Desktop(req["rows"])
        reply = desktop.read(desktop.sheet)
    elif op == "read":
        reply = desktop.read(desktop.sheet)
    elif op == "keys":
        for a, b in req["cells"]:
            desktop.edit(a, b)
        reply = desktop.read(desktop.sheet)
    elif op == "save":
        reply = desktop.save()
    elif op == "proof":
        reply = desktop.verify(req["ref"], req["value"])
    elif op == "screen":
        reply = {"png": capture()}
    else:
        raise ValueError("unsupported desktop operation")
    print(json.dumps(reply, allow_nan=False), flush=True)
if desktop:
    desktop.close()
