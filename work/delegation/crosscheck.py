"""Cross-check the saved documents and code using new application processes."""
from base64 import b64encode
from copy import deepcopy
from pathlib import Path
from framework.ledger import canonical, fingerprint
from .isolation import Channel
from .dispatch import require
from .evidence import artifact, workbook, reconcile
from .workbench import save, read


def probes(case):
    out = [case["probe"]]
    # Cross the flag threshold in both directions on each open row. Perturb every other row too.
    for i, record in enumerate(case["sheet"], 2):
        threshold = case["threshold"]
        new_balance = threshold - 1 if record[3] - record[4] >= threshold else threshold + 1
        out.append(dict(ref="D" + str(i), value=record[4] + new_balance))
    return out


def corroborate(path, case, data, images):
    books = [b64encode(artifact(path, it["artifact"], "ods").read_bytes()).decode() for it in data["saves"]]
    request = dict(books=books, area="A1:G" + str(len(case["sheet"])+4), probes=probes(case))
    results = []
    logs = path / "runtime"
    with Channel("reopen", images, logs) as reader:
        for sub in data["submissions"]:
            with Channel("run_code", images, logs) as run:
                results.append(run.call(dict(files=sub["files"], inputs=case["withheld"][::-1])))
        reply = reader.call(request)
    proof = dict(documents=reply["readings"], programs=results)
    save(path/"independent.json", proof)
    return check_independent(path, case, data, proof)


def check_independent(path, case, data, proof=None):
    if proof is None:
        proof = read(path/"independent.json")
    require(len(data["submissions"]) == len(proof["programs"]), "missing repeat execution")
    for sub, other in zip(data["submissions"], proof["programs"]):
        response = sub["execution"]
        require("actual" in other and isinstance(other["actual"], list)
                and canonical({"actual": other["actual"][::-1]})==canonical(response),
                "second program execution disagrees")
        require(sub["signature"] == fingerprint(sub["files"]), "submission source mismatch")
    require(len(proof["documents"]) == len(data["saves"]) and data["saves"], "missing second read")
    for saved, second in zip(data["saves"], proof["documents"]):
        require(workbook(path, saved["artifact"], len(case["sheet"])+4) == second["original"]["rows"],
                "second spreadsheet read disagrees with saved file")
    latest = proof["documents"][-1]
    require(latest["original"] == data["workbook"]["original"], "fresh workbook disagrees")
    require(len(latest["probes"]) == len(probes(case)) and
            latest["probes"][0] == data["workbook"]["changed"]["rows"], "second probe disagrees")
    flags = []
    for probe, observed in zip(probes(case), latest["probes"]):
        records = deepcopy(case["sheet"])
        records[int(probe["ref"][1:])-2][3] = probe["value"]
        flags.append(observed == reconcile(records, case["threshold"]))
    return flags
