"""Independent native acceptance checks for the two small example products.

Only the declarations in ``tests/rows/parking.md`` and
``tests/rows/ride-card.md`` are encoded here. Product code is imported and
exercised in a fresh isolated Python subprocess; no product files are changed.
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path
from typing import Any


class ExaminationError(AssertionError):
    """At least one independent acceptance check failed."""


_CHILD = r'''import importlib.util, json, sys
from pathlib import Path

name, raw_paths = sys.argv[1], json.loads(sys.argv[2])
paths = [Path(p) for p in raw_paths]
if not paths or any(not p.is_absolute() or not p.is_dir() for p in paths):
    raise SystemExit("paths must be existing absolute module directories")

expected = {"parking": ("duration.py", "fee.py"),
            "ride-card": ("fare.py", "card.py")}[name]
found = {}
for filename in expected:
    hits = []
    for root in paths:
        direct = root / filename
        if direct.is_file(): hits.append(direct.resolve())
        else:
            hits.extend(p.resolve() for p in root.rglob(filename) if p.is_file())
    hits = list(dict.fromkeys(hits))
    if len(hits) != 1:
        raise SystemExit(f"expected exactly one {filename} under supplied module folders; found {len(hits)}")
    found[filename] = hits[0]

def load(label, path):
    spec = importlib.util.spec_from_file_location("acceptance_" + label, path)
    if spec is None or spec.loader is None: raise RuntimeError(f"cannot load {path}")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

mods = {filename: load(filename[:-3], path) for filename, path in found.items()}
checks = []
def check(case, actual, expected):
    ok = actual == expected
    checks.append({"case": case, "ok": ok, "expected": repr(expected), "actual": repr(actual)})
    if not ok: raise AssertionError(f"{case}: expected {expected!r}, got {actual!r}")
def raises(case, exc_type, thunk):
    try: thunk()
    except Exception as exc:
        ok = type(exc) is exc_type
        checks.append({"case": case, "ok": ok, "expected_exception": exc_type.__name__,
                       "actual_exception": type(exc).__name__})
        if not ok: raise AssertionError(f"{case}: expected {exc_type.__name__}, got {type(exc).__name__}")
    else:
        checks.append({"case": case, "ok": False, "expected_exception": exc_type.__name__, "actual": "no exception"})
        raise AssertionError(f"{case}: expected {exc_type.__name__}, got no exception")

if name == "parking":
    billable = mods["duration.py"].billable_minutes
    fee = mods["fee.py"].fee_cents
    for case, args, value in [
        ("R01 later", (600,660),60), ("R01 later adverse",(600,661),61),
        ("R01 later invariant",(601,661),60), ("R01 next day",(1430,20),30),
        ("R01 next day adverse",(1429,20),31), ("R01 next day invariant",(1431,21),30),
        ("R01 equal",(700,700),0), ("R01 equal adverse",(700,699),1439),
        ("R02 grace boundary",(600,610),0), ("R02 first billable",(600,611),11),
        ("R02 beyond midnight",(1435,6),11), ("R03 high entry",(1440,0),ValueError),
        ("R03 high exit",(0,1440),ValueError), ("R03 negative entry",(-1,0),ValueError),
        ("R03 negative exit",(0,-1),ValueError), ("R03 bool entry",(True,1),ValueError),
        ("R03 bool exit",(0,False),ValueError), ("R03 float entry",(1.0,2),ValueError),
        ("R03 string exit",(0,"1"),ValueError),
    ]:
        if value is ValueError: raises(case, ValueError, lambda a=args: billable(*a))
        else: check(case, billable(*args), value)
    for case, mins, value in [("R04 zero",0,0),("R04 one",1,150),("R04 block edge",30,150),
                              ("R04 next block",31,300),("R05 cap threshold",390,1950),
                              ("R05 first capped",391,2000),("R05 large",1439,2000)]:
        check(case, fee(mins), value)
    for case, value in [("R06 negative",-1),("R06 bool",True),("R06 float",1.5),("R06 string","2")]:
        raises(case, ValueError, lambda v=value: fee(v))
    check("R07 integrated 11-minute visit", fee(billable(600,611)), 150)
    check("R07 integrated 31-minute visit", fee(billable(600,631)), 300)
    check("R07 integrated midnight visit", fee(billable(1430,21)), 300)
    integration = {"path": ["duration.billable_minutes", "fee.fee_cents"], "checks": 3}
    edges = ["minute-of-day bounds", "inclusive 10-minute grace", "30-minute started block",
             "391-minute cap boundary", "midnight wrap", "single grace application"]
else:
    fare = mods["fare.py"].fare
    def Card(): return load("card", found["card.py"])
    for case, zones, value in [("R01 3 zones",3,240),("R01 4 zones",4,300),("R01 max zones",6,420)]:
        check(case, fare(zones), value)
    for case, zones in [("R01 zero zones",0),("R01 7 zones",7),("R01 bool zones",True),
                        ("R01 float zones",1.0),("R01 string zones","3")]:
        raises(case, ValueError, lambda z=zones: fare(z))
    c = Card()
    check("R02 new card ride count", c.rides(), 0)
    check("R02 new card balance via reset", c.reset(), 0)
    raises("R02 no last ride", LookupError, c.refund)
    c = Card()
    check("R03 top up 500", c.top_up(500), 500)
    check("R03 top up accumulates", c.top_up(100), 600)
    for case, amount in [("R03 below minimum",99),("R03 above maximum",5001),
                         ("R03 bool amount",True),("R03 float amount",100.0),
                         ("R03 string amount","100")]:
        raises(case, ValueError, lambda a=amount: Card().top_up(a))
    c = Card(); c.top_up(5000); c.top_up(5000)
    raises("R03 invalid before cap", ValueError, lambda: c.top_up(99))
    raises("R03 boolean before cap", ValueError, lambda: c.top_up(True))
    raises("R03 balance overflow", OverflowError, lambda: c.top_up(100))
    check("R03 overflow preserves balance", c.reset(), 10000)
    check("R03 overflow preserves card count", c.rides(), 0)
    c = Card(); c.top_up(5000); c.top_up(4900)
    check("R03 exact balance cap", c.top_up(100), 10000)
    c = Card(); c.top_up(500)
    for case, price in [("R04 zero price",0),("R04 negative price",-1),
                        ("R04 bool price",True),("R04 float price",1.0)]:
        raises(case, ValueError, lambda p=price: c.ride(p))
    check("R04 valid ride balance", c.ride(120), 380)
    check("R04 ride increments count", c.rides(), 1)
    raises("R04 rejected second ride", PermissionError, lambda: c.ride(381))
    check("R04 prior ride still refundable", c.refund(), 500)
    check("R04 only successful ride counted", c.rides(), 1)
    c = Card(); c.top_up(5000); c.top_up(4900); c.ride(50); c.top_up(100)
    check("R05 exact refund cap", c.refund(), 10000)
    c = Card(); c.top_up(100)
    raises("R04 insufficient balance", PermissionError, lambda: c.ride(101))
    check("R04 rejected ride preserved balance", c.reset(), 100)
    check("R04 rejected ride preserved count", c.rides(), 0)
    c = Card(); c.top_up(500); check("R05 first refund setup", c.ride(120), 380)
    check("R05 restores last ride", c.refund(), 500)
    check("R05 refund does not decrement count", c.rides(), 1)
    raises("R05 refund only once", LookupError, c.refund)
    c = Card(); c.top_up(5000); c.top_up(4901); c.ride(50); c.top_up(100)
    check("R05 count before overflow", c.rides(), 1)
    raises("R05 refund overflow", OverflowError, c.refund)
    raises("R05 failed refund preserves last ride", OverflowError, c.refund)
    check("R05 refund overflow preserves count", c.rides(), 1)
    check("R05 refund overflow preserves balance", c.reset(), 9951)

    c = Card(); c.top_up(500); c.ride(120)
    check("R06 reset returns prior balance", c.reset(), 380)
    check("R06 reset clears count", c.rides(), 0)
    raises("R06 reset clears refund history", LookupError, c.refund)
    check("R06 reset leaves new card balance", c.reset(), 0)
    check("R07 fare-to-card integration", (lambda x: (x.top_up(500),x.ride(fare(3))))(Card())[1], 260)
    check("R08 ride count", (lambda x: (x.top_up(500),x.ride(120),x.rides()))(Card())[2], 1)
    c = Card(); c.top_up(500); c.ride(100); c.ride(120)
    check("R09 last asked ride refunded", c.refund(), 400)
    check("R09 order preserves ride count", c.rides(), 2)
    c = Card(); c.top_up(500); c.ride(120); c.reset()
    raises("R09 reset then ride", PermissionError, lambda: c.ride(120))
    check("R09 top-up after reset", c.top_up(500), 500)
    c = Card(); c.top_up(5000); c.top_up(4901); c.ride(50); c.top_up(100)
    raises("R09.2 positive refusal", OverflowError, c.refund)
    check("R09.2 positive row literal", c.reset(), 9951)
    c = Card(); c.top_up(5000); c.top_up(4901); c.ride(50); c.refund()
    raises("R09.2 adverse refusal", OverflowError, lambda: c.top_up(100))
    check("R09.2 adverse row literal", c.reset(), 9901)
    c = Card(); c.top_up(5000); c.top_up(4901); c.ride(50); c.rides(); c.top_up(100)
    raises("R09.2 invariant refusal", OverflowError, c.refund)
    check("R09.2 invariant row literal", c.reset(), 9951)
    # Keep ordered sequence checks on outcomes that the literal contract makes determinate.
    c = Card(); c.top_up(500); c.ride(120)
    check("R09 refund then reset", c.refund(), 500)
    check("R09 reset observes refunded balance", c.reset(), 500)
    integration = {"path": ["fare.fare", "card.ride"], "checks": 1}
    edges = ["zone limits", "fare to ride binding", "balance cap", "refund once",
             "refund overflow atomicity", "reset clears all state", "operation order"]

print(json.dumps({"name":name,"files":{k:str(v) for k,v in found.items()},
                  "checks":checks,"integration":integration,"edges":edges}, sort_keys=True))
'''


def examine(name: str, paths: list[str]) -> dict[str, Any]:
    """Run independent native acceptance checks and return measured evidence.

    ``paths`` are absolute module directories. Expected source filenames are
    ``duration.py`` and ``fee.py`` for parking, or ``fare.py`` and ``card.py``
    for ride-card. Product code runs only in a fresh ``-I`` subprocess.
    """
    if name not in {"parking", "ride-card"}:
        raise ValueError("name must be 'parking' or 'ride-card'")
    if not isinstance(paths, list) or not paths or any(not isinstance(p, str) for p in paths):
        raise ValueError("paths must be a nonempty list of absolute module-directory paths")
    resolved = [str(Path(p).expanduser().resolve()) for p in paths]
    if any(not Path(p).is_absolute() for p in paths):
        raise ValueError("every module path must be absolute")
    try:
        completed = subprocess.run(
            [sys.executable, "-I", "-c", _CHILD, name, json.dumps(resolved)],
            cwd=os.path.dirname(os.path.abspath(__file__)),
            stdin=subprocess.DEVNULL, capture_output=True, text=True,
            encoding="utf-8", errors="replace", timeout=30, check=False,
        )
    except subprocess.TimeoutExpired as exc:
        raise ExaminationError(f"{name}: native examination timed out") from exc
    if completed.returncode:
        detail = (completed.stderr or completed.stdout).strip()
        raise ExaminationError(f"{name}: native acceptance failed: {detail[-2000:]}")
    try:
        result = json.loads(completed.stdout.splitlines()[-1])
    except (IndexError, json.JSONDecodeError) as exc:
        raise ExaminationError(f"{name}: examiner returned no valid evidence: {completed.stdout[-1000:]}") from exc
    failed = [row for row in result.get("checks", []) if not row.get("ok")]
    if failed:
        raise ExaminationError(f"{name}: {len(failed)} failed checks: {failed!r}")
    return {
        "name": name,
        "status": "PASS",
        "counts": {"passed": len(result["checks"]), "failed": 0},
        "files": result["files"],
        "evidence": result["checks"],
        "integration": result["integration"],
        "edges": result["edges"],
    }
