"""Flags edits to locked pages. Free: no model calls, only the git history. Run: python3 work/check_drift.py

Four rules, checked for every commit and for files not committed yet:
1. LOCKED PART. In plan/GOAL.md, plan/RULES.md (and kept versions such as plan/GOAL-v1.md) and checkpoints/*.md, the text between the two
   "locked part" lines may never change once the page's status line says anything but "proposed". The page may not be deleted, renamed
   or set back to "proposed" either. Once plan/RULES.md is locked, the message schedule and the settings of the night (FROZEN below)
   may not change either. For a change that the owner wants: copy the page to plan/GOAL-v1.md first and write the new version into
   plan/GOAL.md (a checkpoint gets a new file, 04-forgetting-v2.md). This is flagged too, until the owner's decision is in the log (below).
2. FILLED IN. On a locked checkpoint page the sections "Set before the run", "Result" and "Decision" may only grow at the end once they are filled in.
   So fill in a section only when it is final; a correction is a new line below it.
3. ADD ONLY. Files in log/ may only grow at the end.
4. SHAPE. Every such page has a status line and both markers.

An old break stays red until log/decisions.md holds a line "accepted break <first 7 letters of the commit>" with the owner's reason.
The check flags; it cannot prevent. It does not see history that was rewritten, or a change to this file: whoever judges drift looks at both."""
import pathlib, re, subprocess, sys

START, END = "<!-- locked part starts -->", "<!-- locked part ends -->"
STATUS = re.compile(r"^\*\*Status:\*\* *(.+?) *$", re.M)
PAGE = re.compile(r"^(plan/(?:GOAL|RULES)(?:-v\d+)?\.md|checkpoints/\d\d-[\w-]+\.md)$")
FROZEN = {"work/planning/schedule.py", "work/planning/nights.py"}; RULES = "plan/RULES.md"
LOG = re.compile(r"^log/.+\.md$")

def git(*a): return subprocess.run(("git", "-c", "core.quotepath=off")+a, capture_output=True, text=True)
def files(rev): return git("ls-tree", "-r", "--name-only", rev).stdout.splitlines()
def show(rev, path):
    r = git("show", f"{rev}:{path}"); return r.stdout if r.returncode == 0 else None
def here(_, path):
    p = pathlib.Path(path); return p.read_text() if p.is_file() else None
def list_(rev): return files(rev) if rev else [p.as_posix() for p in pathlib.Path(".").glob("*/*.md")]
def status(text): m = STATUS.search(text); return m.group(1) if m else ""
def is_locked(text): return not status(text).lower().startswith("proposed")
FILLED = {"Set before the run": "Not filled in", "Result": "Not run", "Decision": "Not made"}   # section: how it starts while empty
def section(text, name):
    m = re.search(rf"^## {name} *\n(.*?)(?=^## |\Z)", text, re.M | re.S); return m.group(1).strip() if m else ""
def part(text): return text.split(START, 1)[1].split(END, 1)[0] if START in text and END in text.split(START, 1)[1] else None

def compare(old_rev, new_rev, read):
    """Problems in going from old_rev to a newer state that `read` returns."""
    rules = show(old_rev, RULES); frozen = FROZEN if rules and is_locked(rules) else set()
    for path in files(old_rev):
        if path in frozen and read(new_rev, path) != show(old_rev, path): yield f"{path}: changed after the rules were locked"
        if PAGE.match(path):
            old = show(old_rev, path)
            if not is_locked(old): continue
            new = read(new_rev, path)
            if new is None: yield f"{path}: locked page deleted or renamed"
            elif part(new) != part(old):
                kept = any(PAGE.match(p) and p != path and part(read(new_rev, p) or "") == part(old) for p in list_(new_rev))
                yield f"{path}: locked part changed, " + ("old version kept" if kept else "old version NOT kept")
            elif not is_locked(new): yield f"{path}: set back to proposed"
            for name, empty in FILLED.items():
                was = section(old, name)
                if new is not None and was and not was.startswith(empty) and not section(new, name).startswith(was): yield f"{path}: '{name}' was filled in and then changed"
        elif LOG.match(path):
            old, new = show(old_rev, path), read(new_rev, path)
            if new is None: yield f"{path}: log deleted or renamed"
            elif not new.startswith(old.rstrip("\n")): yield f"{path}: old lines changed, logs may only grow"

def main():
    root = git("rev-parse", "--show-toplevel").stdout.strip()
    if not root: sys.exit("not a git repository")
    import os; os.chdir(root)
    if git("rev-parse", "--is-shallow-repository").stdout.strip() == "true": sys.exit("only part of the history is here: run git fetch --unshallow first")
    accepted = set(re.findall(r"accepted break ([0-9a-f]{7})", here(None, "log/decisions.md") or "")); bad = 0
    for line in git("rev-list", "--reverse", "--parents", "HEAD").stdout.splitlines():
        commit, *parents = line.split()
        for parent in parents:
            for problem in compare(parent, commit, show):
                ok = commit[:7] in accepted; bad += not ok; print("accepted" if ok else "DRIFT", commit[:7], problem)
    for problem in compare("HEAD", None, here): bad += 1; print("DRIFT not committed", problem)
    pages = [str(p) for p in sorted([*pathlib.Path("plan").glob("GOAL*.md"), *pathlib.Path("plan").glob("RULES*.md"), *pathlib.Path("checkpoints").glob("[0-9][0-9]-*.md")])]
    for path in pages:
        text = here(None, path)
        if not PAGE.match(path) or not status(text) or part(text) is None: bad += 1; print("SHAPE", path, "needs a status line, both markers and a name like 01-word.md")
    locked = [p for p in pages if is_locked(here(None, p))]
    print(f"{len(pages)} pages, {len(locked)} locked: {', '.join(locked) or 'none'}. " + ("No drift found." if not bad else f"{bad} problem(s)."))
    sys.exit(bool(bad))

if __name__ == "__main__": main()
