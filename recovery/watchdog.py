"""Bound a Windows command and its complete process tree.

The child starts suspended, is assigned to a kill-on-close Windows Job Object,
then resumed. Standard handles, the current directory, and the environment are
inherited. Results are appended as JSON Lines to --log.
"""
from __future__ import annotations

import argparse
import hashlib
import ctypes
import json
import os
import subprocess
import sys
import time
from ctypes import wintypes
from datetime import datetime, timezone
from pathlib import Path


if os.name != "nt":
    raise SystemExit("watchdog.py requires Windows Job Objects")

kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
kernel32.CreateJobObjectW.restype = wintypes.HANDLE
kernel32.CreateJobObjectW.argtypes = [ctypes.c_void_p, wintypes.LPCWSTR]
kernel32.SetInformationJobObject.restype = wintypes.BOOL
kernel32.SetInformationJobObject.argtypes = [wintypes.HANDLE, ctypes.c_int, ctypes.c_void_p, wintypes.DWORD]
kernel32.CreateProcessW.restype = wintypes.BOOL
kernel32.CreateProcessW.argtypes = [wintypes.LPCWSTR, wintypes.LPWSTR, ctypes.c_void_p,
                                    ctypes.c_void_p, wintypes.BOOL, wintypes.DWORD, ctypes.c_void_p,
                                    wintypes.LPCWSTR, ctypes.c_void_p, ctypes.c_void_p]
kernel32.AssignProcessToJobObject.restype = wintypes.BOOL
kernel32.AssignProcessToJobObject.argtypes = [wintypes.HANDLE, wintypes.HANDLE]
kernel32.ResumeThread.restype = wintypes.DWORD
kernel32.ResumeThread.argtypes = [wintypes.HANDLE]
kernel32.WaitForSingleObject.restype = wintypes.DWORD
kernel32.WaitForSingleObject.argtypes = [wintypes.HANDLE, wintypes.DWORD]
kernel32.TerminateJobObject.restype = wintypes.BOOL
kernel32.TerminateJobObject.argtypes = [wintypes.HANDLE, wintypes.UINT]
kernel32.GetExitCodeProcess.restype = wintypes.BOOL
kernel32.GetExitCodeProcess.argtypes = [wintypes.HANDLE, ctypes.POINTER(wintypes.DWORD)]
kernel32.GetStdHandle.restype = wintypes.HANDLE
kernel32.GetStdHandle.argtypes = [wintypes.DWORD]
kernel32.CloseHandle.restype = wintypes.BOOL
kernel32.CloseHandle.argtypes = [wintypes.HANDLE]

CREATE_SUSPENDED = 0x00000004
STARTF_USESTDHANDLES = 0x00000100
JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE = 0x00002000
JobObjectExtendedLimitInformation = 9
WAIT_OBJECT_0 = 0
WAIT_TIMEOUT = 258
INFINITE = 0xFFFFFFFF
STD_INPUT_HANDLE = -10
STD_OUTPUT_HANDLE = -11
STD_ERROR_HANDLE = -12


class STARTUPINFOW(ctypes.Structure):
    _fields_ = [
        ("cb", wintypes.DWORD), ("lpReserved", wintypes.LPWSTR),
        ("lpDesktop", wintypes.LPWSTR), ("lpTitle", wintypes.LPWSTR),
        ("dwX", wintypes.DWORD), ("dwY", wintypes.DWORD),
        ("dwXSize", wintypes.DWORD), ("dwYSize", wintypes.DWORD),
        ("dwXCountChars", wintypes.DWORD), ("dwYCountChars", wintypes.DWORD),
        ("dwFillAttribute", wintypes.DWORD), ("dwFlags", wintypes.DWORD),
        ("wShowWindow", wintypes.WORD), ("cbReserved2", wintypes.WORD),
        ("lpReserved2", ctypes.POINTER(ctypes.c_byte)),
        ("hStdInput", wintypes.HANDLE), ("hStdOutput", wintypes.HANDLE),
        ("hStdError", wintypes.HANDLE),
    ]


class PROCESS_INFORMATION(ctypes.Structure):
    _fields_ = [("hProcess", wintypes.HANDLE), ("hThread", wintypes.HANDLE),
                ("dwProcessId", wintypes.DWORD), ("dwThreadId", wintypes.DWORD)]


class IO_COUNTERS(ctypes.Structure):
    _fields_ = [("ReadOperationCount", ctypes.c_ulonglong),
                ("WriteOperationCount", ctypes.c_ulonglong),
                ("OtherOperationCount", ctypes.c_ulonglong),
                ("ReadTransferCount", ctypes.c_ulonglong),
                ("WriteTransferCount", ctypes.c_ulonglong),
                ("OtherTransferCount", ctypes.c_ulonglong)]


class JOBOBJECT_BASIC_LIMIT_INFORMATION(ctypes.Structure):
    _fields_ = [("PerProcessUserTimeLimit", ctypes.c_longlong),
                ("PerJobUserTimeLimit", ctypes.c_longlong), ("LimitFlags", wintypes.DWORD),
                ("MinimumWorkingSetSize", ctypes.c_size_t), ("MaximumWorkingSetSize", ctypes.c_size_t),
                ("ActiveProcessLimit", wintypes.DWORD), ("Affinity", ctypes.c_size_t),
                ("PriorityClass", wintypes.DWORD), ("SchedulingClass", wintypes.DWORD)]


class JOBOBJECT_EXTENDED_LIMIT_INFORMATION(ctypes.Structure):
    _fields_ = [("BasicLimitInformation", JOBOBJECT_BASIC_LIMIT_INFORMATION),
                ("IoInfo", IO_COUNTERS), ("ProcessMemoryLimit", ctypes.c_size_t),
                ("JobMemoryLimit", ctypes.c_size_t), ("PeakProcessMemoryUsed", ctypes.c_size_t),
                ("PeakJobMemoryUsed", ctypes.c_size_t)]


def wincheck(ok: object, what: str) -> object:
    if not ok:
        raise ctypes.WinError(ctypes.get_last_error(), what)
    return ok


def handle(value: int) -> wintypes.HANDLE:
    return wintypes.HANDLE(value)


def start_job(command: list[str], cwd: str | None) -> tuple[int, int, int]:
    job = wincheck(kernel32.CreateJobObjectW(None, None), "CreateJobObjectW")
    info = JOBOBJECT_EXTENDED_LIMIT_INFORMATION()
    info.BasicLimitInformation.LimitFlags = JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE
    wincheck(kernel32.SetInformationJobObject(job, JobObjectExtendedLimitInformation,
                                               ctypes.byref(info), ctypes.sizeof(info)),
             "SetInformationJobObject")

    startup = STARTUPINFOW()
    startup.cb = ctypes.sizeof(startup)
    startup.dwFlags = STARTF_USESTDHANDLES
    startup.hStdInput = kernel32.GetStdHandle(STD_INPUT_HANDLE)
    startup.hStdOutput = kernel32.GetStdHandle(STD_OUTPUT_HANDLE)
    startup.hStdError = kernel32.GetStdHandle(STD_ERROR_HANDLE)
    process = PROCESS_INFORMATION()
    cmdline = ctypes.create_unicode_buffer(subprocess.list2cmdline(command))
    ok = kernel32.CreateProcessW(None, cmdline, None, None, True, CREATE_SUSPENDED,
                                 None, cwd, ctypes.byref(startup), ctypes.byref(process))
    if not ok:
        kernel32.CloseHandle(job)
        wincheck(ok, "CreateProcessW")
    try:
        wincheck(kernel32.AssignProcessToJobObject(job, process.hProcess), "AssignProcessToJobObject")
        wincheck(kernel32.ResumeThread(process.hThread) != 0xFFFFFFFF, "ResumeThread")
    except BaseException:
        kernel32.TerminateJobObject(job, 125)
        kernel32.CloseHandle(process.hThread)
        kernel32.CloseHandle(process.hProcess)
        kernel32.CloseHandle(job)
        raise
    kernel32.CloseHandle(process.hThread)
    return job, process.hProcess, int(process.dwProcessId)


def append_log(path: Path, event: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as stream:
        stream.write(json.dumps(event, sort_keys=True) + "\n")
        stream.flush()
        os.fsync(stream.fileno())


def signal_digest(path: Path | None) -> tuple[str, dict] | None:
    if path is None:
        return None
    try:
        raw = path.read_bytes()
        obj = json.loads(raw)
        if (isinstance(obj, dict) and obj.get("operator") == "horus.flash"
                and obj.get("verified") is True and isinstance(obj.get("ticket"), str)
                and isinstance(obj.get("evidence_sha256"), str)
                and len(obj["evidence_sha256"]) == 64 and isinstance(obj.get("evidence_path"), str)):
            evidence = Path(obj["evidence_path"]).read_bytes()
            if hashlib.sha256(evidence).hexdigest() != obj["evidence_sha256"]:
                return None
            return hashlib.sha256(raw).hexdigest(), obj
    except (OSError, ValueError, TypeError):
        pass
    return None


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seconds", required=True, type=float, help="wall deadline, 0 < seconds <= 86400")
    parser.add_argument("--log", required=True, type=Path, help="append-only JSONL outcome log")
    parser.add_argument("--progress-file", type=Path, help="file whose content/mtime changes show progress")
    parser.add_argument("--progress-seconds", type=float, help="stop after this many seconds without progress")
    parser.add_argument("--healing-signal", type=Path,
                        help="JSON signal with operator=horus.flash, ticket, evidence_path, evidence_sha256, verified=true")
    parser.add_argument("--healing-extension-seconds", type=float, default=30,
                        help="bounded extension for each distinct valid healing signal (default 30)")
    parser.add_argument("--max-healing-extensions", type=int, default=1,
                        help="maximum extensions (default 1, hard maximum 3)")
    parser.add_argument("command", nargs=argparse.REMAINDER)
    args = parser.parse_args(argv)
    command = args.command[1:] if args.command[:1] == ["--"] else args.command
    if not command:
        parser.error("provide a command after --")
    if not (0 < args.seconds <= 86400):
        parser.error("--seconds must be greater than 0 and at most 86400")
    if args.progress_seconds is not None and args.progress_seconds <= 0:
        parser.error("--progress-seconds must be greater than 0")
    if args.progress_seconds is not None and args.progress_file is None:
        parser.error("--progress-seconds requires --progress-file")
    if not (0 <= args.max_healing_extensions <= 3):
        parser.error("--max-healing-extensions must be between 0 and 3")
    if not (0 < args.healing_extension_seconds <= 60):
        parser.error("--healing-extension-seconds must be greater than 0 and at most 60")

    log = args.log.resolve()
    cwd = os.getcwd()
    started_wall = datetime.now(timezone.utc).isoformat()
    started = time.monotonic()
    job, proc, pid = start_job(command, cwd)
    deadline = started + args.seconds
    last_progress = time.monotonic()
    progress_stamp: tuple[int, int] | None = None
    used_signals: set[str] = set()
    extensions = 0
    timed_out = False
    timeout_reason = None
    try:
        append_log(log, {"event": "start", "at": started_wall, "pid": pid, "command": command,
                         "cwd": cwd, "seconds": args.seconds})
        while True:
            wait_result = kernel32.WaitForSingleObject(proc, 100)
            if wait_result == WAIT_OBJECT_0:
                break
            if wait_result != WAIT_TIMEOUT:
                wincheck(False, "WaitForSingleObject")
            now = time.monotonic()
            if args.progress_file is not None:
                try:
                    st = args.progress_file.stat()
                    stamp = (st.st_mtime_ns, st.st_size)
                except OSError:
                    stamp = None
                if stamp != progress_stamp:
                    progress_stamp = stamp
                    last_progress = now
                if args.progress_seconds is not None and now - last_progress > args.progress_seconds:
                    timed_out, timeout_reason = True, "progress_timeout"
                    break
            signal = signal_digest(args.healing_signal)
            if (signal and signal[0] not in used_signals and extensions < args.max_healing_extensions
                    and now >= deadline - min(5.0, args.healing_extension_seconds / 2)):
                used_signals.add(signal[0])
                extensions += 1
                deadline += args.healing_extension_seconds
                append_log(log, {"event": "healing_extension", "at": datetime.now(timezone.utc).isoformat(),
                                 "operator": signal[1]["operator"], "ticket": signal[1]["ticket"],
                                 "evidence_sha256": signal[1]["evidence_sha256"],
                                 "seconds": args.healing_extension_seconds, "extension": extensions})
            if now >= deadline:
                timed_out, timeout_reason = True, "wall_timeout"
                break
        if timed_out:
            kernel32.TerminateJobObject(job, 124)
            kernel32.WaitForSingleObject(proc, INFINITE)
        exit_code = wintypes.DWORD()
        wincheck(kernel32.GetExitCodeProcess(proc, ctypes.byref(exit_code)), "GetExitCodeProcess")
        elapsed = time.monotonic() - started
        outcome = 124 if timed_out else int(exit_code.value)
        append_log(log, {"event": "finish", "at": datetime.now(timezone.utc).isoformat(),
                         "pid": pid, "elapsed_seconds": round(elapsed, 3), "exit_code": outcome,
                         "timed_out": timed_out, "timeout_reason": timeout_reason,
                         "healing_extensions": extensions})
        return outcome
    finally:
        # KILL_ON_JOB_CLOSE also catches descendants left behind on any exceptional path.
        kernel32.CloseHandle(proc)
        kernel32.CloseHandle(job)


if __name__ == "__main__":
    raise SystemExit(main())
