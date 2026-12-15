#!/usr/bin/env python3
"""Read-only proof replay for selective MITM on the saved a=55 prefix."""

from copy import deepcopy
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
import json
from math import gcd, prod
from pathlib import Path
from subprocess import PIPE, run
import sys


if sys.flags.optimize != 0:
    raise RuntimeError("selective saved-head MITM replay refuses optimised Python")


DIRECTORY = Path(__file__).resolve().parent
SELECTIVE_PATH = DIRECTORY / "erdos1052-smooth-mitm-interval-selective.py"
BASE_REPLAY_PATH = DIRECTORY / "erdos1052-a55-saved-head-smooth-mitm-replay.py"
ARTIFACT_PATH = DIRECTORY / "erdos1052-a55-saved-head-smooth-mitm-selective-artifact.json"
SELECTIVE_SHA256 = "90eff566d162b69a5645004dd711acebf6746279ffb9f2b7a34e39553095c020"
BASE_REPLAY_SHA256 = "c5dd395c43fd6f33d1aa9047446df457d7791a188bdb7830a5738c42f67d26fd"
SCHEMA = "erdos1052-a55-saved-head-smooth-mitm-selective-replay-v2"
SCOPE = "saved-next-unexamined-through-certified-escape-inclusive"
EXPECTED_INTERVAL = 93
EXPECTED_CONSUMED = 18_956
EXPECTED_CURSOR_CANDIDATES = 87
CURSOR_SCAN_LIMIT = 20_000
OPTIMISATION_PROBE_TIMEOUT_SECONDS = 5
LIMITS = {
    "max_factors": 64, "max_exponent": 512,
    "max_integer_bits": 8192, "max_count_bits": 8192,
    "max_boxes": 256, "max_half_states": 50_000,
    "max_interval_results": 25_000, "max_seconds": 10.0,
    "max_artifact_bytes": 64 * 1024,
}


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
    require(file_sha(path) == expected, f"pinned source changed: {path.name}")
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
    require(probe.returncode != 0, "optimised replay unexpectedly succeeded")
    require("selective saved-head MITM replay refuses optimised Python" in probe.stderr,
            "optimised replay did not fail for the intended reason")
    require("PASS" not in probe.stdout, "optimised replay printed PASS")


def build_artifact():
    source_before = {
        SELECTIVE_PATH: file_sha(SELECTIVE_PATH),
        BASE_REPLAY_PATH: file_sha(BASE_REPLAY_PATH),
    }
    require(source_before == {
        SELECTIVE_PATH: SELECTIVE_SHA256,
        BASE_REPLAY_PATH: BASE_REPLAY_SHA256,
    }, "selective replay source pin mismatch")
    selective = load_pinned(
        "a55_smooth_mitm_selective", SELECTIVE_PATH, SELECTIVE_SHA256)
    base = load_pinned(
        "a55_smooth_mitm_v1_replay", BASE_REPLAY_PATH, BASE_REPLAY_SHA256)
    saved = load_pinned(
        "a55_smooth_mitm_selective_saved", base.SAVED_PATH, base.SAVED_SHA256)
    transitive_before = {
        **{path: file_sha(path) for path in saved.PINS},
        base.SAVED_PATH: file_sha(base.SAVED_PATH),
        base.CURSOR_PATH: file_sha(base.CURSOR_PATH),
    }
    require(all(transitive_before[path] == expected
                for path, expected in saved.PINS.items()),
            "saved-head dependency pin mismatch")
    require(transitive_before[base.SAVED_PATH] == base.SAVED_SHA256
            and transitive_before[base.CURSOR_PATH] == base.CURSOR_SHA256,
            "base replay dependency changed")
    bundle_before = saved.snapshot_bundle(saved.BRANCH_ROOT)
    branch_module = saved.load_branch_module()
    branch, origin, store_manifest, state = saved.replay_head(branch_module)

    require(len(state["work"]) == 193, "unexpected saved work length")
    work = state["work"][0]
    require(work["kind"] == "candidate_continuation", "head is not a continuation")
    require(work["state"]["id"] == base.STATE_ID, "saved parent changed")
    require(work["cursor"]["fingerprint"] == base.CURSOR_FINGERPRINT
            and work["cursor"]["digest"] == base.CURSOR_DIGEST,
            "saved cursor identity changed")
    require(work["cursor"]["position"] == {
        "phase": "smooth1", "cost": 1, "smooth": list(base.START_VECTOR),
    }, "saved next-unexamined vector changed")
    arguments = branch_module.v3.core.decode_spec(work)
    required = tuple(arguments["required"])
    require(arguments["budget"] == 19 and len(required) == 18
            and arguments["row_limit"] == 19 and not arguments["repeated_only"],
            "saved one-unit smooth1 premise changed")
    cursor_inputs = branch_module.v3.core.cursor.candidate_inputs(**arguments)
    allowed = tuple(sorted(branch_module.v3.core.cursor._allowed(cursor_inputs).items()))
    require(allowed == base.EXPECTED_FACTORS, "smooth factor box changed")
    saved.gp_certify_primes(base_value for base_value, _ in allowed)
    smooth_limit = (arguments["maximum"] + 1) // 2
    stop_vector = tuple(
        128 if base_value == 3 else 55 if base_value == 11
        else 1 if base_value == 29 else 0
        for base_value, _ in allowed
    )
    stop_product = prod(base_value**exponent
                        for (base_value, _), exponent in zip(allowed, stop_vector))
    require(2 * stop_product - 1 == saved.SIMPLE_ESCAPE,
            "certified stop vector changed")
    compulsory = prod(base_value for base_value, _ in required)
    forbidden = work["acceptance"]["forbidden"]
    require(forbidden == 4_555_915, "forbidden product changed")

    decision, interval, candidates, acceptance_gcd = selective.enumerate_interval(
        factors=allowed, smooth_limit=smooth_limit,
        minimum_row=arguments["minimum"], maximum_row=arguments["maximum"],
        compulsory=compulsory, forbidden=forbidden,
        start_vector=base.START_VECTOR, stop_vector=stop_vector, limits=LIMITS,
    )
    require(decision["complete"], "selective decision is incomplete")
    require(not decision["consumed_vectors_materialised"]
            and decision["consumed_vectors_sha256"] is None,
            "selective decision invented a skipped-vector digest")
    require(decision["consumed_count"] == EXPECTED_CONSUMED,
            "arithmetic consumed count changed")
    require(len(interval) == EXPECTED_INTERVAL, "interval count changed")
    require(len(candidates) == EXPECTED_CURSOR_CANDIDATES,
            "cursor candidate count changed")
    require(candidates[-1][2] == saved.SIMPLE_ESCAPE,
            "escape is not the final candidate")

    # Scan the bounded immutable cursor without retaining skipped vectors. The
    # count validates the bisect sum; every materialised stage is compared in
    # full and in exact cursor order.
    cursor = deepcopy(work["cursor"])
    scanned_count = 0
    scanned_interval, scanned_candidates = [], []
    escape_before_cursor = None
    product_lower, product_upper = decision["product_interval"]
    for transition in range(CURSOR_SCAN_LIMIT):
        position = cursor["position"]
        require(position["phase"] == "smooth1" and position["cost"] == 1,
                "cursor left smooth1 before the stop")
        vector = tuple(position["smooth"])
        value = prod(base_value**exponent
                     for (base_value, _), exponent in zip(allowed, vector))
        scanned_count += 1
        if product_lower <= value <= product_upper:
            scanned_interval.append((vector, value))
        before_cursor = deepcopy(cursor)
        item, cursor = branch_module.v3.core.cursor.next_candidate(cursor, **arguments)
        if item is not None:
            row, exponent = item
            require(exponent is None, "smooth1 yielded a repeated-row exponent")
            scanned_candidates.append((vector, (row + 1) // 2, row))
            if row == saved.SIMPLE_ESCAPE:
                escape_before_cursor = before_cursor
        if vector == stop_vector:
            break
        require(cursor is not None, "cursor ended before the certified stop")
    else:
        raise RuntimeError("bounded cursor comparison missed the certified stop")
    require(transition + 1 == scanned_count == decision["consumed_count"],
            "bisect count differs from pinned cursor count")
    require(scanned_interval == interval,
            "selective interval sequence differs from pinned cursor")
    require(scanned_candidates == candidates,
            "selective candidate sequence differs from pinned cursor")
    expected_acceptance = [item for item in scanned_candidates
                           if gcd(item[2] + 1, forbidden) == 1]
    require(expected_acceptance == acceptance_gcd,
            "acceptance-gcd sequence differs from pinned filter")
    require(escape_before_cursor is not None
            and any(row == saved.SIMPLE_ESCAPE for _, _, row in acceptance_gcd),
            "certified escape was not retained")

    # Reproduce the normal acceptance outcome for the one certified witness.
    saved.gp_certify_primes((saved.SIMPLE_ESCAPE,))
    candidate_work = deepcopy(work)
    candidate_work["cursor"] = escape_before_cursor
    functions = dict(branch_module.v3.core.GENERIC)

    def escape_factorisation(value):
        require(value == saved.SIMPLE_ESCAPE, "unexpected factorisation request")
        return ((saved.SIMPLE_ESCAPE, 1),)

    functions["certified_factors"] = escape_factorisation
    runtime = branch_module.v3.core.Runtime(origin["case"], functions=functions)
    accepted = branch_module.v3.core.process_candidate(candidate_work, runtime)
    expected_outcome = {
        "kind": "candidate_child", "row": saved.SIMPLE_ESCAPE,
        "base": saved.SIMPLE_ESCAPE, "child": saved.SIMPLE_ESCAPE_CHILD,
    }
    require(accepted["outcome"] == expected_outcome,
            "normal acceptance outcome changed")

    skipped = decision["consumed_count"] - decision["interval_count"]
    artifact = {
        "schema": SCHEMA, "scope": SCOPE,
        "whole_remaining_tail_covered": False,
        "production_state_mutated": False,
        "source_pins": {
            "selective_module_sha256": SELECTIVE_SHA256,
            "base_replay_sha256": BASE_REPLAY_SHA256,
            "saved_head_replay_sha256": base.SAVED_SHA256,
            "branch_module_sha256": saved.PINS[saved.BRANCH_MODULE],
            "cursor_module_sha256": base.CURSOR_SHA256,
        },
        "saved_head": {
            "branch_id": branch["branch_id"],
            "origin_digest": origin["digest"],
            "store_manifest_digest": store_manifest["digest"],
            "state_id": base.STATE_ID,
            "cursor_fingerprint": base.CURSOR_FINGERPRINT,
            "cursor_digest": base.CURSOR_DIGEST,
        },
        "semantics": {
            "cursor_order": "mixed-radix-colex-coordinate-zero-fastest",
            "start_and_stop": "inclusive",
            "consumed_count": "exact-aggregate-bisect-sum",
            "skipped_vectors_materialised": False,
            "skipped_vector_digest": None,
            "skipped_vector_digest_reason": "vectors-never-materialised",
            "cursor_filter": "inclusive-row-interval-and-gcd-row-compulsory",
            "acceptance_gcd_filter": "gcd-row-plus-one-forbidden",
            "full_acceptance_scope": "certified-escape-only",
            "base_primality": "proof-grade-pari-gp-all-31-bases",
            "exponent-vector-to-product-injective": True,
        },
        "decision": decision,
        "pinned_cursor_equivalence": {
            "consumed_count": scanned_count,
            "interval_count": len(scanned_interval),
            "interval_sha256": digest([
                [list(vector), value] for vector, value in scanned_interval
            ]),
            "cursor_candidate_count": len(scanned_candidates),
            "cursor_candidates_sha256": digest([
                [list(vector), value, row]
                for vector, value, row in scanned_candidates
            ]),
            "acceptance_gcd_count": len(acceptance_gcd),
            "acceptance_gcd_sha256": digest([
                [list(vector), value, row]
                for vector, value, row in acceptance_gcd
            ]),
        },
        "selectivity": {
            "consumed_count": decision["consumed_count"],
            "materialised_interval_count": decision["interval_count"],
            "not_materialised_count": skipped,
            "materialised_fraction": [decision["interval_count"],
                                      decision["consumed_count"]],
        },
        "certified_escape": {
            "row": saved.SIMPLE_ESCAPE, "vector": list(stop_vector),
            "consumed_ordinal": EXPECTED_CONSUMED,
            "cursor_candidate_ordinal": EXPECTED_CURSOR_CANDIDATES,
            "outcome": expected_outcome,
        },
        "limits": dict(LIMITS),
    }
    artifact["digest"] = digest(artifact)
    require(len(canonical_bytes(artifact)) <= LIMITS["max_artifact_bytes"],
            "replay artifact byte quota crossed")
    require(source_before == {
        SELECTIVE_PATH: file_sha(SELECTIVE_PATH),
        BASE_REPLAY_PATH: file_sha(BASE_REPLAY_PATH),
    }, "selective source changed during replay")
    require(transitive_before == {
        **{path: file_sha(path) for path in saved.PINS},
        base.SAVED_PATH: file_sha(base.SAVED_PATH),
        base.CURSOR_PATH: file_sha(base.CURSOR_PATH),
    }, "transitive source changed during replay")
    require(saved.snapshot_bundle(saved.BRANCH_ROOT) == bundle_before,
            "branch bundle changed during replay")
    return artifact


def main():
    verify_optimisation_refusal()
    artifact = build_artifact()
    require(ARTIFACT_PATH.is_file(), "checked selective artifact is missing")
    require(ARTIFACT_PATH.read_bytes() == canonical_bytes(artifact) + b"\n",
            "checked selective artifact differs from reconstructed result")
    selected = artifact["selectivity"]
    print("a55 selective smooth MITM replay: PASS "
          f"({selected['materialised_interval_count']}/"
          f"{selected['consumed_count']} vectors materialised)")


if __name__ == "__main__":
    main()
