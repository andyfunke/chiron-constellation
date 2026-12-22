"""Chiron demarcation: the epochs are the spec's own role rows, read by Horus's parser.

Usage: python -B tools/chiron_demarcate.py <spec> [--out epochs.json]
Exits nonzero unless the rows are exactly P01-P72 without the retired P50.
The output holds addresses and digests only, never spec text.
"""
import argparse
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "skills" / "horus"))
from runtime import parse_source

EXPECTED = [f"P{n:02d}" for n in range(1, 73) if n != 50]


def demarcate(source):
    inventory = parse_source(source)
    roles = [role["role"] for role in inventory["roles"]]
    retired = [o["role"] for o in inventory["occurrences"] if o["kind"] == "retired"]
    if inventory["diagnostics"]:
        raise ValueError(f"Spec does not parse cleanly: {inventory['diagnostics'][:3]}")
    if sorted(roles) != EXPECTED or retired != ["P50"]:
        missing = sorted(set(EXPECTED) - set(roles))
        extra = sorted(set(roles) - set(EXPECTED))
        repeated = sorted({r for r in roles if roles.count(r) > 1})
        raise ValueError(f"Epoch mismatch: missing={missing} extra={extra} "
                         f"repeated={repeated} retired={retired}")
    return {"spec_sha256": inventory["digest"],
            "epochs": [{"epoch": r["role"], "line": r["occurrence"]["line"],
                        "row_sha256": hashlib.sha256(r["text"].encode()).hexdigest()}
                       for r in inventory["roles"]],
            "root_join": "root/assemble", "retired": retired}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("spec", type=Path)
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    try:
        result = demarcate(args.spec.read_bytes())
    except ValueError as error:
        sys.exit(f"Chiron: {error}")
    if args.out:
        args.out.write_text(json.dumps(result, indent=1) + "\n", encoding="utf-8")
    print(f"Chiron: {len(result['epochs'])} epochs, 1 root join, spec {result['spec_sha256']}")
