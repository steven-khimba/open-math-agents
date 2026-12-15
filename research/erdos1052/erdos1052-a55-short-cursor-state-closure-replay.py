#!/usr/bin/env python3
"""Bounded complete closure of one stable state in the a55 177 frontier."""

if not __debug__:
    raise RuntimeError("short-cursor state closure refuses optimised Python")

from copy import deepcopy
from fractions import Fraction
from hashlib import sha256
import json
from math import gcd, prod
from pathlib import Path
from runpy import run_path
from subprocess import PIPE, run
import sys

from sympy import factorint


DIRECTORY = Path(__file__).resolve().parent
FRONTIER_PATH = (
    DIRECTORY / "checkpoints" /
    "a55-certified-derived-frontier-177-20261206-01.json"
)
FRONTIER_SHA256 = "c718787b4b3bf150ec3b5f300c8db986591b9d2262aa8f657a6245029cd6309f"
FRONTIER_DIGEST = "3e09bc69966705b5e138bdb3b993700b18d33fec2b1224255db0464b218963af"
FRONTIER_WORK_SHA256 = "d643d973f7d1cac0b04b50292901be713360990b0710ef430cc07c29968c868a"
AUDIT_PATH = DIRECTORY / "erdos1052-a55-saved-head-terminal-audit-replay.py"
AUDIT_SHA256 = "ebcaa6dc95f1ab4dd84da30b8204dc209d75d94ad055da34b1020904e228b4ec"
GENERIC_PATH = DIRECTORY / "erdos1052-fixed-exponent-abundance.py"
GENERIC_SHA256 = "c94138a1e66589a1702b4eba68a27902114d5a0cadbb7f2c830ca5c7c9b78bc3"
FRONTIER_INDEX = 86
STATE_ID = "3e46349de0d249c0e7563689ebe8ddf7b41809172bb5edc30aa59ae502182e04"
WORK_SHA256 = "8d607e4b447adb15a8a862bd4a5cd4a8ee83e4deb6ec46d5ac93b6be43be31c3"
FIRST_CHILD_ID = "663580a79970fc794fbc6f68c3700753bcceca8d332e382fe9d01b0fb293ed51"
FINAL_CHILD_ID = "0283ef1ed68ceedcde01ada8f187f97529741ae98ce7ce44ae348126370bc7ca"
MAX_OPERATIONS = 8
MAX_FACTOR_INPUTS = 8
MAX_UNCACHED_FACTOR_BITS = 83
UPPER_RECORD_SHA256 = "521e2b241e5f53674806f8b7e07ee16b9f2678d537f20e942124e45731404b17"


def file_sha(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def canonical_digest(value):
    return sha256(json.dumps(
        value, sort_keys=True, separators=(",", ":"), ensure_ascii=True,
        allow_nan=False,
    ).encode("ascii")).hexdigest()


def verify_optimisation_refusal():
    result = run(
        [sys.executable, "-O", str(Path(__file__).resolve())],
        stdout=PIPE, stderr=PIPE, text=True, timeout=5, check=False,
    )
    assert result.returncode != 0
    assert "short-cursor state closure refuses optimised Python" in result.stderr


def exact_upper_bound_record(state, runtime, functions, factors):
    residual = Fraction(*state["residual"])
    assert residual > 1 and gcd(residual.numerator, residual.denominator) == 1
    bases = set(state["bases"])
    exponents = dict(factors(residual.denominator))
    for base, minimum_exponent in runtime.case["minima"].items():
        if base not in bases:
            exponents[base] = max(exponents.get(base, 0), minimum_exponent)
    required = tuple(sorted(exponents.items()))
    assert len(required) <= state["budget"]
    minimum = max(
        state["previous"] + 2,
        (residual.numerator - 1) //
        (residual.numerator - residual.denominator),
    ) | 1
    saturated = tuple(sorted(base for base in bases if residual.numerator % base))
    forbidden = prod(saturated)
    unavailable = prod(bases) * prod(exponents)
    small_saturated = tuple(base for base in saturated if base <= 13)
    parity = (
        int(residual.numerator % 3 != residual.denominator % 3)
        if 3 in saturated else None
    )
    unpaid = max(
        (base for base in bases if residual.numerator % base == 0), default=0)
    if 2 * unpaid - 1 <= minimum:
        unpaid = 0
    bound = functions["upper_bound"](
        required, state["budget"], minimum, small_saturated, unavailable,
        forbidden, unpaid, parity, runtime.case["repeated_only"],
    )
    gap = residual - bound
    assert gap > 0
    return {
        "state_id": state["id"],
        "residual": [residual.numerator, residual.denominator],
        "bound": [bound.numerator, bound.denominator],
        "gap": [gap.numerator, gap.denominator],
        "minimum": minimum,
        "budget": state["budget"],
        "required": [list(pair) for pair in required],
    }


def main():
    verify_optimisation_refusal()
    assert file_sha(FRONTIER_PATH) == FRONTIER_SHA256
    assert file_sha(AUDIT_PATH) == AUDIT_SHA256
    assert file_sha(GENERIC_PATH) == GENERIC_SHA256
    protected = {
        FRONTIER_PATH: file_sha(FRONTIER_PATH),
        AUDIT_PATH: file_sha(AUDIT_PATH),
        GENERIC_PATH: file_sha(GENERIC_PATH),
        Path(__file__).resolve(): file_sha(Path(__file__).resolve()),
    }
    frontier = json.loads(FRONTIER_PATH.read_text(encoding="ascii"))
    assert frontier["digest"] == FRONTIER_DIGEST
    assert canonical_digest({
        key: value for key, value in frontier.items() if key != "digest"
    }) == FRONTIER_DIGEST
    assert frontier["derived_frontier"]["work_items"] == 177
    assert frontier["derived_frontier"]["work_sha256"] == FRONTIER_WORK_SHA256
    assert canonical_digest(frontier["derived_frontier"]["items"]) == \
        FRONTIER_WORK_SHA256
    start = deepcopy(frontier["derived_frontier"]["items"][FRONTIER_INDEX])
    assert start["kind"] == "state" and start["state"]["id"] == STATE_ID
    assert canonical_digest(start) == WORK_SHA256

    audit = run_path(str(AUDIT_PATH))
    before_pins = {path: file_sha(path) for path in audit["PINS"]}
    assert before_pins == audit["PINS"]
    before_bundle = audit["snapshot_bundle"](audit["BRANCH_ROOT"])
    module = audit["load_branch_module"]()
    branch, origin, store_manifest, _source_state = audit["replay_head"](module)
    audit["validate_expected_head"](
        module, branch, origin, store_manifest,
        file_sha(audit["LIVE_ROOT"] / "cache.json"),
    )
    cache = module.semantic.read_canonical(
        audit["LIVE_ROOT"] / "cache.json", "branch cache")
    factor_inputs = {}
    certified_primes = {5}

    def exact_factors(value):
        if value in factor_inputs:
            return factor_inputs[value]
        saved = cache["factors"].get(str(value))
        assert saved is None, "unexpected cache dependence in short closure"
        assert value.bit_length() <= MAX_UNCACHED_FACTOR_BITS
        factors = tuple(sorted(
            (int(prime), int(exponent))
            for prime, exponent in factorint(value).items()
        ))
        assert prod(prime**exponent for prime, exponent in factors) == value
        factor_inputs[value] = factors
        assert len(factor_inputs) <= MAX_FACTOR_INPUTS
        certified_primes.update(prime for prime, _exponent in factors)
        return factors

    functions = dict(module.v3.core.GENERIC)
    functions["certified_factors"] = exact_factors
    helper_globals = functions["upper_bound"].__globals__
    supplier = getattr(functions["supplier_congruence"], "__wrapped__",
                       functions["supplier_congruence"])
    assert helper_globals is supplier.__globals__
    old_callback = helper_globals.get("certified_factors")
    helper_globals["certified_factors"] = exact_factors
    runtime = module.v3.core.Runtime(origin["case"], functions=functions)

    expected_trace = (
        ("state", STATE_ID, "prepared_candidate", None, None),
        ("candidate_continuation", STATE_ID, "candidate_child", None, 313),
        ("state", FIRST_CHILD_ID, "prepared_candidate", None, None),
        ("candidate_continuation", FIRST_CHILD_ID, "candidate_closed", "sieve", None),
        ("candidate_continuation", FIRST_CHILD_ID, "candidate_child", None, 317),
        ("state", FINAL_CHILD_ID, "closed", "upper_bound", None),
        ("candidate_continuation", FIRST_CHILD_ID, "candidate_no_item", None, None),
        ("candidate_continuation", STATE_ID, "candidate_no_item", None, None),
    )
    trace = []
    work = [start]
    final_state = None
    try:
        while work:
            assert len(trace) < MAX_OPERATIONS
            item = work[0]
            if item["kind"] == "state":
                result = module.v3.core.prepare_state(item, runtime)
            else:
                assert item["kind"] == "candidate_continuation"
                result = module.v3.core.process_candidate(item, runtime)
            outcome = result["outcome"]
            trace.append((
                item["kind"], item["state"]["id"], outcome["kind"],
                outcome.get("reason"), outcome.get("row"),
            ))
            if item["state"]["id"] == FINAL_CHILD_ID:
                final_state = deepcopy(item["state"])
            work = result["replacement"] + work[1:]
        assert tuple(trace) == expected_trace
        assert len(trace) == MAX_OPERATIONS and not work
        assert final_state is not None
        upper_record = exact_upper_bound_record(
            final_state, runtime, functions, exact_factors)
    finally:
        if old_callback is None:
            helper_globals.pop("certified_factors", None)
        else:
            helper_globals["certified_factors"] = old_callback

    # These are the complete cursor intervals, not a sample: each terminal
    # no-item outcome follows the displayed last direct row.
    assert trace[1][-1] == 313
    assert trace[3][2:] == ("candidate_closed", "sieve", None)
    assert trace[4][-1] == 317
    assert functions["passes_small_primary_sieve"](315) is False
    assert functions["dyadic_cost"](313) == functions["dyadic_cost"](317) == 1
    assert set(factor_inputs) == {
        288914923295072067411, 310, 313,
        45359642957326314583527, 312, 317,
        7212183230214884018780793, 316,
    }
    assert max(value.bit_length() for value in factor_inputs) == \
        MAX_UNCACHED_FACTOR_BITS
    assert len(factor_inputs) == MAX_FACTOR_INPUTS
    assert upper_record["state_id"] == FINAL_CHILD_ID
    assert upper_record["minimum"] == 319 and upper_record["budget"] == 28
    assert canonical_digest(upper_record) == UPPER_RECORD_SHA256
    audit["gp_certify_primes"](certified_primes)

    assert {path: file_sha(path) for path in audit["PINS"]} == before_pins
    assert audit["snapshot_bundle"](audit["BRANCH_ROOT"]) == before_bundle
    assert {path: file_sha(path) for path in protected} == protected
    print(
        "a55 short-cursor state closure: PASS "
        "(frontier index 86; 8 operations; rows 313,315,317; "
        "final exact upper-bound closure; max factor input 83 bits)"
    )


if __name__ == "__main__":
    main()
