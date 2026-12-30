"""Check private receipts locally. Optional protected copy never writes to the public tree."""
from argparse import ArgumentParser
import hashlib
import os
import tarfile
from time import time_ns

from .collection import Collection, PRIVATE, WORK, files, now
from .workbench import digest, read, save
from .dispatch import require


def checked(collection, anchor):
    manifest, specs = collection.open(anchor)
    if manifest.get("prior"):
        inherited = collection.carried_time(manifest["prior"], specs)
        require(inherited == manifest["prior_seconds"], "earlier interval missing")
    closed = []
    for i, s in enumerate(specs):
        if not collection.receipt(i).is_file():
            break
        case_path = collection.verify_one(i, s)
        receipt = read(collection.receipt(i))
        closed.append((i, case_path, receipt))
    return manifest, closed


def snapshot(c, anchor, complete=False):
    """Keep the authoritative paths unchanged. Never collect, resume, score or extract."""
    manifest, closed = checked(c, anchor)
    require(closed, "nothing closed")
    if complete:
        require(len(closed) == manifest["count"] and (c.escrow / "audit.json").is_file(), "not yet audited")
    dst = PRIVATE / "continuation"
    dst.mkdir(mode=0o700, exist_ok=True)
    name = f"{c.base.name}-{len(closed):02d}-{time_ns()}"
    selected = [*files(PRIVATE), c.settings, c.inputs, c.timer]
    # A complete audit depends on the previous frozen time interval and its failure receipts.
    # Copy only the files bound to that earlier version and preserve its separate source tree.
    selected.extend(WORK/"delegation"/f for f in ("recovery.py", "observations.py", "wire_review.py"))
    if manifest.get("prior"):
        previous = Collection(manifest["prior"]["version"])
        captured = read(previous.escrow/"interruption.json")
        selected.extend([previous.settings, previous.inputs, previous.timer,
                         previous.escrow/"interruption.json", previous.escrow/"collection.log"])
        selected.extend(previous.receipt(i) for i in range(captured["finished"]))
        selected.extend(previous.base/name for name in captured["files"])
        original = dst/("interrupted-"+previous.base.name)
        for filename, expected in read(previous.settings)["source"].items():
            src = original/"work"/filename
            require(digest(src)==expected,"older version of the source is absent")
            selected.append(src)
    if complete:
        selected.extend([c.escrow/"complete.json",c.escrow/"audit.json",c.escrow/"collection.log"])
    for index, directory, r in closed:
        selected.append(c.receipt(index))
        selected.extend(directory / member for member in r["files"])
    contents = {}
    archive = dst / (name + ".tar.gz")
    with tarfile.open(archive, mode="x:gz", compresslevel=5) as tar:
        for source in sorted(selected):
            relative = source.relative_to(WORK.parent).as_posix()
            require(relative not in contents and source.is_file() and not source.is_symlink()
                    and source.resolve().is_relative_to(WORK), "unexpected archive member")
            contents[relative] = digest(source)
            info = tar.gettarinfo(str(source),arcname=relative)
            info.uid=info.gid=0
            info.uname=info.gname=""
            info.mode=0o600
            with source.open("rb") as f:
                tar.addfile(info,f)
    archive.chmod(0o400)
    with tarfile.open(archive,"r:gz") as tar:
        require(tar.getnames()==sorted(contents), "archive inventory changed")
        for member in tar:
            with tar.extractfile(member) as body:
                require(hashlib.file_digest(body, "sha256").hexdigest()==contents[member.name],
                        "archive failed readback")
    save(dst/(name+".json"), {"at":now(),"records":len(closed),"complete":complete,
                              "freeze":anchor,"sha256":digest(archive),"members":contents})
    return len(closed), len(contents)


def main():
    p = ArgumentParser(description=__doc__)
    p.add_argument("version")
    p.add_argument("anchor")
    p.add_argument("--copy",choices=("partial","complete"))
    args = p.parse_args()
    os.umask(0o077)
    c = Collection(args.version)
    if args.copy:
        n, members = snapshot(c,args.anchor,args.copy=="complete")
        print(f"Read back {members} local files covering {n} closed conversations")
    else:
        manifest, closed = checked(c,args.anchor)
        print(f"Verified {len(closed)}/{manifest['count']} locally closed records")


if __name__ == "__main__":
    main()
