#!/usr/bin/env python3
"""One-shot, read-only whole-parent rank-count feasibility probe.

The parent snapshots the saved branch bundle, then runs the count-only worker
under both an internal 10-second algorithm quota and an outer 60-second timeout.
The parent kills the worker if its resident set crosses 512 MiB.  The worker
never materialises rows.
"""

from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
import json
from math import prod
from pathlib import Path
import psutil
from subprocess import PIPE
import sys
from time import monotonic, sleep


if sys.flags.optimize != 0:
    raise RuntimeError("whole-parent rank-count probe refuses optimised Python")

DIRECTORY = Path(__file__).resolve().parent
STREAM_PATH = DIRECTORY / "erdos1052-smooth-mitm-colex-streaming-new.py"
BASE_PATH = DIRECTORY / "erdos1052-a55-saved-head-smooth-mitm-replay.py"
SELECTIVE_ARTIFACT_PATH = (
    DIRECTORY / "erdos1052-a55-saved-head-smooth-mitm-selective-artifact.json"
)
STREAM_SHA256 = "38160ba13749c4808ef11d6ce685d55581483139a7b63774191a97bce35c0e0c"
BASE_SHA256 = "c5dd395c43fd6f33d1aa9047446df457d7791a188bdb7830a5738c42f67d26fd"
SELECTIVE_ARTIFACT_SHA256 = (
    "98f95d8b82415d2324f96e59803c22e67babf403b614dd0565d57628b9428542"
)
SCHEMA = "erdos1052-a55-whole-parent-rank-count-feasibility-v1"
OUTER_TIMEOUT_SECONDS = 60
MEMORY_LIMIT_BYTES = 512 * 1024 * 1024
POLL_SECONDS = 0.01
PSUTIL_VERSION = "6.1.1"
LIMITS = {
    "max_factors": 64, "max_exponent": 512,
    "max_integer_bits": 8192, "max_count_bits": 8192,
    "max_boxes": 256, "max_half_states": 50_000,
    "max_chunk_rows": 25_000, "max_chunk_bytes": 8 * 1024 * 1024,
    "max_total_rows": 10_000_000,
    "max_total_output_bytes": 1024 * 1024 * 1024,
    "max_events": 200_000, "max_stack_nodes": 200_000,
    "max_partition_nodes_per_step": 1024,
    "max_seconds": 10.0, "max_artifact_bytes": 64 * 1024,
    "max_checkpoint_bytes": 1024 * 1024,
}
EXPECTED_ENDPOINT = (
    0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0,
    0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 1, 1,
)
REQUIRED = (
    (3, 11), (11, 4), (29, 1), (59, 2), (227, 1), (331, 1),
    (683, 1), (2971, 1), (4999, 1), (5393, 1), (25391, 1),
    (49391, 1), (41275621, 1), (48912491, 1), (7241830529, 1),
    (56089752671707511, 1), (43566774524335144948371487, 1),
    (39170694337062518001758950746875173, 1),
)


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


def terminal_vector(factors, smooth_limit):
    vector, value = [0] * len(factors), 1
    for index in reversed(range(len(factors))):
        base, maximum = factors[index]
        while vector[index] < maximum and value <= smooth_limit // base:
            vector[index] += 1
            value *= base
    return tuple(vector), value


def inputs():
    base = load_pinned("rank_count_base", BASE_PATH, BASE_SHA256)
    artifact = json.loads(SELECTIVE_ARTIFACT_PATH.read_text(encoding="ascii"))
    require(file_sha(SELECTIVE_ARTIFACT_PATH) == SELECTIVE_ARTIFACT_SHA256,
            "selective artifact pin changed")
    decision = artifact["decision"]
    endpoint, endpoint_product = terminal_vector(
        base.EXPECTED_FACTORS, decision["smooth_limit"])
    require(endpoint == EXPECTED_ENDPOINT and endpoint_product.bit_length() == 399,
            "whole-parent endpoint changed")
    return base, {
        "factors": base.EXPECTED_FACTORS,
        "smooth_limit": decision["smooth_limit"],
        "minimum_row": decision["row_interval"][0],
        "maximum_row": decision["row_interval"][1],
        "compulsory": prod(base_value for base_value, _ in REQUIRED),
        "forbidden": 4_555_915,
        "start_vector": base.START_VECTOR,
        "stop_vector": endpoint,
        "limits": LIMITS,
        "source_pins": {
            "stream_module_sha256": STREAM_SHA256,
            "base_replay_sha256": BASE_SHA256,
            "selective_artifact_sha256": SELECTIVE_ARTIFACT_SHA256,
        },
    }


def worker():
    stream = load_pinned("whole_parent_rank_count", STREAM_PATH, STREAM_SHA256)
    _, keywords = inputs()
    began = monotonic()
    try:
        decision, roots = stream.count_interval(**keywords)
    except stream.QuotaExceeded as error:
        result = {
            "status": "incomplete-quota", "quota": str(error),
            "count_complete": False, "rows_materialised": 0,
        }
    except MemoryError:
        result = {
            "status": "incomplete-memory", "quota": "worker MemoryError",
            "count_complete": False, "rows_materialised": 0,
        }
    else:
        result = {
            "status": "complete", "count_complete": True,
            "rows_materialised": 0, "decision": decision,
            "root_box_count": len(roots),
        }
    result["worker_seconds"] = monotonic() - began
    print(canonical_bytes(result).decode("ascii"))


def parent():
    require(file_sha(STREAM_PATH) == STREAM_SHA256, "stream module pin changed")
    require(file_sha(BASE_PATH) == BASE_SHA256, "base replay pin changed")
    require(file_sha(SELECTIVE_ARTIFACT_PATH) == SELECTIVE_ARTIFACT_SHA256,
            "selective artifact pin changed")
    base, keywords = inputs()
    saved = load_pinned("rank_count_saved", base.SAVED_PATH, base.SAVED_SHA256)
    transitive_before = {
        **{path: file_sha(path) for path in saved.PINS},
        base.SAVED_PATH: file_sha(base.SAVED_PATH),
        base.CURSOR_PATH: file_sha(base.CURSOR_PATH),
    }
    require(all(transitive_before[path] == expected
                for path, expected in saved.PINS.items()),
            "saved dependency changed")
    bundle_before = saved.snapshot_bundle(saved.BRANCH_ROOT)
    began = monotonic()
    require(psutil.__version__ == PSUTIL_VERSION, "psutil version changed")
    probe = psutil.Popen(
        [sys.executable, str(Path(__file__).resolve()), "--worker"],
        stdout=PIPE, stderr=PIPE, text=True)
    deadline = began + OUTER_TIMEOUT_SECONDS
    peak_rss = 0
    forced = None
    while True:
        try:
            rss = probe.memory_info().rss + sum(
                child.memory_info().rss for child in probe.children(recursive=True))
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            if probe.poll() is not None:
                break
            forced = ("incomplete-monitor",
                      "worker or descendant RSS measurement unavailable")
            probe.kill()
            break
        peak_rss = max(peak_rss, rss)
        if probe.poll() is not None:
            break
        if rss > MEMORY_LIMIT_BYTES:
            forced = ("incomplete-memory", "512 MiB monitored RSS ceiling")
            probe.kill()
            break
        if monotonic() >= deadline:
            forced = ("incomplete-timeout", "outer 60-second timeout")
            probe.kill()
            break
        sleep(POLL_SECONDS)
    stdout, stderr = probe.communicate()
    returncode = probe.returncode
    if forced is not None:
        worker_result = {
            "status": forced[0], "quota": forced[1],
            "count_complete": False, "rows_materialised": 0,
        }
    else:
        require(returncode == 0, "worker failed: " + stderr[-2000:])
        require(len(stdout.encode("utf-8")) <= LIMITS["max_artifact_bytes"],
                "worker output exceeds artifact quota")
        worker_result = json.loads(stdout)
    observed_seconds = monotonic() - began
    require(observed_seconds <= OUTER_TIMEOUT_SECONDS + 1.0,
            "outer timeout enforcement overran unexpectedly")
    require(worker_result.get("rows_materialised") == 0,
            "count-only worker materialised rows")
    require(transitive_before == {
        **{path: file_sha(path) for path in saved.PINS},
        base.SAVED_PATH: file_sha(base.SAVED_PATH),
        base.CURSOR_PATH: file_sha(base.CURSOR_PATH),
    }, "saved dependency changed during probe")
    require(saved.snapshot_bundle(saved.BRANCH_ROOT) == bundle_before,
            "saved branch/cache bundle changed during probe")
    result = {
        "schema": SCHEMA,
        "scope": "saved-next-unexamined-through-terminal-colex-vector-inclusive",
        "probe_script_sha256": file_sha(Path(__file__).resolve()),
        "source_pins": keywords["source_pins"],
        "start_vector": list(keywords["start_vector"]),
        "terminal_vector": list(keywords["stop_vector"]),
        "limits": LIMITS,
        "outer_timeout_seconds": OUTER_TIMEOUT_SECONDS,
        "memory_limit_bytes": MEMORY_LIMIT_BYTES,
        "memory_limit_semantics": "parent-monitored-worker-rss-kill-threshold",
        "memory_limit_scope": "count-worker-plus-all-recursive-descendants",
        "memory_poll_seconds": POLL_SECONDS,
        "peak_observed_rss_bytes": peak_rss,
        "observed_parent_seconds": observed_seconds,
        "worker_returncode": returncode,
        "worker_result": worker_result,
        "rows_materialised": 0,
        "streaming_started": False,
        "production_branch_or_cache_mutated": False,
    }
    result["digest"] = digest(result)
    print(canonical_bytes(result).decode("ascii"))


if __name__ == "__main__":
    if sys.argv[1:] == ["--worker"]:
        worker()
    else:
        require(not sys.argv[1:], "unexpected arguments")
        parent()
