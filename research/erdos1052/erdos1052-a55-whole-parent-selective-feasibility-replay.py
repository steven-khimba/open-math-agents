#!/usr/bin/env python3
"""Bounded read-only feasibility replay for the whole saved smooth1 suffix."""

from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
import json
from math import prod
from pathlib import Path
from subprocess import PIPE, run
import sys


if sys.flags.optimize != 0:
    raise RuntimeError("whole-parent selective feasibility refuses optimised Python")


DIRECTORY = Path(__file__).resolve().parent
SELECTIVE_PATH = DIRECTORY / "erdos1052-smooth-mitm-interval-selective.py"
BASE_REPLAY_PATH = DIRECTORY / "erdos1052-a55-saved-head-smooth-mitm-replay.py"
SELECTIVE_ARTIFACT_PATH = (
    DIRECTORY / "erdos1052-a55-saved-head-smooth-mitm-selective-artifact.json"
)
SELECTIVE_SHA256 = "90eff566d162b69a5645004dd711acebf6746279ffb9f2b7a34e39553095c020"
BASE_REPLAY_SHA256 = "c5dd395c43fd6f33d1aa9047446df457d7791a188bdb7830a5738c42f67d26fd"
SELECTIVE_ARTIFACT_SHA256 = (
    "98f95d8b82415d2324f96e59803c22e67babf403b614dd0565d57628b9428542"
)
SCHEMA = "erdos1052-a55-whole-parent-selective-feasibility-v1"
OPTIMISATION_PROBE_TIMEOUT_SECONDS = 5
EXPECTED_ERROR = "interval-result quota crossed"
LIMITS = {
    "max_factors": 64, "max_exponent": 512,
    "max_integer_bits": 8192, "max_count_bits": 8192,
    "max_boxes": 256, "max_half_states": 50_000,
    "max_interval_results": 25_000, "max_seconds": 10.0,
    "max_artifact_bytes": 64 * 1024,
}
EXPECTED_ENDPOINT = (
    0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0,
    0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 1, 1,
)


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def file_sha(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def canonical_bytes(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=True, allow_nan=False).encode("ascii")


def digest(value):
    return sha256(canonical_bytes(value)).hexdigest()


def load_pinned(name, path, expected):
    require(file_sha(path) == expected, f"pinned input changed: {path.name}")
    specification = spec_from_file_location(name, path)
    require(specification is not None and specification.loader is not None,
            f"cannot load {path.name}")
    module = module_from_spec(specification)
    specification.loader.exec_module(module)
    return module


def verify_optimisation_refusal():
    probe = run(
        [sys.executable, "-O", str(Path(__file__).resolve())],
        stdout=PIPE, stderr=PIPE, text=True,
        timeout=OPTIMISATION_PROBE_TIMEOUT_SECONDS, check=False,
    )
    require(probe.returncode != 0, "optimised feasibility replay succeeded")
    require("whole-parent selective feasibility refuses optimised Python"
            in probe.stderr, "optimised replay failed for the wrong reason")
    require("PASS" not in probe.stdout, "optimised replay printed PASS")


def terminal_vector(factors, smooth_limit):
    """Greedy lex maximum after reversing coordinates, hence colex maximum."""
    vector = [0] * len(factors)
    value = 1
    for index in reversed(range(len(factors))):
        base, maximum = factors[index]
        while vector[index] < maximum and value <= smooth_limit // base:
            value *= base
            vector[index] += 1
    return tuple(vector), value


def run_probe():
    pinned_before = {
        SELECTIVE_PATH: file_sha(SELECTIVE_PATH),
        BASE_REPLAY_PATH: file_sha(BASE_REPLAY_PATH),
        SELECTIVE_ARTIFACT_PATH: file_sha(SELECTIVE_ARTIFACT_PATH),
    }
    require(pinned_before == {
        SELECTIVE_PATH: SELECTIVE_SHA256,
        BASE_REPLAY_PATH: BASE_REPLAY_SHA256,
        SELECTIVE_ARTIFACT_PATH: SELECTIVE_ARTIFACT_SHA256,
    }, "top-level feasibility pin mismatch")
    selective = load_pinned(
        "whole_parent_selective", SELECTIVE_PATH, SELECTIVE_SHA256)
    base = load_pinned(
        "whole_parent_base_replay", BASE_REPLAY_PATH, BASE_REPLAY_SHA256)
    saved = load_pinned(
        "whole_parent_saved_audit", base.SAVED_PATH, base.SAVED_SHA256)
    cursor = load_pinned(
        "whole_parent_cursor", base.CURSOR_PATH, base.CURSOR_SHA256)
    transitive_before = {
        **{path: file_sha(path) for path in saved.PINS},
        base.SAVED_PATH: file_sha(base.SAVED_PATH),
        base.CURSOR_PATH: file_sha(base.CURSOR_PATH),
    }
    require(all(transitive_before[path] == expected
                for path, expected in saved.PINS.items()),
            "saved-head dependency changed")
    bundle_before = saved.snapshot_bundle(saved.BRANCH_ROOT)

    artifact = json.loads(SELECTIVE_ARTIFACT_PATH.read_text(encoding="ascii"))
    require(SELECTIVE_ARTIFACT_PATH.read_bytes() == canonical_bytes(artifact) + b"\n",
            "selective artifact is not canonical")
    require(artifact["digest"] == digest({
        key: value for key, value in artifact.items() if key != "digest"
    }), "selective artifact digest mismatch")
    require(artifact["scope"]
            == "saved-next-unexamined-through-certified-escape-inclusive",
            "unexpected audited-prefix scope")
    factors = base.EXPECTED_FACTORS
    start = base.START_VECTOR
    smooth_limit = artifact["decision"]["smooth_limit"]
    endpoint, endpoint_product = terminal_vector(factors, smooth_limit)
    require(endpoint == EXPECTED_ENDPOINT, "terminal colex vector changed")
    require(endpoint_product.bit_length() == 399
            and endpoint_product <= smooth_limit,
            "terminal product changed")
    space = cursor.SmoothSpace(dict(factors), smooth_limit)
    space.validate(list(endpoint))
    require(space.advance(list(endpoint)) is None,
            "claimed terminal vector has a pinned-cursor successor")
    require(tuple(reversed(start)) <= tuple(reversed(endpoint)),
            "saved start lies after terminal vector")

    required = (
        (3, 11), (11, 4), (29, 1), (59, 2), (227, 1), (331, 1),
        (683, 1), (2971, 1), (4999, 1), (5393, 1), (25391, 1),
        (49391, 1), (41275621, 1), (48912491, 1), (7241830529, 1),
        (56089752671707511, 1), (43566774524335144948371487, 1),
        (39170694337062518001758950746875173, 1),
    )
    compulsory = prod(base_value for base_value, _ in required)
    try:
        selective.enumerate_interval(
            factors=factors, smooth_limit=smooth_limit,
            minimum_row=artifact["decision"]["row_interval"][0],
            maximum_row=artifact["decision"]["row_interval"][1],
            compulsory=compulsory, forbidden=4_555_915,
            start_vector=start, stop_vector=endpoint, limits=LIMITS,
        )
    except selective.QuotaExceeded as error:
        require(str(error) == EXPECTED_ERROR,
                f"unexpected quota outcome: {error}")
    else:
        raise RuntimeError("whole suffix unexpectedly fit the local output quota")

    require(pinned_before == {
        SELECTIVE_PATH: file_sha(SELECTIVE_PATH),
        BASE_REPLAY_PATH: file_sha(BASE_REPLAY_PATH),
        SELECTIVE_ARTIFACT_PATH: file_sha(SELECTIVE_ARTIFACT_PATH),
    }, "top-level input changed during feasibility replay")
    require(transitive_before == {
        **{path: file_sha(path) for path in saved.PINS},
        base.SAVED_PATH: file_sha(base.SAVED_PATH),
        base.CURSOR_PATH: file_sha(base.CURSOR_PATH),
    }, "transitive input changed during feasibility replay")
    require(saved.snapshot_bundle(saved.BRANCH_ROOT) == bundle_before,
            "branch bundle changed during feasibility replay")
    result = {
        "schema": SCHEMA,
        "scope": "whole-unconsumed-smooth1-colex-suffix-dry-run",
        "start_vector": list(start), "terminal_vector": list(endpoint),
        "terminal_product_bits": endpoint_product.bit_length(),
        "limits": dict(LIMITS),
        "outcome": "incomplete-quota",
        "quota": EXPECTED_ERROR,
        "coverage_claimed": False,
        "mathematical_obstruction_claimed": False,
        "production_state_mutated": False,
    }
    result["digest"] = digest(result)
    return result


def main():
    verify_optimisation_refusal()
    result = run_probe()
    print("whole-parent selective feasibility: PASS "
          f"({result['outcome']}: {result['quota']})")


if __name__ == "__main__":
    main()
