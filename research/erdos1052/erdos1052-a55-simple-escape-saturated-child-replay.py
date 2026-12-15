#!/usr/bin/env python3
"""Close the hypothetical saturated child of the saved-head simple escape."""

if not __debug__:
    raise RuntimeError("assertions are proof obligations; do not run with -O")

from copy import deepcopy
from hashlib import sha256
from pathlib import Path
from runpy import run_path

DIRECTORY = Path(__file__).resolve().parent
AUDIT_PATH = DIRECTORY / "erdos1052-a55-saved-head-terminal-audit-replay.py"
AUDIT_SHA256 = "ebcaa6dc95f1ab4dd84da30b8204dc209d75d94ad055da34b1020904e228b4ec"
SATURATION_PATH = DIRECTORY / "erdos1052-primitive-order-saturation-prune.py"
SATURATION_SHA256 = "88da5f811aa41ab2f1eaba33211890b70396e2b5cc0788d12e5b19e25fefead4"
MAX_PARENT_CURSOR_TRANSITIONS = 20_000
MAX_CHILD_CURSOR_TRANSITIONS = 64

EXPECTED_CANDIDATES = (
    (3**257, 3, 257),
    (29**84, 29, 84),
    (227**52, 227, 52),
)
EXPECTED_DECISIONS = {
    (3, 257): ("candidate_cost_exceeds_saturation", (), (),
               "fc8bbbc7bb266aeb0f6ed03ae4ee039ee1535b4a541b42bbfdc4a1446b9a1cac"),
    (29, 84): ("primitive_order_recipient_unavailable", (), (),
               "698690b77bdf4fdd77a177dc1a91edd912d91a6446809c22694ce6009a56095d"),
    (227, 52): ("primitive_order_recipient_unavailable", (), (),
                "a747c84ec19040c18d9c77adbaedb62bdaead2dadb5149607538342b9b58df68"),
}


def file_sha(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def exact_exponent(row, base):
    exponent = 0
    while row % base == 0:
        row //= base
        exponent += 1
    assert row == 1 and exponent > 0
    return exponent


def main():
    assert file_sha(AUDIT_PATH) == AUDIT_SHA256
    assert file_sha(SATURATION_PATH) == SATURATION_SHA256
    audit = run_path(str(AUDIT_PATH))
    saturation = run_path(str(SATURATION_PATH))
    before_pins = {path: file_sha(path) for path in audit["PINS"]}
    assert before_pins == audit["PINS"]
    before_bundle = audit["snapshot_bundle"](audit["BRANCH_ROOT"])

    module = audit["load_branch_module"]()
    branch, origin, store_manifest, state = audit["replay_head"](module)
    cache_path = audit["LIVE_ROOT"] / "cache.json"
    assert file_sha(cache_path) == branch["cache_sha256"]
    cache = module.semantic.read_canonical(cache_path, "branch cache")
    audit["validate_expected_head"](
        module, branch, origin, store_manifest, file_sha(cache_path)
    )

    parent = state["work"][0]
    assert origin["case"]["fixed"] == [5]
    assert origin["case"]["absent"] == []
    extracted = audit["physical_row_bases"](parent["state"])
    parent_physical_bases = {5} | {base for base, _exponent in extracted}
    assert parent_physical_bases == set(parent["state"]["bases"])
    assert len(parent_physical_bases) == len(parent["state"]["bases"])
    assert audit["SIMPLE_ESCAPE"] not in parent_physical_bases
    parent_arguments = module.v3.core.decode_spec(parent)
    cursor = parent["cursor"]
    for transition in range(MAX_PARENT_CURSOR_TRANSITIONS):
        before_cursor = cursor
        item, cursor = module.v3.core.cursor.next_candidate(
            cursor, **parent_arguments
        )
        if item == (audit["SIMPLE_ESCAPE"], None):
            break
        assert cursor is not None
    else:
        raise AssertionError("bounded parent cursor missed the simple escape")
    assert transition == 18_955

    parent_at_escape = deepcopy(parent)
    parent_at_escape["cursor"] = before_cursor
    functions = dict(module.v3.core.GENERIC)
    child_support = tuple(map(
        tuple, cache["factors"][str(audit["SIMPLE_ESCAPE_DENOMINATOR"])]
    ))

    def exact_factors(value):
        if value == audit["SIMPLE_ESCAPE"]:
            return ((audit["SIMPLE_ESCAPE"], 1),)
        assert value == audit["SIMPLE_ESCAPE_DENOMINATOR"]
        return child_support

    functions["certified_factors"] = exact_factors
    runtime = module.v3.core.Runtime(origin["case"], functions=functions)
    accepted = module.v3.core.process_candidate(parent_at_escape, runtime)
    assert accepted["outcome"]["child"] == audit["SIMPLE_ESCAPE_CHILD"]
    child_work = accepted["replacement"][0]
    child = child_work["state"]
    child_residual = module.v3.core.decode_fraction(child["residual"])
    assert set(child["bases"]) == parent_physical_bases | {audit["SIMPLE_ESCAPE"]}
    assert len(child["bases"]) == len(parent_physical_bases) + 1
    assert child["rows"] == [*parent["state"]["rows"], audit["SIMPLE_ESCAPE"]]
    assert child["budget"] == len(child_support) == 18
    assert child_residual.denominator == audit["SIMPLE_ESCAPE_DENOMINATOR"]

    prepared = module.v3.core.prepare_state(child_work, runtime)
    assert prepared["outcome"] == {"kind": "prepared_candidate"}
    assert len(prepared["replacement"]) == 1
    continuation = prepared["replacement"][0]
    assert continuation["kind"] == "candidate_continuation"
    spec = continuation["spec"]
    assert spec["budget"] == spec["row_limit"] == len(spec["required"]) == 18
    assert continuation["cursor"]["position"] == {
        "phase": "required", "index": 0, "row": None,
    }

    candidates = []
    cursor = continuation["cursor"]
    arguments = module.v3.core.decode_spec(continuation)
    for transition in range(MAX_CHILD_CURSOR_TRANSITIONS):
        item, cursor = module.v3.core.cursor.next_candidate(cursor, **arguments)
        if item is not None:
            row, base = item
            candidates.append((row, base, exact_exponent(row, base)))
        if cursor is None:
            break
    else:
        raise AssertionError("child cursor exceeded its bounded complete scan")
    assert transition + 1 == 22
    assert tuple(candidates) == EXPECTED_CANDIDATES

    decisions = []
    for _row, base, exponent in candidates:
        decision = saturation["decide"](
            residual_numerator=child_residual.numerator,
            residual_denominator=child_residual.denominator,
            support_factors=child_support,
            prefix_bases=child["bases"],
            budget=child["budget"],
            candidate_base=base,
            candidate_exponent=exponent,
        )
        saturation["verify_decision"](decision)
        reason, congruent, compatible, digest = EXPECTED_DECISIONS[(base, exponent)]
        assert decision["applies"] and decision["pruned"]
        assert decision["reason"] == reason
        assert tuple(decision["congruent_available"]) == congruent
        assert tuple(decision["compatible_available"]) == compatible
        assert decision["digest"] == digest
        decisions.append(decision)
    assert len(decisions) == len(candidates) == 3

    assert {path: file_sha(path) for path in audit["PINS"]} == before_pins
    assert audit["snapshot_bundle"](audit["BRANCH_ROOT"]) == before_bundle
    assert file_sha(cache_path) == branch["cache_sha256"]
    print("a55 hypothetical saturated child: PASS (3/3 candidates pruned)")


if __name__ == "__main__":
    main()
