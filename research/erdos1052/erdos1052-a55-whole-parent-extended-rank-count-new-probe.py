#!/usr/bin/env python3
"""One-shot 50-second whole-parent adaptive rank-count feasibility probe."""

from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path
import psutil
from subprocess import PIPE
import sys
from time import monotonic, sleep

if sys.flags.optimize != 0:
    raise RuntimeError("whole-parent extended rank-count probe refuses optimised Python")

DIRECTORY = Path(__file__).resolve().parent
EXTENDED_PATH = DIRECTORY / "erdos1052-smooth-mitm-adaptive-rank-count-extended-new.py"
BASE_PROBE_PATH = DIRECTORY / "erdos1052-a55-whole-parent-rank-count-feasibility-new-probe.py"
INITIAL_FAILED_ARTIFACT_PATH = DIRECTORY / "erdos1052-a55-whole-parent-rank-count-feasibility-new-artifact.json"
ADAPTIVE_FAILED_ARTIFACT_PATH = DIRECTORY / "erdos1052-a55-whole-parent-adaptive-rank-count-new-artifact.json"
EXTENDED_SHA256 = "ca23de8e364c815ab5e1cb3d871411cbbf66312ff4844c7b2eb2e96c90414cb2"
BASE_PROBE_SHA256 = "e5e06feec05c49383cb9e2a9d28a3435ad7840fad880bd7c5936eb0e321a01f3"
SCHEMA = "erdos1052-a55-whole-parent-extended-rank-count-feasibility-v1"
OPERATION_SECONDS = 50.0
OUTER_TIMEOUT_SECONDS = 90.0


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


def extended_inputs(extended, base_probe):
    base_replay, keywords = base_probe.inputs()
    keywords = dict(keywords)
    keywords["source_pins"] = {
        **keywords["source_pins"],
        "extended_module_sha256": EXTENDED_SHA256,
        "adaptive_module_sha256": extended.ADAPTIVE_SHA256,
        "base_stream_module_sha256": extended.adaptive.BASE_SHA256,
        "initial_failed_probe_sha256": BASE_PROBE_SHA256,
    }
    return base_replay, keywords


def worker():
    extended = load_pinned("whole_parent_extended", EXTENDED_PATH,
                           EXTENDED_SHA256)
    base_probe = load_pinned("extended_base_probe", BASE_PROBE_PATH,
                             BASE_PROBE_SHA256)
    _, keywords = extended_inputs(extended, base_probe)
    began = monotonic()
    try:
        decision = extended.count_interval_extended(
            **keywords, operation_seconds=OPERATION_SECONDS)
    except extended.ExtendedQuotaExceeded as error:
        result = {
            "status": "incomplete-quota", "quota": str(error),
            "count_complete": False, "rows_materialised": 0,
            "progress": error.progress,
        }
    except MemoryError:
        result = {"status": "incomplete-memory", "quota": "worker MemoryError",
                  "count_complete": False, "rows_materialised": 0}
    else:
        result = {"status": "complete", "count_complete": True,
                  "rows_materialised": 0, "decision": decision}
    result["worker_seconds"] = monotonic() - began
    print(canonical_bytes(result).decode("ascii"))


def kill_process_tree(process):
    try:
        descendants = process.children(recursive=True)
    except (psutil.NoSuchProcess, psutil.AccessDenied):
        descendants = []
    for descendant in reversed(descendants):
        try:
            descendant.kill()
        except psutil.NoSuchProcess:
            pass
    try:
        process.kill()
    except psutil.NoSuchProcess:
        pass


def parent():
    extended = load_pinned("extended_parent", EXTENDED_PATH, EXTENDED_SHA256)
    base_probe = load_pinned("extended_parent_base", BASE_PROBE_PATH,
                             BASE_PROBE_SHA256)
    base_replay, keywords = extended_inputs(extended, base_probe)
    saved = load_pinned("extended_parent_saved", base_replay.SAVED_PATH,
                        base_replay.SAVED_SHA256)
    direct_paths = (
        Path(__file__).resolve(), EXTENDED_PATH, extended.ADAPTIVE_PATH,
        extended.adaptive.BASE_PATH, BASE_PROBE_PATH, base_probe.BASE_PATH,
        base_probe.SELECTIVE_ARTIFACT_PATH,
    )
    direct_before = {path: file_sha(path) for path in direct_paths}
    require(direct_before[EXTENDED_PATH] == EXTENDED_SHA256
            and direct_before[BASE_PROBE_PATH] == BASE_PROBE_SHA256,
            "direct algorithm-chain pin changed")
    failed_artifacts_before = {
        INITIAL_FAILED_ARTIFACT_PATH: file_sha(INITIAL_FAILED_ARTIFACT_PATH),
        ADAPTIVE_FAILED_ARTIFACT_PATH: file_sha(ADAPTIVE_FAILED_ARTIFACT_PATH),
    }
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
    deadline = began + OUTER_TIMEOUT_SECONDS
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
            kill_process_tree(process)
            break
        peak_rss = max(peak_rss, rss)
        if process.poll() is not None:
            break
        if rss > base_probe.MEMORY_LIMIT_BYTES:
            forced = ("incomplete-memory", "512 MiB monitored RSS ceiling")
            kill_process_tree(process)
            break
        if monotonic() >= deadline:
            forced = ("incomplete-timeout", "outer 90-second timeout")
            kill_process_tree(process)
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
    require(observed_seconds <= OUTER_TIMEOUT_SECONDS + 1.0,
            "outer timeout enforcement overran unexpectedly")
    require(worker_result.get("rows_materialised") == 0,
            "extended count materialised rows")
    allowed_statuses = {
        "complete", "incomplete-quota", "incomplete-memory",
        "incomplete-timeout", "incomplete-monitor",
    }
    require(worker_result.get("status") in allowed_statuses,
            "worker returned an unknown status")
    require(worker_result.get("count_complete")
            is (worker_result.get("status") == "complete"),
            "worker status/count completeness mismatch")
    if worker_result["status"] == "complete":
        decision = worker_result.get("decision")
        require(isinstance(decision, dict), "complete worker lacks decision")
        expected_digest = digest({key: value for key, value in decision.items()
                                  if key != "digest"})
        require(decision.get("digest") == expected_digest
                and decision.get("schema") == extended.SCHEMA
                and decision.get("algorithm") == extended.ALGORITHM
                and decision.get("source_pins") == keywords["source_pins"]
                and decision.get("operation_seconds") == OPERATION_SECONDS
                and decision.get("base_limits") == base_probe.LIMITS
                and decision.get("vectors_materialised") is False
                and decision.get("cursor_gcd_count") is None
                and decision.get("acceptance_gcd_count") is None
                and decision.get("complete") is True,
                "complete decision provenance or semantics mismatch")
    elif worker_result["status"] == "incomplete-quota":
        progress = worker_result.get("progress")
        require(isinstance(progress, dict)
                and progress.get("status") == "incomplete-quota"
                and progress.get("quota") == worker_result.get("quota")
                and progress.get("count_complete") is False
                and progress.get("complete") is False
                and progress.get("coverage") == "completed-disjoint-leaves-only"
                and progress.get("counts_are_lower_bounds") is True
                and progress.get("frontier_resumable_from_this_record") is False
                and progress.get("extended_module_sha256") == EXTENDED_SHA256
                and progress.get("adaptive_module_sha256")
                == extended.ADAPTIVE_SHA256
                and progress.get("base_stream_module_sha256")
                == extended.adaptive.BASE_SHA256
                and progress.get("source_pins") == keywords["source_pins"]
                and progress.get("base_limits") == base_probe.LIMITS
                and progress.get("operation_seconds") == OPERATION_SECONDS,
                "incomplete worker lacks truthful bound progress")
    require(transitive_before == {
        **{path: file_sha(path) for path in saved.PINS},
        base_replay.SAVED_PATH: file_sha(base_replay.SAVED_PATH),
        base_replay.CURSOR_PATH: file_sha(base_replay.CURSOR_PATH),
    }, "saved dependency changed during extended probe")
    require(saved.snapshot_bundle(saved.BRANCH_ROOT) == bundle_before,
            "saved branch/cache bundle changed during extended probe")
    require(direct_before == {path: file_sha(path) for path in direct_paths},
            "direct algorithm-chain input changed during extended probe")
    require(failed_artifacts_before == {
        INITIAL_FAILED_ARTIFACT_PATH: file_sha(INITIAL_FAILED_ARTIFACT_PATH),
        ADAPTIVE_FAILED_ARTIFACT_PATH: file_sha(ADAPTIVE_FAILED_ARTIFACT_PATH),
    }, "prior failed artifact changed during extended probe")
    result = {
        "schema": SCHEMA,
        "scope": "saved-next-unexamined-through-terminal-colex-vector-inclusive",
        "probe_script_sha256": file_sha(Path(__file__).resolve()),
        "source_pins": keywords["source_pins"],
        "base_limits": base_probe.LIMITS,
        "operation_seconds": OPERATION_SECONDS,
        "outer_timeout_seconds": OUTER_TIMEOUT_SECONDS,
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
        "prior_failed_artifacts_preserved": True,
    }
    result["digest"] = digest(result)
    print(canonical_bytes(result).decode("ascii"))


if __name__ == "__main__":
    if sys.argv[1:] == ["--worker"]:
        worker()
    else:
        require(not sys.argv[1:], "unexpected arguments")
        parent()
