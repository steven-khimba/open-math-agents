#!/usr/bin/env python3
"""Complete bounded DFS certificates for two further a55 frontier states."""

if not __debug__:
    raise RuntimeError("two new bounded DFS closures refuse optimised Python")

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
SHORT_PATH = DIRECTORY / "erdos1052-a55-short-cursor-state-closure-replay.py"
SHORT_SHA256 = "a24d8d6ba7f0fc47d5e56382315303ac36a6d0b71b28deeccad948954f48ad3b"
THREE_PATH = DIRECTORY / "erdos1052-a55-three-small-dfs-closures-replay.py"
THREE_SHA256 = "569d42523af3b3a4dcd9703b9e637e4fa27ea7808b0f5f1e031efcede04cf131"
PREVIOUS_CLOSED_INDICES = {86, 144, 173, 176}
MAX_FACTOR_INPUTS = 14
MAX_UNCACHED_FACTOR_BITS = 63
UPPER_RECORDS_SHA256 = "aa91e236b61bddd78f85bee529f7ad965e6f135c9454cb5b1cc6afce98299b40"

CASES = (
    {
        "index": 170,
        "state_id": "63bc9d69ff972a178870fafd1f6db810b1542fa306d5e03104096be46f095e17",
        "work_sha256": "9e9344b4eb48c133eb715f0a3996f01ee00c71645222a7e322653cc431b86f4d",
        "operations": 29,
        "factor_inputs": 13,
        "max_factor_bits": 62,
        "upper_closures": 3,
        "trace_sha256": "616cdb85d27edf29b0d3cb561a58ee69cf3b830abadf01e319bb3a5093ea807f",
    },
    {
        "index": 175,
        "state_id": "ad465eac43ce602c3b25e68783585a8a1cdca01854b4d9af535ecaa4240e9e7b",
        "work_sha256": "9a160d309b8953fe17c275b2b340e773913d396682e24dbef2e2ee17fbce9471",
        "operations": 22,
        "factor_inputs": 14,
        "max_factor_bits": 63,
        "upper_closures": 4,
        "trace_sha256": "911a274f746a13440457fe17dceae8f126a9518d0d663ae92b58c6d2f88831cc",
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
    probe = run(
        [sys.executable, "-O", str(Path(__file__).resolve())],
        stdout=PIPE, stderr=PIPE, text=True, timeout=5, check=False,
    )
    assert probe.returncode != 0
    assert "two new bounded DFS closures refuse optimised Python" in probe.stderr
    pins = {
        FRONTIER_PATH: FRONTIER_SHA256,
        AUDIT_PATH: AUDIT_SHA256,
        GENERIC_PATH: GENERIC_SHA256,
        SHORT_PATH: SHORT_SHA256,
        THREE_PATH: THREE_SHA256,
    }
    assert {path: file_sha(path) for path in pins} == pins
    protected = {**pins, Path(__file__).resolve(): file_sha(Path(__file__).resolve())}

    frontier = json.loads(FRONTIER_PATH.read_text(encoding="ascii"))
    assert frontier["digest"] == FRONTIER_DIGEST
    assert canonical_digest({
        key: value for key, value in frontier.items() if key != "digest"
    }) == FRONTIER_DIGEST
    derived = frontier["derived_frontier"]
    assert derived["work_items"] == len(derived["items"]) == 177
    assert derived["work_sha256"] == FRONTIER_WORK_SHA256
    assert canonical_digest(derived["items"]) == FRONTIER_WORK_SHA256
    new_indices = {case["index"] for case in CASES}
    assert len(new_indices | PREVIOUS_CLOSED_INDICES) == 6
    for case in CASES:
        item = derived["items"][case["index"]]
        assert item["kind"] == "state"
        assert item["state"]["id"] == case["state_id"]
        assert canonical_digest(item) == case["work_sha256"]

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
    certified_primes = {5}
    all_upper_records = []

    for case in CASES:
        factor_inputs = {}

        def exact_factors(value):
            if value in factor_inputs:
                return factor_inputs[value]
            assert cache["factors"].get(str(value)) is None
            assert value.bit_length() <= MAX_UNCACHED_FACTOR_BITS
            assert len(factor_inputs) < MAX_FACTOR_INPUTS
            factors = tuple(sorted(
                (int(prime), int(exponent))
                for prime, exponent in factorint(value).items()
            ))
            assert prod(prime**exponent for prime, exponent in factors) == value
            factor_inputs[value] = factors
            certified_primes.update(prime for prime, _exponent in factors)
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
        upper_records = []
        work = [deepcopy(derived["items"][case["index"]])]
        try:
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
                    upper_records.append(exact_upper_bound_record(
                        item["state"], runtime, functions, exact_factors))
                work = result["replacement"] + work[1:]
        finally:
            if old_callback is None:
                helper_globals.pop("certified_factors", None)
            else:
                helper_globals["certified_factors"] = old_callback

        assert not work and len(trace) == case["operations"]
        assert canonical_digest(trace) == case["trace_sha256"]
        assert len(upper_records) == case["upper_closures"]
        assert len(factor_inputs) == case["factor_inputs"]
        assert max(value.bit_length() for value in factor_inputs) == \
            case["max_factor_bits"]
        all_upper_records.append({
            "index": case["index"], "records": upper_records,
        })

    upper_digest = canonical_digest(all_upper_records)
    if not UPPER_RECORDS_SHA256:
        raise AssertionError(f"fill UPPER_RECORDS_SHA256={upper_digest}")
    assert upper_digest == UPPER_RECORDS_SHA256
    audit["gp_certify_primes"](certified_primes)
    assert {path: file_sha(path) for path in audit["PINS"]} == before_pins
    assert audit["snapshot_bundle"](audit["BRANCH_ROOT"]) == before_bundle
    assert {path: file_sha(path) for path in protected} == protected
    print(
        "a55 two new bounded DFS closures: PASS "
        "(frontier indices 170,175; operations 29,22; "
        "logical remainder 171; max factor input 63 bits)"
    )


if __name__ == "__main__":
    main()
