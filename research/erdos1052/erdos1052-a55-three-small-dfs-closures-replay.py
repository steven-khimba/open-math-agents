#!/usr/bin/env python3
"""Complete bounded DFS certificates for three a55 frontier states."""

if not __debug__:
    raise RuntimeError("three small DFS closures refuse optimised Python")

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
PREVIOUS_CLOSURE_PATH = DIRECTORY / "erdos1052-a55-short-cursor-state-closure-replay.py"
PREVIOUS_CLOSURE_SHA256 = "a24d8d6ba7f0fc47d5e56382315303ac36a6d0b71b28deeccad948954f48ad3b"
PREVIOUS_CLOSED_INDEX = 86
PREVIOUS_CLOSED_ID = "3e46349de0d249c0e7563689ebe8ddf7b41809172bb5edc30aa59ae502182e04"
PREVIOUS_CLOSED_WORK_SHA256 = (
    "8d607e4b447adb15a8a862bd4a5cd4a8ee83e4deb6ec46d5ac93b6be43be31c3"
)
MAX_FACTOR_INPUTS = 18
MAX_UNCACHED_FACTOR_BITS = 67
UPPER_RECORDS_SHA256 = "a9a2127772e9bca1dc5016cc1f114fe2cd8b7b2ab4978785067cebeab25ab357"

CASES = (
    {
        "index": 144,
        "state_id": "dd7dabff4b2005c05f99d184d491fe9f1024aa6ece9647b8661eba359be8ed16",
        "work_sha256": "b18f06abc80b74c479c00c76186242d647811595cc104b88233436cc207b406c",
        "final_id": "25808e88030c529e7cf967f0af4862fae1e6c6886cea776ad00d03294189beab",
        "operations": 5,
        "max_factor_bits": 67,
        "trace": (
            ("state", "dd7dabff4b2005c05f99d184d491fe9f1024aa6ece9647b8661eba359be8ed16", "prepared_candidate", None, None),
            ("candidate_continuation", "dd7dabff4b2005c05f99d184d491fe9f1024aa6ece9647b8661eba359be8ed16", "candidate_closed", "sieve", None),
            ("candidate_continuation", "dd7dabff4b2005c05f99d184d491fe9f1024aa6ece9647b8661eba359be8ed16", "candidate_child", None, 107),
            ("state", "25808e88030c529e7cf967f0af4862fae1e6c6886cea776ad00d03294189beab", "closed", "upper_bound", None),
            ("candidate_continuation", "dd7dabff4b2005c05f99d184d491fe9f1024aa6ece9647b8661eba359be8ed16", "candidate_no_item", None, None),
        ),
    },
    {
        "index": 173,
        "state_id": "2787a9c48a891b06058b1ff93f66a30cc801ead2e7af3e05ce52bdea2ba71df3",
        "work_sha256": "a7df67b4eb54d2395da1546914993eeab4264b6d8f32753aa250f9fb0772b339",
        "final_id": "cc0ad7fb14308e2751102f52dfa44591c1746fb672cc9160a5a347a71459478b",
        "operations": 8,
        "max_factor_bits": 66,
        "trace": (
            ("state", "2787a9c48a891b06058b1ff93f66a30cc801ead2e7af3e05ce52bdea2ba71df3", "prepared_candidate", None, None),
            ("candidate_continuation", "2787a9c48a891b06058b1ff93f66a30cc801ead2e7af3e05ce52bdea2ba71df3", "candidate_closed", "sieve", None),
            ("candidate_continuation", "2787a9c48a891b06058b1ff93f66a30cc801ead2e7af3e05ce52bdea2ba71df3", "candidate_child", None, 41),
            ("state", "dbb48c05a9e2c1480e32cf0f5c9cdef4ee4ccd7b1cd43b0f21c38b928884b2f5", "prepared_candidate", None, None),
            ("candidate_continuation", "dbb48c05a9e2c1480e32cf0f5c9cdef4ee4ccd7b1cd43b0f21c38b928884b2f5", "candidate_child", None, 43),
            ("state", "cc0ad7fb14308e2751102f52dfa44591c1746fb672cc9160a5a347a71459478b", "closed", "upper_bound", None),
            ("candidate_continuation", "dbb48c05a9e2c1480e32cf0f5c9cdef4ee4ccd7b1cd43b0f21c38b928884b2f5", "candidate_no_item", None, None),
            ("candidate_continuation", "2787a9c48a891b06058b1ff93f66a30cc801ead2e7af3e05ce52bdea2ba71df3", "candidate_no_item", None, None),
        ),
    },
    {
        "index": 176,
        "state_id": "d4b0505eaeb39fe1c2d730b26e067059cf857bd34aa3258092c8fbe55f86ec21",
        "work_sha256": "7687f19cf3e8eace72d1d19fd7b2349eb93f40cb1645559b24ef8c1c8a753a40",
        "final_id": "c6476a91bf6f357b7711de22de6b04dd2ff3420f56e5a8c22d6ad0b6c7970d5f",
        "operations": 5,
        "max_factor_bits": 59,
        "trace": (
            ("state", "d4b0505eaeb39fe1c2d730b26e067059cf857bd34aa3258092c8fbe55f86ec21", "prepared_candidate", None, None),
            ("candidate_continuation", "d4b0505eaeb39fe1c2d730b26e067059cf857bd34aa3258092c8fbe55f86ec21", "candidate_closed", "used_base", None),
            ("candidate_continuation", "d4b0505eaeb39fe1c2d730b26e067059cf857bd34aa3258092c8fbe55f86ec21", "candidate_child", None, 27),
            ("state", "c6476a91bf6f357b7711de22de6b04dd2ff3420f56e5a8c22d6ad0b6c7970d5f", "closed", "upper_bound", None),
            ("candidate_continuation", "d4b0505eaeb39fe1c2d730b26e067059cf857bd34aa3258092c8fbe55f86ec21", "candidate_no_item", None, None),
        ),
    },
)


def file_sha(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def canonical_digest(value):
    return sha256(json.dumps(
        value, sort_keys=True, separators=(",", ":"), ensure_ascii=True,
        allow_nan=False,
    ).encode("ascii")).hexdigest()


def exact_upper_bound_record(state, runtime, functions, factors):
    residual = Fraction(*state["residual"])
    assert residual > 1 and gcd(residual.numerator, residual.denominator) == 1
    bases = set(state["bases"])
    exponents = dict(factors(residual.denominator))
    for base, minimum_exponent in runtime.case["minima"].items():
        if base not in bases:
            exponents[base] = max(exponents.get(base, 0), minimum_exponent)
    required = tuple(sorted(exponents.items()))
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
    probe = run(
        [sys.executable, "-O", str(Path(__file__).resolve())],
        stdout=PIPE, stderr=PIPE, text=True, timeout=5, check=False,
    )
    assert probe.returncode != 0
    assert "three small DFS closures refuse optimised Python" in probe.stderr
    assert file_sha(FRONTIER_PATH) == FRONTIER_SHA256
    assert file_sha(AUDIT_PATH) == AUDIT_SHA256
    assert file_sha(GENERIC_PATH) == GENERIC_SHA256
    assert file_sha(PREVIOUS_CLOSURE_PATH) == PREVIOUS_CLOSURE_SHA256
    protected = {
        FRONTIER_PATH: file_sha(FRONTIER_PATH),
        AUDIT_PATH: file_sha(AUDIT_PATH),
        GENERIC_PATH: file_sha(GENERIC_PATH),
        PREVIOUS_CLOSURE_PATH: file_sha(PREVIOUS_CLOSURE_PATH),
        Path(__file__).resolve(): file_sha(Path(__file__).resolve()),
    }
    frontier = json.loads(FRONTIER_PATH.read_text(encoding="ascii"))
    assert frontier["digest"] == FRONTIER_DIGEST
    assert canonical_digest({
        key: value for key, value in frontier.items() if key != "digest"
    }) == FRONTIER_DIGEST
    assert frontier["derived_frontier"]["work_sha256"] == FRONTIER_WORK_SHA256
    assert frontier["derived_frontier"]["work_items"] == \
        len(frontier["derived_frontier"]["items"]) == 177
    assert len({case["index"] for case in CASES} | {PREVIOUS_CLOSED_INDEX}) == 4
    previous = frontier["derived_frontier"]["items"][PREVIOUS_CLOSED_INDEX]
    assert previous["kind"] == "state"
    assert previous["state"]["id"] == PREVIOUS_CLOSED_ID
    assert canonical_digest(previous) == PREVIOUS_CLOSED_WORK_SHA256
    assert PREVIOUS_CLOSED_ID not in {case["state_id"] for case in CASES}
    for case in CASES:
        work = frontier["derived_frontier"]["items"][case["index"]]
        assert work["kind"] == "state"
        assert work["state"]["id"] == case["state_id"]
        assert canonical_digest(work) == case["work_sha256"]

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
        assert cache["factors"].get(str(value)) is None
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
    upper_records = []
    try:
        for case in CASES:
            factor_inputs_before = set(factor_inputs)
            work = [deepcopy(
                frontier["derived_frontier"]["items"][case["index"]])]
            trace = []
            final_state = None
            while work:
                assert len(trace) < case["operations"]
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
                if outcome == {"kind": "closed", "reason": "upper_bound"}:
                    final_state = deepcopy(item["state"])
                work = result["replacement"] + work[1:]
            assert tuple(trace) == case["trace"]
            assert len(trace) == case["operations"] and not work
            assert final_state is not None and final_state["id"] == case["final_id"]
            upper_records.append(exact_upper_bound_record(
                final_state, runtime, functions, exact_factors))
            case_factor_inputs = set(factor_inputs) - factor_inputs_before
            assert case_factor_inputs
            assert max(value.bit_length() for value in case_factor_inputs) == \
                case["max_factor_bits"]
    finally:
        if old_callback is None:
            helper_globals.pop("certified_factors", None)
        else:
            helper_globals["certified_factors"] = old_callback

    assert functions["passes_small_primary_sieve"](105) is False
    assert functions["passes_small_primary_sieve"](39) is False
    assert len(factor_inputs) == MAX_FACTOR_INPUTS
    assert max(value.bit_length() for value in factor_inputs) == \
        MAX_UNCACHED_FACTOR_BITS
    upper_digest = canonical_digest(upper_records)
    if not UPPER_RECORDS_SHA256:
        raise AssertionError(f"fill UPPER_RECORDS_SHA256={upper_digest}")
    assert upper_digest == UPPER_RECORDS_SHA256
    audit["gp_certify_primes"](certified_primes)
    assert {path: file_sha(path) for path in audit["PINS"]} == before_pins
    assert audit["snapshot_bundle"](audit["BRANCH_ROOT"]) == before_bundle
    assert {path: file_sha(path) for path in protected} == protected
    print(
        "a55 three small DFS closures: PASS "
        "(frontier indices 144,173,176; operations 5,8,5; "
        "logical remainder 173; max factor input 67 bits)"
    )


if __name__ == "__main__":
    main()
