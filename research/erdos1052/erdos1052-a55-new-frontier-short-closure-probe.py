#!/usr/bin/env python3
"""Bounded read-only probe for another short complete a55 frontier closure."""

if not __debug__:
    raise RuntimeError("new frontier short-closure probe refuses optimised Python")

from copy import deepcopy
from hashlib import sha256
import json
from math import prod
from pathlib import Path
import resource
from runpy import run_path
import signal
from subprocess import PIPE, Popen, run
import sys
from time import monotonic, sleep

from sympy import factorint


DIRECTORY = Path(__file__).resolve().parent
FRONTIER_PATH = (
    DIRECTORY / "checkpoints" /
    "a55-certified-derived-frontier-177-20261206-01.json"
)
FRONTIER_SHA256 = "c718787b4b3bf150ec3b5f300c8db986591b9d2262aa8f657a6245029cd6309f"
AUDIT_PATH = DIRECTORY / "erdos1052-a55-saved-head-terminal-audit-replay.py"
CLOSED_INDICES = {86, 144, 173, 176}
MAX_OPERATIONS = 30
MAX_FACTOR_INPUTS = 30
MAX_UNCACHED_FACTOR_BITS = 96
WORKER_WALL_SECONDS = 35
WORKER_CPU_SECONDS = 40
WORKER_RESIDENT_KIB = 2 * 1024**2
SEARCH_WALL_SECONDS = 5


def file_sha(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def canonical_digest(value):
    return sha256(json.dumps(
        value, sort_keys=True, separators=(",", ":"), ensure_ascii=True,
        allow_nan=False,
    ).encode("ascii")).hexdigest()


def worker(index):
    assert file_sha(FRONTIER_PATH) == FRONTIER_SHA256
    frontier = json.loads(FRONTIER_PATH.read_text(encoding="ascii"))
    start = deepcopy(frontier["derived_frontier"]["items"][index])
    assert index not in CLOSED_INDICES

    audit = run_path(str(AUDIT_PATH))
    before_bundle = audit["snapshot_bundle"](audit["BRANCH_ROOT"])
    module = audit["load_branch_module"]()
    branch, origin, store_manifest, _source_state = audit["replay_head"](module)
    audit["validate_expected_head"](
        module, branch, origin, store_manifest,
        file_sha(audit["LIVE_ROOT"] / "cache.json"),
    )

    factor_inputs = {}

    def exact_factors(value):
        if value in factor_inputs:
            return factor_inputs[value]
        if value.bit_length() > MAX_UNCACHED_FACTOR_BITS:
            raise RuntimeError(f"factor_bit_cap:{value.bit_length()}")
        if len(factor_inputs) >= MAX_FACTOR_INPUTS:
            raise RuntimeError("factor_input_cap")
        factors = tuple(sorted(
            (int(prime), int(exponent))
            for prime, exponent in factorint(value).items()
        ))
        assert prod(prime**exponent for prime, exponent in factors) == value
        factor_inputs[value] = factors
        return factors

    functions = dict(module.v3.core.GENERIC)
    functions["certified_factors"] = exact_factors
    helper_globals = functions["upper_bound"].__globals__
    supplier = getattr(
        functions["supplier_congruence"], "__wrapped__",
        functions["supplier_congruence"],
    )
    assert helper_globals is supplier.__globals__
    old_callback = helper_globals.get("certified_factors")
    helper_globals["certified_factors"] = exact_factors
    runtime = module.v3.core.Runtime(origin["case"], functions=functions)

    trace = []
    work = [start]
    old_alarm_handler = signal.getsignal(signal.SIGALRM)

    def search_timeout(_signum, _frame):
        raise RuntimeError("search_wall_timeout")

    signal.signal(signal.SIGALRM, search_timeout)
    signal.setitimer(signal.ITIMER_REAL, SEARCH_WALL_SECONDS)
    try:
        while work:
            if len(trace) >= MAX_OPERATIONS:
                raise RuntimeError("operation_cap")
            item = work[0]
            result = (
                module.v3.core.prepare_state(item, runtime)
                if item["kind"] == "state"
                else module.v3.core.process_candidate(item, runtime)
            )
            outcome = result["outcome"]
            trace.append((
                item["kind"], item["state"]["id"], outcome["kind"],
                outcome.get("reason"), outcome.get("row"),
            ))
            work = result["replacement"] + work[1:]
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
        signal.signal(signal.SIGALRM, old_alarm_handler)
        if old_callback is None:
            helper_globals.pop("certified_factors", None)
        else:
            helper_globals["certified_factors"] = old_callback

    assert audit["snapshot_bundle"](audit["BRANCH_ROOT"]) == before_bundle
    result = {
        "index": index,
        "status": "closed",
        "source_kind": start["kind"],
        "source_id": start["state"]["id"],
        "source_sha256": canonical_digest(start),
        "operations": len(trace),
        "factor_inputs": len(factor_inputs),
        "max_factor_bits": max(map(int.bit_length, factor_inputs), default=0),
        "trace": trace,
    }
    print(json.dumps(result, sort_keys=True, separators=(",", ":")))


def limit_worker():
    resource.setrlimit(
        resource.RLIMIT_CPU, (WORKER_CPU_SECONDS, WORKER_CPU_SECONDS + 1))


def wait_bounded(process):
    started = monotonic()
    peak_rss = 0
    while process.poll() is None:
        elapsed = monotonic() - started
        if elapsed >= WORKER_WALL_SECONDS:
            process.kill()
            process.communicate()
            return None, None, "wall_timeout", peak_rss
        rss_probe = run(
            ["/bin/ps", "-o", "rss=", "-p", str(process.pid)],
            stdout=PIPE, stderr=PIPE, text=True, timeout=1, check=False,
        )
        if rss_probe.returncode == 0 and rss_probe.stdout.strip():
            peak_rss = max(peak_rss, int(rss_probe.stdout.strip()))
            if peak_rss > WORKER_RESIDENT_KIB:
                process.kill()
                process.communicate()
                return None, None, "resident_memory_cap", peak_rss
        sleep(0.05)
    stdout, stderr = process.communicate()
    return stdout, stderr, None, peak_rss


def controller(indices):
    for index in indices:
        if index in CLOSED_INDICES:
            continue
        command = [sys.executable, str(Path(__file__).resolve()), "--worker", str(index)]
        process = Popen(
            command, stdout=PIPE, stderr=PIPE, text=True,
            preexec_fn=limit_worker,
        )
        stdout, stderr, bounded_reason, peak_rss = wait_bounded(process)
        if bounded_reason is not None:
            print(json.dumps({
                "index": index, "status": "unknown", "reason": bounded_reason,
                "wall_seconds": WORKER_WALL_SECONDS,
                "peak_rss_kib": peak_rss,
            }, sort_keys=True))
            continue
        if process.returncode == 0:
            value = json.loads(stdout)
            value["peak_rss_kib"] = peak_rss
            print(json.dumps(value, sort_keys=True, separators=(",", ":")))
            continue
        last_line = stderr.strip().splitlines()[-1] if stderr.strip() else ""
        reason = (
            last_line.rsplit("RuntimeError: ", 1)[-1]
            if "RuntimeError: " in last_line else
            f"worker_exit_{process.returncode}"
        )
        print(json.dumps({
            "index": index, "status": "unknown", "reason": reason,
            "peak_rss_kib": peak_rss,
        }, sort_keys=True))


def main():
    if len(sys.argv) >= 3 and sys.argv[1] == "--worker":
        worker(int(sys.argv[2]))
        return
    assert len(sys.argv) >= 2, "provide frontier indices"
    controller([int(value) for value in sys.argv[1:]])


if __name__ == "__main__":
    main()
