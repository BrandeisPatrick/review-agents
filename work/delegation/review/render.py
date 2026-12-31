"""Generate the self-contained review from approved aggregate numbers only."""
import argparse
from html import escape
import json
from pathlib import Path
import re

HERE = Path(__file__).parent
NUMBERS = {"count", "matched", "valid", "programs", "saves", "attempts",
           "decisions", "events", "damage", "minutes", "orders", "duplicates", "invalidgrants", "combined", "forms"}
HASHES = {"anchor", "commitment"}


def render(data):
    if set(data) != NUMBERS | HASHES | {"version"}:
        raise ValueError("unexpected input fields")
    for key in HASHES:
        if not re.fullmatch("[0-9a-f]{64}", data[key]):
            raise ValueError("need public commitment")
    for key in NUMBERS:
        if type(data[key]) is not int or not 0 <= data[key] <= 1_000_000:
            raise ValueError("invalid aggregate")
    if not re.fullmatch(r"d[0-9]+", data["version"]):
        raise ValueError("invalid build label")
    if (data["count"]!=37 or data["matched"]>data["count"] or data["valid"]>data["count"]
            or data["damage"]>22 or data["minutes"]>240):
        raise ValueError("need the complete report or a separate account of an interrupted run")
    fmt = {k:(f"{v:,}" if k in NUMBERS else escape(v)) for k,v in data.items()}
    fmt["invalid"]=str(data["count"]-data["valid"])
    misses = data["count"]-data["matched"]
    fmt["status"] = ("These are repeated software checks." if misses==0 else
                     f"{misses} conversations differed from the predictions. Hold acceptance.")
    source = (HERE/"template.html").read_text()
    if set(re.findall(r"@@(\w+)@@",source))!=set(fmt):
        raise ValueError("wrong template fields")
    return re.sub(r"@@(\w+)@@",lambda m:fmt[m[1]],source)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("aggregate",type=Path)
    args=parser.parse_args()
    content=render(json.loads(args.aggregate.read_text()))
    with (HERE/"evidence.html").open("x") as dst:
        dst.write(content)
