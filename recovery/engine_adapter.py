"""Run Horus's bound mechanical and engine tools without replacing their work.

This module is a bridge adapter, not a model/agent implementation. Operators
without ``frame['tool']`` (including ``examiner.independent``) must go through
the bridge's normal recipient handoff and must not be sent here.

Required bridge inputs are explicit so the adapter cannot quietly invent a
specification path, language, import path or test directory:

    execute(frame, own_dir=..., spec=..., language=..., paths=...,
            tests_dir=..., active=..., stop=...)

The script path is taken from the bound frame. The bridge is responsible for
verifying the pinned dependency tree before dispatch, as Horus does at bind.
"""
from __future__ import annotations

import json
import os
import runpy
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Any, Callable, Mapping, Sequence


class AdapterError(RuntimeError):
    """The real bound tool could not be invoked or returned unusable evidence."""


def _required_path(value: str | os.PathLike[str] | None, label: str) -> Path:
    if value is None or not str(value):
        raise AdapterError(f"missing bridge input: {label}")
    return Path(value).expanduser().resolve()


def _scope_node(scope: str) -> str:
    """The engine node name used by test_small_app's real-engine protocol."""
    return scope.partition(":")[2] or "ROOT"


def _jsonable_frame(frame: Mapping[str, Any]) -> dict[str, Any]:
    """Copy only documented engine-job additions; do not serialize the whole host frame."""
    return {key: frame[key] for key in
            ("emit", "rows", "picks", "pick", "filled", "ruled_out") if key in frame}


def _run_engine(
    frame: Mapping[str, Any], *, own_dir: Path, spec: str | os.PathLike[str],
    language: str, paths: Sequence[str | os.PathLike[str]],
    tests_dir: Path, timeout: float | None,
) -> dict[str, Any]:
    script = _required_path((frame.get("script") or {}).get("path"), "frame.script.path")
    if not script.is_file():
        raise AdapterError(f"pinned engine script is absent: {script}")
    if not frame.get("emit"):
        raise AdapterError("engine frame has no emit operator")
    own_dir.mkdir(parents=True, exist_ok=True)
    own_dir = own_dir.resolve()
    import_paths = [str(_required_path(p, "paths entry")) for p in paths]
    payload = dict(
        _jsonable_frame(frame),
        node=_scope_node(str(frame.get("scope", "ROOT"))),
        out=str(own_dir),
        spec=str(spec),
        language=language,
        paths=import_paths,
        tests=str(tests_dir.resolve()),
    )
    try:
        encoded = json.dumps(payload, sort_keys=True, ensure_ascii=False)
    except (TypeError, ValueError) as exc:
        raise AdapterError(f"engine job is not JSON serializable: {exc}") from exc

    job_path: Path | None = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w", encoding="utf-8", suffix=".json", prefix="horus-engine-",
            dir=own_dir, delete=False,
        ) as job:
            job.write(encoded)
            job_path = Path(job.name)
        completed = subprocess.run(
            [sys.executable, "-B", str(script), str(job_path)],
            cwd=own_dir,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=timeout,
            check=False,
        )
    except subprocess.TimeoutExpired as exc:
        raise AdapterError(f"engine timed out after {timeout} seconds") from exc
    except OSError as exc:
        raise AdapterError(f"could not launch pinned engine: {exc}") from exc
    finally:
        if job_path is not None:
            job_path.unlink(missing_ok=True)

    lines = [line for line in completed.stdout.splitlines() if line.strip()]
    if not lines:
        detail = completed.stderr.strip() or f"engine exited {completed.returncode} without JSON"
        return {"value": None, "files": [], "error": detail[-600:]}
    try:
        said = json.loads(lines[-1])
    except json.JSONDecodeError as exc:
        detail = completed.stderr.strip() or f"invalid engine JSON: {exc}"
        return {"value": None, "files": [], "error": detail[-600:]}
    if not isinstance(said, dict):
        return {"value": said, "files": [], "error": "engine reply is not a JSON object"}
    if said.get("state") == "failed" or completed.returncode:
        return {"value": said, "files": [],
                "error": str(said.get("why") or completed.stderr.strip() or
                             f"engine exited {completed.returncode}")[-600:]}

    # Expose the engine's declared output files as absolute paths, as the Horus
    # adapter expects. Validate paths again at the receiving boundary.
    files: list[str] = []
    for relative in said.get("files") or []:
        path = Path(relative)
        target = (own_dir / path).resolve()
        if path.is_absolute() or not target.is_relative_to(own_dir):
            return {"value": said, "files": [],
                    "error": f"engine named an output outside its own folder: {relative}"}
        if not target.is_file():
            return {"value": said, "files": [],
                    "error": f"engine declared an output that is absent: {relative}"}
        files.append(str(target))
    for spot in said.get("open") or []:
        if isinstance(spot, dict) and spot.get("file"):
            spot_path = Path(spot["file"])
            if not spot_path.is_absolute():
                spot["file"] = str((own_dir / spot_path).resolve())
    return {"value": said, "files": files}


def execute(
    frame: Mapping[str, Any], *,
    own_dir: str | os.PathLike[str],
    spec: str | os.PathLike[str],
    language: str | None,
    paths: Sequence[str | os.PathLike[str]],
    tests_dir: str | os.PathLike[str],
    active: Callable[[str], Any] | None = None,
    stop: Callable[[], bool] | None = None,
    timeout: float | None = None,
) -> dict[str, Any]:
    """Execute one actual bound tool and return Horus's runner result shape.

    ``mechanical`` calls the pinned ``testgen/mechanical.py`` implementation's
    ``perform`` function. ``engine`` runs the pinned codegen or oracle compiler
    engine as a subprocess using the job contract from ``tests/test_small_app.py``.
    All other operator/recipient traffic is rejected here so the caller can
    send it through the ordinary bridge handoff.
    """
    tool = frame.get("tool")
    if tool not in ("mechanical", "engine", "english"):
        raise AdapterError(
            f"not a bound engine tool ({tool!r}); use the bridge's ordinary recipient handoff"
        )
    script = _required_path((frame.get("script") or {}).get("path"), "frame.script.path")
    if not script.is_file():
        raise AdapterError(f"pinned bound script is absent: {script}")
    own = _required_path(own_dir, "own_dir")
    tests = _required_path(tests_dir, "tests_dir")
    spec_path = _required_path(spec, "spec_file() path")
    if not spec_path.is_file():
        raise AdapterError(f"spec_file() path is absent: {spec_path}")
    resolved_paths = [_required_path(p, "paths entry") for p in paths]

    if tool == "engine":
        if not isinstance(language, str) or not language:
            raise AdapterError("missing bridge input: language")
        return _run_engine(frame, own_dir=own, spec=spec, language=language,
                           paths=resolved_paths, tests_dir=tests, timeout=timeout)

    if tool == "english":
        # Legis's CLI reads the spec argument as a file. Run the CLI itself in a
        # child interpreter so its unqualified imports (declarants, holes,
        # slices, contracts_gen) resolve only beside this pinned script.
        do = str(frame.get("do", ""))
        if do not in {"holes", "ask", "rows"}:
            raise AdapterError(f"unsupported Legis CLI step: {do!r}")
        folder = _required_path(frame.get("folder"), "frame.folder")
        args = [sys.executable, "-B", str(script), do, str(spec_path)]
        if do != "holes":
            feature = frame.get("feature")
            if not feature:
                raise AdapterError("missing frame.feature for Legis ask/rows")
            args.append(str(feature))
        args.append(str(folder))
        folder.mkdir(parents=True, exist_ok=True)
        out_path, err_path = folder / "stdout.txt", folder / "stderr.txt"
        try:
            with out_path.open("w", encoding="utf-8") as out, err_path.open("w", encoding="utf-8") as err:
                process = subprocess.Popen(args, cwd=folder, stdout=out, stderr=err)
                while process.poll() is None:
                    if active:
                        active("tool")
                    if stop and stop():
                        process.kill()
                        process.wait()
                        return {"value": None, "error": "it was cut off"}
                    if timeout is not None and process.poll() is None:
                        # The caller's deadline is enforced without changing
                        # Legis' command or manufacturing a partial result.
                        import time
                        started = getattr(process, "_horus_started", None)
                        if started is None:
                            process._horus_started = time.monotonic()
                        elif time.monotonic() - started > timeout:
                            process.kill()
                            process.wait()
                            return {"value": None, "error": f"Legis timed out after {timeout} seconds"}
                        time.sleep(0.05)
            stdout = out_path.read_text(encoding="utf-8", errors="replace")
            stderr = err_path.read_text(encoding="utf-8", errors="replace")
        except OSError as exc:
            raise AdapterError(f"could not launch pinned Legis CLI: {exc}") from exc
        if process.returncode:
            return {"value": None, "error": (stderr.strip() or f"Legis exited {process.returncode}")[-600:]}
        lines = [line for line in stdout.splitlines() if line.strip()]
        if not lines:
            return {"value": None, "error": "Legis produced no result"}
        return {"value": lines[-1]}

    # mechanical.py owns its subprocess lifecycle, its timeout/cut handling,
    # and its returned files. Load and call that real pinned implementation.
    try:
        namespace = runpy.run_path(str(script))
        perform = namespace.get("perform")
        if not callable(perform):
            raise AdapterError(f"mechanical script has no callable perform(): {script}")
        result = perform(dict(frame), str(tests), [str(p) for p in resolved_paths],
                         active or (lambda _kind: None), stop or (lambda: False))
    except AdapterError:
        raise
    except Exception as exc:
        raise AdapterError(f"mechanical runner raised {type(exc).__name__}: {exc}") from exc
    if not isinstance(result, dict):
        raise AdapterError("mechanical runner returned a non-object result")
    if result.get("error"):
        return result
    if frame.get("do") == "write":
        returned: list[str] = []
        for item in result.get("files") or []:
            path = Path(item).resolve()
            if not path.is_file():
                return {**result, "error": f"mechanical runner declared an absent test file: {path}"}
            returned.append(str(path))
        if not returned:
            return {**result, "error": "mechanical write returned no test files"}
        result = {**result, "files": returned}
    return result


