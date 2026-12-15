#!/usr/bin/env python3
"""Read-only bounded MITM replay of one finite saved a=55 cursor slice."""

from copy import deepcopy
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
import json
from math import gcd, prod
from pathlib import Path
from subprocess import PIPE, run
import sys


if sys.flags.optimize != 0:
    raise RuntimeError("saved-head smooth MITM replay refuses optimised Python")


DIRECTORY = Path(__file__).resolve().parent
GENERIC_PATH = DIRECTORY / "erdos1052-smooth-mitm-interval.py"
SAVED_PATH = DIRECTORY / "erdos1052-a55-saved-head-terminal-audit-replay.py"
ARTIFACT_PATH = DIRECTORY / "erdos1052-a55-saved-head-smooth-mitm-artifact.json"
CURSOR_PATH = DIRECTORY / "erdos1052-a55-candidate-cursor.py"
GENERIC_SHA256 = "97997860a6e7e98a6032e1baee11335be765c4ee2930be2b41128a90fb0d0e35"
SAVED_SHA256 = "ebcaa6dc95f1ab4dd84da30b8204dc209d75d94ad055da34b1020904e228b4ec"
CURSOR_SHA256 = "1852c784daf69dccdcc719541cb93334251aa49966253a9f650b2d5b42f00cd1"
SCHEMA = "erdos1052-a55-saved-head-smooth-mitm-replay-v1"
SCOPE = "saved-next-unexamined-through-certified-escape-inclusive"
STATE_ID = "b721430ba19a0990c80f2a4fa610047dea66254ea2b1df7327f02ac49a9aea53"
CURSOR_FINGERPRINT = "96ecba65ae8bccda4855ad70884405e04c5b212b5275650300d0f7948317fe08"
CURSOR_DIGEST = "e4416f7070ddfe69463fa8e1a222d9324762f8c502b3259fb879d367fd215843"
EXPECTED_CONSUMED = 18_956
EXPECTED_CURSOR_CANDIDATES = 87
CURSOR_SCAN_LIMIT = 20_000
OPTIMISATION_PROBE_TIMEOUT_SECONDS = 5
LIMITS = {
    "max_factors": 64, "max_exponent": 512,
    "max_integer_bits": 8192, "max_boxes": 256,
    "max_half_states": 50_000, "max_results": 25_000,
    "max_seconds": 10.0, "max_artifact_bytes": 64 * 1024,
}
EXPECTED_FACTORS = (
    (3, 400), (11, 400), (23, 1), (29, 400), (37, 1), (43, 1),
    (47, 1), (53, 1), (59, 400), (61, 1), (71, 1), (227, 400),
    (331, 400), (683, 400), (1297, 1), (2971, 400), (4999, 400),
    (5393, 400), (25391, 400), (49391, 400), (183361, 1),
    (41275621, 400), (48912491, 400), (991721677, 1),
    (7241830529, 400), (53681578990427251, 1),
    (56089752671707511, 400), (43566774524335144948371487, 400),
    (22650191808103744518078542605351, 1),
    (39170694337062518001758950746875173, 400),
    (31821683207738780445140143019160707736408722977920688323798373, 1),
)
START_VECTOR = (
    44, 27, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
    0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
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
    require("saved-head smooth MITM replay refuses optimised Python" in probe.stderr,
            "optimised replay did not fail for the intended reason")
    require("PASS" not in probe.stdout, "optimised replay printed PASS")


def build_artifact():
    source_before = {
        GENERIC_PATH: file_sha(GENERIC_PATH), SAVED_PATH: file_sha(SAVED_PATH),
        CURSOR_PATH: file_sha(CURSOR_PATH),
    }
    require(source_before == {
        GENERIC_PATH: GENERIC_SHA256, SAVED_PATH: SAVED_SHA256,
        CURSOR_PATH: CURSOR_SHA256,
    },
            "replay source pin mismatch")
    generic = load_pinned("a55_smooth_mitm_generic", GENERIC_PATH, GENERIC_SHA256)
    saved = load_pinned("a55_smooth_mitm_saved", SAVED_PATH, SAVED_SHA256)
    saved_pins_before = {path: file_sha(path) for path in saved.PINS}
    require(saved_pins_before == saved.PINS, "saved-head dependency pin mismatch")
    bundle_before = saved.snapshot_bundle(saved.BRANCH_ROOT)
    branch_module = saved.load_branch_module()
    branch, origin, store_manifest, state = saved.replay_head(branch_module)

    require(len(state["work"]) == 193, "unexpected saved work length")
    work = state["work"][0]
    require(work["kind"] == "candidate_continuation", "head is not a continuation")
    require(work["state"]["id"] == STATE_ID, "saved parent changed")
    require(work["cursor"]["fingerprint"] == CURSOR_FINGERPRINT,
            "cursor fingerprint changed")
    require(work["cursor"]["digest"] == CURSOR_DIGEST, "cursor digest changed")
    require(work["cursor"]["position"] == {
        "phase": "smooth1", "cost": 1, "smooth": list(START_VECTOR),
    }, "saved next-unexamined vector changed")

    arguments = branch_module.v3.core.decode_spec(work)
    required = tuple(arguments["required"])
    require(arguments["budget"] == 19 and len(required) == 18,
            "saved budget/support changed")
    require(arguments["row_limit"] == 19 and not arguments["repeated_only"],
            "saved row policy changed")
    spare = arguments["budget"] - len(required)
    optional_limit = arguments["row_limit"] - len(required)
    require((spare, optional_limit) == (1, 1), "slice is no longer smooth1-only")

    cursor_inputs = branch_module.v3.core.cursor.candidate_inputs(**arguments)
    allowed = tuple(sorted(branch_module.v3.core.cursor._allowed(cursor_inputs).items()))
    require(allowed == EXPECTED_FACTORS, "allowed smooth factor box changed")
    saved.gp_certify_primes(base for base, _ in allowed)
    smooth_limit = (arguments["maximum"] + 1) // 2
    require(smooth_limit.bit_length() == 400, "smooth limit changed")
    stop_vector = tuple(
        128 if base == 3 else 55 if base == 11 else 1 if base == 29 else 0
        for base, _ in allowed
    )
    stop_product = prod(base**exponent
                        for (base, _), exponent in zip(allowed, stop_vector))
    require(2 * stop_product - 1 == saved.SIMPLE_ESCAPE,
            "certified escape vector changed")
    compulsory = prod(base for base, _ in required)
    forbidden = work["acceptance"]["forbidden"]
    require(forbidden == 4_555_915, "forbidden product changed")

    decision, consumed, interval, candidates, acceptance_gcd = generic.enumerate_interval(
        factors=allowed, smooth_limit=smooth_limit,
        minimum_row=arguments["minimum"], maximum_row=arguments["maximum"],
        compulsory=compulsory, forbidden=forbidden,
        start_vector=START_VECTOR, stop_vector=stop_vector, limits=LIMITS,
    )
    require(decision["complete"], "MITM decision is incomplete")
    require(len(consumed) == EXPECTED_CONSUMED, "unexpected transition count")
    require(len(candidates) == EXPECTED_CURSOR_CANDIDATES,
            "unexpected cursor candidate count")
    require(candidates[-1][2] == saved.SIMPLE_ESCAPE,
            "escape is not the final emitted row in the slice")

    # Independently consume the immutable pinned cursor from its saved inclusive
    # next position. Invalid row/gcd vectors are transitions too, so both full
    # transition and emitted-candidate sequences are compared exactly.
    cursor = deepcopy(work["cursor"])
    scanned_consumed, scanned_candidates = [], []
    escape_before_cursor = None
    for transition in range(CURSOR_SCAN_LIMIT):
        position = cursor["position"]
        require(position["phase"] == "smooth1" and position["cost"] == 1,
                "cursor left the expected phase before the stop")
        vector = tuple(position["smooth"])
        value = prod(base**exponent for (base, _), exponent in zip(allowed, vector))
        scanned_consumed.append((vector, value))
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
    require(transition + 1 == EXPECTED_CONSUMED, "pinned transition count changed")
    require(scanned_consumed == consumed, "MITM consumed sequence differs from cursor")
    require(scanned_candidates == candidates, "MITM candidate sequence differs from cursor")
    expected_acceptance_gcd = [item for item in scanned_candidates
                               if gcd(item[2] + 1, forbidden) == 1]
    require(expected_acceptance_gcd == acceptance_gcd,
            "acceptance-gcd sequence differs from direct filter")
    require(escape_before_cursor is not None, "escape cursor was not retained")
    require(any(row == saved.SIMPLE_ESCAPE for _, _, row in acceptance_gcd),
            "escape failed the acceptance gcd")

    # Only the already-certified escape is passed through every normal
    # acceptance check. No full-acceptance claim is made for the other rows.
    require(arguments["minimum"] <= saved.SIMPLE_ESCAPE <= arguments["maximum"],
            "escape is outside the row interval")
    require(gcd(saved.SIMPLE_ESCAPE, compulsory) == 1,
            "escape fails the cursor gcd")
    require(gcd(saved.SIMPLE_ESCAPE + 1, forbidden) == 1,
            "escape fails the acceptance gcd")
    require(saved.SIMPLE_ESCAPE not in set(work["state"]["bases"]),
            "escape base was already used")
    required_bases = set(dict(work["acceptance"]["required"]))
    require({3, 11, 29} <= required_bases and saved.SIMPLE_ESCAPE not in required_bases,
            "escape factor recipients changed")
    require(len(required) <= arguments["budget"] - 1,
            "escape dyadic cost exceeds remaining capacity")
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
            "normal acceptance path did not reproduce the child")
    child = accepted["replacement"][0]["state"]
    require(child["budget"] == 18 and child["id"] == saved.SIMPLE_ESCAPE_CHILD,
            "accepted child identity/budget changed")
    child_residual = branch_module.v3.core.decode_fraction(child["residual"])
    require(child_residual.denominator == saved.SIMPLE_ESCAPE_DENOMINATOR,
            "accepted child residual changed")

    artifact = {
        "schema": SCHEMA,
        "scope": SCOPE,
        "whole_remaining_tail_covered": False,
        "production_state_mutated": False,
        "source_pins": {
            "generic_sha256": GENERIC_SHA256,
            "saved_head_replay_sha256": SAVED_SHA256,
            "branch_module_sha256": saved.PINS[saved.BRANCH_MODULE],
            "cursor_module_sha256": CURSOR_SHA256,
        },
        "saved_head": {
            "branch_id": branch["branch_id"],
            "origin_digest": origin["digest"],
            "store_manifest_digest": store_manifest["digest"],
            "state_id": STATE_ID,
            "cursor_fingerprint": CURSOR_FINGERPRINT,
            "cursor_digest": CURSOR_DIGEST,
        },
        "semantics": {
            "cursor_order": "mixed-radix-colex-coordinate-zero-fastest",
            "start_and_stop": "inclusive",
            "consumed_includes_rejected_vectors": True,
            "cursor_filter": "inclusive-row-interval-and-gcd-row-compulsory",
            "acceptance_gcd_filter": "gcd-row-plus-one-forbidden",
            "full_acceptance_scope": "certified-escape-only",
        },
        "decision": decision,
        "pinned_cursor_equivalence": {
            "consumed_count": len(scanned_consumed),
            "consumed_sha256": digest([[list(vector), value]
                                        for vector, value in scanned_consumed]),
            "cursor_candidate_count": len(scanned_candidates),
            "cursor_candidates_sha256": digest([
                [list(vector), value, row] for vector, value, row in scanned_candidates
            ]),
            "acceptance_gcd_count": len(acceptance_gcd),
            "acceptance_gcd_sha256": digest([
                [list(vector), value, row] for vector, value, row in acceptance_gcd
            ]),
        },
        "certified_escape": {
            "row": saved.SIMPLE_ESCAPE,
            "vector": list(stop_vector),
            "consumed_ordinal": EXPECTED_CONSUMED,
            "cursor_candidate_ordinal": EXPECTED_CURSOR_CANDIDATES,
            "outcome": expected_outcome,
            "child_budget": child["budget"],
            "child_residual_denominator": child_residual.denominator,
        },
        "limits": dict(LIMITS),
    }
    artifact["digest"] = digest(artifact)
    require(source_before == {GENERIC_PATH: file_sha(GENERIC_PATH),
                              SAVED_PATH: file_sha(SAVED_PATH),
                              CURSOR_PATH: file_sha(CURSOR_PATH)},
            "replay source changed during execution")
    require(saved_pins_before == {path: file_sha(path) for path in saved.PINS},
            "saved-head dependency changed during execution")
    require(saved.snapshot_bundle(saved.BRANCH_ROOT) == bundle_before,
            "branch bundle changed during read-only replay")
    return artifact


def main():
    verify_optimisation_refusal()
    artifact = build_artifact()
    require(ARTIFACT_PATH.is_file(), "checked replay artifact is missing")
    require(ARTIFACT_PATH.read_bytes() == canonical_bytes(artifact) + b"\n",
            "checked replay artifact does not match reconstructed result")
    print("a55 saved-head smooth MITM replay: PASS "
          f"({artifact['pinned_cursor_equivalence']['consumed_count']} transitions, "
          f"{artifact['pinned_cursor_equivalence']['cursor_candidate_count']} candidates)")


if __name__ == "__main__":
    main()
