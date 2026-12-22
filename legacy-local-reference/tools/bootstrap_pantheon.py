"""Verify the copied Horus skill and materialize every pinned Patron for it.

Reads Horus's own lock files and honors the per-file source repository they record.
(skills/horus/bootstrap.py fetches every file from the package repository, so it
fails on the Supergit files listed under triple-hecate and trismegistus.)
"""
import argparse
import hashlib
import json
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HORUS = ROOT / "skills" / "horus"


def git(repo, *args):
    return subprocess.run(["git", "-C", str(repo), *args], check=True, capture_output=True).stdout


def url(repo):
    if repo.startswith("https://"):
        return repo
    return "https://github.com/" + (repo if "/" in repo else "andyfunke/" + repo)


def verify_horus():
    expected = json.loads((ROOT / "pantheon.json").read_bytes())["horus"]["files"]
    for name, digest in expected.items():
        if hashlib.sha256((HORUS / name).read_bytes()).hexdigest() != digest:
            raise ValueError(f"Copied Horus file differs from its pin: {name}")


def main(destination):
    verify_horus()
    packages = {}
    for lock in ("pin-lock.json", "constellation-lock.json"):
        packages.update(json.loads((HORUS / lock).read_bytes())["skills"])
    with tempfile.TemporaryDirectory(prefix="pantheon-") as temporary:
        checkouts = {}
        for name, package in packages.items():
            for relative, record in package["files"].items():
                source = (url(record.get("repo", package["repo"])),
                          record.get("git_commit", package["commit"]))
                if source not in checkouts:
                    checkout = Path(temporary) / str(len(checkouts))
                    checkout.mkdir()
                    git(checkout, "init", "--quiet")
                    git(checkout, "fetch", "--quiet", "--no-tags", "--depth=1", *source)
                    checkouts[source] = checkout
                raw = git(checkouts[source], "show", f"{source[1]}:{record['source_path']}")
                if hashlib.sha256(raw).hexdigest() != record["sha256"]:
                    raise ValueError(f"Git source differs from frozen digest: {name}/{relative}")
                path = destination / name / relative
                if path.exists() and path.read_bytes() != raw:
                    raise ValueError(f"Existing dependency differs from Git pin: {path}")
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(raw)
            print(f"Verified {name}@{package['commit']}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--directory", type=Path, default=HORUS / "dependencies")
    main(parser.parse_args().directory.resolve())
