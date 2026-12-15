#!/usr/bin/env python3
"""Extended, still bounded, read-only probe for short a55 frontier closures."""

if not __debug__:
    raise RuntimeError("next frontier bounded probe refuses optimised Python")

import json
from pathlib import Path
import resource
from runpy import run_path
from subprocess import PIPE, Popen, run
import sys
from time import monotonic, sleep


DIRECTORY = Path(__file__).resolve().parent
BASE_PATH = DIRECTORY / "erdos1052-a55-new-frontier-short-closure-probe.py"
CLOSED_INDICES = {86, 144, 170, 171, 172, 173, 175, 176}
MAX_OPERATIONS = 250
MAX_FACTOR_INPUTS = 100
MAX_UNCACHED_FACTOR_BITS = 128
SEARCH_WALL_SECONDS = 20
WORKER_WALL_SECONDS = 30
WORKER_CPU_SECONDS = 35
WORKER_RESIDENT_KIB = 2 * 1024**2


def load_probe():
    probe = run_path(str(BASE_PATH))
    for name in (
        "MAX_OPERATIONS", "MAX_FACTOR_INPUTS", "MAX_UNCACHED_FACTOR_BITS",
        "SEARCH_WALL_SECONDS",
    ):
        probe["worker"].__globals__[name] = globals()[name]
    probe["worker"].__globals__["CLOSED_INDICES"] = CLOSED_INDICES
    return probe


def limit_worker():
    resource.setrlimit(
        resource.RLIMIT_CPU, (WORKER_CPU_SECONDS, WORKER_CPU_SECONDS + 1))


def worker(index):
    assert index not in CLOSED_INDICES
    load_probe()["worker"](index)


def controller(indices):
    for index in indices:
        if index in CLOSED_INDICES:
            continue
        process = Popen(
            [sys.executable, str(Path(__file__).resolve()), "--worker", str(index)],
            stdout=PIPE, stderr=PIPE, text=True, preexec_fn=limit_worker,
        )
        started = monotonic()
        peak_rss = 0
        reason = None
        while process.poll() is None:
            if monotonic() - started >= WORKER_WALL_SECONDS:
                reason = "worker_wall_timeout"
                process.kill()
                break
            rss = run(
                ["/bin/ps", "-o", "rss=", "-p", str(process.pid)],
                stdout=PIPE, stderr=PIPE, text=True, timeout=1, check=False,
            )
            if rss.returncode == 0 and rss.stdout.strip():
                peak_rss = max(peak_rss, int(rss.stdout.strip()))
            if peak_rss > WORKER_RESIDENT_KIB:
                reason = "resident_memory_cap"
                process.kill()
                break
            sleep(0.05)
        stdout, stderr = process.communicate()
        if process.returncode == 0:
            value = json.loads(stdout)
            value["peak_rss_kib"] = peak_rss
            print(json.dumps(value, sort_keys=True, separators=(",", ":")))
            continue
        if reason is None:
            last = stderr.strip().splitlines()[-1] if stderr.strip() else ""
            reason = last.rsplit("RuntimeError: ", 1)[-1] \
                if "RuntimeError: " in last else f"worker_exit_{process.returncode}"
        print(json.dumps({
            "index": index, "status": "unknown", "reason": reason,
            "peak_rss_kib": peak_rss,
        }, sort_keys=True))


if __name__ == "__main__":
    if len(sys.argv) >= 3 and sys.argv[1] == "--worker":
        worker(int(sys.argv[2]))
    else:
        assert len(sys.argv) >= 2, "provide frontier indices"
        controller([int(value) for value in sys.argv[1:]])
