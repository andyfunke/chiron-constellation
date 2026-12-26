"""Run the pinned Legis report CLI against a Horus work tree.

This returns the parsed report object unchanged. It does not infer a verdict,
rewrite rows, or accept an empty artifact as success.
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path
from typing import Any


class NativeReportError(RuntimeError):
    """The pinned report CLI could not produce its declared JSON artifact."""


def _module_list(value: Any) -> list[str]:
    if value is None:
        return []
    if isinstance(value, str):
        return [value]
    if isinstance(value, (list, tuple)) and all(isinstance(v, str) for v in value):
        return list(value)
    raise NativeReportError("modules values must be a module path or list of module paths")


def _source_path(value: str, root: Path) -> str:
    path = Path(value)
    if path.is_absolute():
        try:
            return path.resolve().relative_to(root.resolve()).as_posix()
        except ValueError as exc:
            raise NativeReportError(f"module {value!r} is outside its feature source folder {root}") from exc
    return path.as_posix()


def _only_names(frame: dict[str, Any], cards: list[str]) -> list[str] | None:
    only = frame.get("only")
    if only is None or only is False:
        return None
    if only is True:
        return None
    if isinstance(only, str):
        requested = {name for name in only.split(",") if name}
    elif isinstance(only, (list, tuple, set)):
        requested = {str(name) for name in only}
    else:
        raise NativeReportError("frame.only must be absent, a name list, or comma-separated names")
    unknown = requested - set(cards) - {"ROOT"}
    if unknown:
        raise NativeReportError("frame.only names absent from manifest: " + ", ".join(sorted(unknown)))
    ordered = [name for name in cards if name in requested]
    if "ROOT" in requested:
        ordered.append("ROOT")
    if not ordered:
        raise NativeReportError("frame.only selects no manifest feature")
    return ordered


def report(frame: dict, work: Path, manifest: dict, modules: dict[str, str], paths: list[str]) -> dict:
    """Run pinned Legis ``report.py`` and return ``report.json`` or ``part.json``.

    ``paths`` are absolute source roots in exactly ``manifest['cards']`` order.
    ``modules`` maps card names to module paths relative to each source root;
    an optional ``ROOT`` mapping overrides the assembled root module list.
    Tests are taken from ``work/tests/<card>`` and ``work/tests/ROOT``.
    """
    root = Path(work).expanduser().resolve()
    cards = manifest.get("cards")
    crossings = manifest.get("crossings")
    script = Path((frame.get("script") or {}).get("path", "")).expanduser().resolve()
    if not isinstance(cards, list) or not all(isinstance(n, str) for n in cards):
        raise NativeReportError("manifest.cards must be an ordered list of names")
    if not isinstance(crossings, list):
        raise NativeReportError("manifest.crossings must be a list")
    if len(paths) != len(cards):
        raise NativeReportError(f"paths has {len(paths)} entries for {len(cards)} manifest cards")
    if not script.is_file():
        raise NativeReportError(f"pinned Legis report.py is absent: {script}")
    if not isinstance(modules, dict):
        raise NativeReportError("modules must map feature names to module paths")

    source_roots = [Path(p).expanduser().resolve() for p in paths]
    for card, source in zip(cards, source_roots):
        if not source.is_dir():
            raise NativeReportError(f"source folder for {card} is absent: {source}")
    report_dir = root / "report"
    report_dir.mkdir(parents=True, exist_ok=True)
    tests_root = root / "tests"
    spec = (frame.get("spec") or (frame.get("slice") or {}).get("path"))
    if spec is not None and not Path(spec).expanduser().is_file():
        raise NativeReportError(f"report spec path is absent: {spec}")

    incoming: dict[str, list[str]] = {name: [] for name in cards}
    edges: list[list[str]] = []
    for crossing in crossings:
        if not isinstance(crossing, dict) or not isinstance(crossing.get("from"), str) or not isinstance(crossing.get("to"), str):
            raise NativeReportError(f"malformed manifest crossing: {crossing!r}")
        source, target = crossing["from"], crossing["to"]
        if source not in incoming or target not in incoming:
            raise NativeReportError(f"crossing names an absent card: {source}->{target}")
        edges.append([source, target])
        incoming[target].append(source)

    features: list[dict[str, Any]] = []
    for card, source in zip(cards, source_roots):
        feature = {
            "name": card,
            "tests": str(tests_root / card),
            "source": [str(source)],
            "modules": [_source_path(m, source) for m in _module_list(modules.get(card))],
            "after": incoming[card],
        }
        if spec:
            feature["spec"] = str(Path(spec).expanduser().resolve())
        slice_lines = (frame.get("slice") or {}).get("lines") or []
        if slice_lines:
            feature["keys"] = [entry[-1] for entry in slice_lines if isinstance(entry, (list, tuple)) and entry]
        born = frame.get("born") or {}
        if card in born:
            feature["born"] = str(born[card])
        features.append(feature)

    root_modules = _module_list(modules.get("ROOT"))
    if not root_modules:
        for card, source in zip(cards, source_roots):
            root_modules.extend(_source_path(m, source) for m in _module_list(modules.get(card)))
    root_feature: dict[str, Any] = {
        "name": "ROOT",
        "tests": str(tests_root / "ROOT"),
        "source": [str(path) for path in source_roots],
        "modules": root_modules,
        "after": list(cards),
    }
    if spec:
        root_feature["spec"] = str(Path(spec).expanduser().resolve())
    born = frame.get("born") or {}
    if "ROOT" in born:
        root_feature["born"] = str(born["ROOT"])
    features.append(root_feature)

    tombstone_value = manifest.get("tombstones")
    tombstones = Path(tombstone_value).expanduser() if tombstone_value else report_dir / "tombstones"
    if not tombstones.is_absolute():
        tombstones = root / tombstones
    tombstones = tombstones.resolve()
    plan: dict[str, Any] = {
        "features": features,
        "edges": edges,
        "changes": frame.get("changes") or [],
        "advisories": frame.get("advisories") if isinstance(frame.get("advisories"), list) else [],
        "tombstones": str(tombstones),
    }
    plan_path = report_dir / "plan.json"
    plan_path.write_text(json.dumps(plan, indent=2, sort_keys=True), encoding="utf-8")

    args = [sys.executable, "-B", str(script), str(plan_path), "--out", str(report_dir),
            "--tombstones", str(tombstones)]
    only = _only_names(frame, cards)
    if only is not None:
        args.extend(("--only", ",".join(only)))
    timeout = frame.get("timeout")
    if timeout is None:
        timeout = 1800
    try:
        completed = subprocess.run(args, cwd=script.parent, capture_output=True, text=True,
                                   encoding="utf-8", errors="replace", timeout=float(timeout), check=False)
    except subprocess.TimeoutExpired as exc:
        (report_dir / "stdout.txt").write_text(exc.stdout or "", encoding="utf-8")
        (report_dir / "stderr.txt").write_text(exc.stderr or "", encoding="utf-8")
        (report_dir / "command.json").write_text(json.dumps(args, indent=2), encoding="utf-8")
        raise NativeReportError(f"Legis report timed out after {timeout} seconds; artifacts are in {report_dir}") from exc
    (report_dir / "stdout.txt").write_text(completed.stdout, encoding="utf-8")
    (report_dir / "stderr.txt").write_text(completed.stderr, encoding="utf-8")
    (report_dir / "command.json").write_text(json.dumps(args, indent=2), encoding="utf-8")

    artifact = report_dir / ("part.json" if only is not None else "report.json")
    if completed.returncode not in (0, 2):
        raise NativeReportError(
            f"Legis report exited {completed.returncode}; stdout/stderr and plan preserved in {report_dir}"
        )
    if not artifact.is_file():
        raise NativeReportError(f"Legis report produced no {artifact.name}; artifacts preserved in {report_dir}")
    try:
        return json.loads(artifact.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise NativeReportError(f"Legis report artifact is unreadable: {artifact}: {exc}") from exc

