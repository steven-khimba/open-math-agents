#!/usr/bin/env python3
"""One-shot whole-parent probe using independently audited adaptive counting."""

from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path
import psutil
from subprocess import PIPE
import sys
from time import monotonic, sleep

if sys.flags.optimize != 0:
    raise RuntimeError("whole-parent adaptive rank-count probe refuses optimised Python")

DIRECTORY = Path(__file__).resolve().parent
ADAPTIVE_PATH = DIRECTORY / "erdos1052-smooth-mitm-adaptive-rank-count-new.py"
BASE_PROBE_PATH = DIRECTORY / "erdos1052-a55-whole-parent-rank-count-feasibility-new-probe.py"
ADAPTIVE_SHA256 = "57de133da61aecf0d0bbcda8c38d03147e1f13e9068f05c2dba287180694c798"
BASE_PROBE_SHA256 = "e5e06feec05c49383cb9e2a9d28a3435ad7840fad880bd7c5936eb0e321a01f3"
SCHEMA = "erdos1052-a55-whole-parent-adaptive-rank-count-feasibility-v1"


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def canonical_bytes(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=True, allow_nan=False).encode("ascii")


def digest(value):
    return sha256(canonical_bytes(value)).hexdigest()


def file_sha(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def load_pinned(name, path, expected):
    require(file_sha(path) == expected, f"pinned input changed: {path.name}")
    specification = spec_from_file_location(name, path)
    require(specification is not None and specification.loader is not None,
            f"cannot load {path.name}")
    module = module_from_spec(specification)
    specification.loader.exec_module(module)
    return module


def adaptive_inputs(base_probe):
    base_replay, keywords = base_probe.inputs()
    keywords = dict(keywords)
    keywords["source_pins"] = {
        **keywords["source_pins"],
        "adaptive_module_sha256": ADAPTIVE_SHA256,
        "base_stream_module_sha256": base_probe.STREAM_SHA256,
        "failed_count_probe_sha256": BASE_PROBE_SHA256,
    }
    return base_replay, keywords


def worker():
    adaptive = load_pinned("whole_parent_adaptive", ADAPTIVE_PATH,
                           ADAPTIVE_SHA256)
    base_probe = load_pinned("adaptive_base_probe", BASE_PROBE_PATH,
                             BASE_PROBE_SHA256)
    _, keywords = adaptive_inputs(base_probe)
    began = monotonic()
    try:
        decision = adaptive.count_interval_adaptive(**keywords)
    except adaptive.base.QuotaExceeded as error:
        result = {"status": "incomplete-quota", "quota": str(error),
                  "count_complete": False, "rows_materialised": 0}
    except MemoryError:
        result = {"status": "incomplete-memory", "quota": "worker MemoryError",
                  "count_complete": False, "rows_materialised": 0}
    else:
        result = {"status": "complete", "count_complete": True,
                  "rows_materialised": 0, "decision": decision}
    result["worker_seconds"] = monotonic() - began
    print(canonical_bytes(result).decode("ascii"))


def parent():
    adaptive = load_pinned("adaptive_parent", ADAPTIVE_PATH, ADAPTIVE_SHA256)
    base_probe = load_pinned("adaptive_parent_base", BASE_PROBE_PATH,
                             BASE_PROBE_SHA256)
    base_replay, keywords = adaptive_inputs(base_probe)
    saved = load_pinned("adaptive_parent_saved", base_replay.SAVED_PATH,
                        base_replay.SAVED_SHA256)
    transitive_before = {
        **{path: file_sha(path) for path in saved.PINS},
        base_replay.SAVED_PATH: file_sha(base_replay.SAVED_PATH),
        base_replay.CURSOR_PATH: file_sha(base_replay.CURSOR_PATH),
    }
    require(all(transitive_before[path] == expected
                for path, expected in saved.PINS.items()),
            "saved dependency changed")
    bundle_before = saved.snapshot_bundle(saved.BRANCH_ROOT)
    require(psutil.__version__ == base_probe.PSUTIL_VERSION,
            "psutil version changed")
    began = monotonic()
    process = psutil.Popen(
        [sys.executable, str(Path(__file__).resolve()), "--worker"],
        stdout=PIPE, stderr=PIPE, text=True)
    deadline = began + base_probe.OUTER_TIMEOUT_SECONDS
    peak_rss, forced = 0, None
    while True:
        try:
            rss = process.memory_info().rss + sum(
                child.memory_info().rss
                for child in process.children(recursive=True))
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            if process.poll() is not None:
                break
            forced = ("incomplete-monitor",
                      "worker or descendant RSS measurement unavailable")
            process.kill()
            break
        peak_rss = max(peak_rss, rss)
        if process.poll() is not None:
            break
        if rss > base_probe.MEMORY_LIMIT_BYTES:
            forced = ("incomplete-memory", "512 MiB monitored RSS ceiling")
            process.kill()
            break
        if monotonic() >= deadline:
            forced = ("incomplete-timeout", "outer 60-second timeout")
            process.kill()
            break
        sleep(base_probe.POLL_SECONDS)
    stdout, stderr = process.communicate()
    if forced is None:
        require(process.returncode == 0, "worker failed: " + stderr[-2000:])
        require(len(stdout.encode("utf-8"))
                <= base_probe.LIMITS["max_artifact_bytes"],
                "worker output exceeds artifact quota")
        worker_result = json.loads(stdout)
    else:
        worker_result = {"status": forced[0], "quota": forced[1],
                         "count_complete": False, "rows_materialised": 0}
    observed_seconds = monotonic() - began
    require(observed_seconds <= base_probe.OUTER_TIMEOUT_SECONDS + 1.0,
            "outer timeout enforcement overran unexpectedly")
    require(worker_result.get("rows_materialised") == 0,
            "adaptive count materialised rows")
    require(transitive_before == {
        **{path: file_sha(path) for path in saved.PINS},
        base_replay.SAVED_PATH: file_sha(base_replay.SAVED_PATH),
        base_replay.CURSOR_PATH: file_sha(base_replay.CURSOR_PATH),
    }, "saved dependency changed during adaptive probe")
    require(saved.snapshot_bundle(saved.BRANCH_ROOT) == bundle_before,
            "saved branch/cache bundle changed during adaptive probe")
    result = {
        "schema": SCHEMA,
        "scope": "saved-next-unexamined-through-terminal-colex-vector-inclusive",
        "probe_script_sha256": file_sha(Path(__file__).resolve()),
        "source_pins": keywords["source_pins"],
        "limits": base_probe.LIMITS,
        "outer_timeout_seconds": base_probe.OUTER_TIMEOUT_SECONDS,
        "memory_limit_bytes": base_probe.MEMORY_LIMIT_BYTES,
        "memory_limit_semantics": "parent-monitored-worker-rss-kill-threshold",
        "memory_limit_scope": "count-worker-plus-all-recursive-descendants",
        "memory_poll_seconds": base_probe.POLL_SECONDS,
        "peak_observed_rss_bytes": peak_rss,
        "observed_parent_seconds": observed_seconds,
        "worker_returncode": process.returncode,
        "worker_result": worker_result,
        "rows_materialised": 0, "streaming_started": False,
        "production_branch_or_cache_mutated": False,
        "prior_failed_artifact_preserved": True,
    }
    result["digest"] = digest(result)
    print(canonical_bytes(result).decode("ascii"))


if __name__ == "__main__":
    if sys.argv[1:] == ["--worker"]:
        worker()
    else:
        require(not sys.argv[1:], "unexpected arguments")
        parent()
