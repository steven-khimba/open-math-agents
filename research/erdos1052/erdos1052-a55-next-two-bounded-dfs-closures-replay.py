#!/usr/bin/env python3
"""Complete bounded DFS certificates for a55 frontier states 171 and 172."""

if not __debug__:
    raise RuntimeError("next two bounded DFS closures refuse optimised Python")

from copy import deepcopy
from hashlib import sha256
import json
from math import prod
from pathlib import Path
from runpy import run_path
from subprocess import PIPE, run
import sys

from sympy import factorint


DIRECTORY = Path(__file__).resolve().parent
FRONTIER_PATH = DIRECTORY / "checkpoints" / \
    "a55-certified-derived-frontier-177-20261206-01.json"
FRONTIER_SHA256 = "c718787b4b3bf150ec3b5f300c8db986591b9d2262aa8f657a6245029cd6309f"
FRONTIER_DIGEST = "3e09bc69966705b5e138bdb3b993700b18d33fec2b1224255db0464b218963af"
FRONTIER_WORK_SHA256 = "d643d973f7d1cac0b04b50292901be713360990b0710ef430cc07c29968c868a"
AUDIT_PATH = DIRECTORY / "erdos1052-a55-saved-head-terminal-audit-replay.py"
AUDIT_SHA256 = "ebcaa6dc95f1ab4dd84da30b8204dc209d75d94ad055da34b1020904e228b4ec"
PRIOR_PATH = DIRECTORY / "erdos1052-a55-two-new-bounded-dfs-closures-replay.py"
PRIOR_SHA256 = "f034efa52b98b419900dc149b029c7a45a19c49abb826a95b69ad12f340b8f33"
PREVIOUS_CLOSED_INDICES = {86, 144, 170, 173, 175, 176}
MAX_FACTOR_INPUTS = 16
MAX_UNCACHED_FACTOR_BITS = 68
REQUIRE_UNCACHED_FACTOR_INPUTS = True
UPPER_RECORDS_SHA256 = "a8a38a3a1cab38a11a65418dc211e6d3d828d5d17e07c1236dd4c24b3e55a3c1"

CASES = (
    {
        "index": 171,
        "state_id": "46d4ac2f7dd498e9a5575e277c39efe0cc6794a8ca6bba7dff7f88e87c638cb6",
        "work_sha256": "2407634b83e4f50080bec336e2b9c5c1be90c5a8633dcc7c2ce50e98dda9005d",
        "operations": 29,
        "factor_inputs": 15,
        "max_factor_bits": 68,
        "upper_closures": 4,
        "trace_sha256": "a48ae62bf95776db7659c599845b47e589e674fb3a1df4bb1b3af1c3735f5bf5",
    },
    {
        "index": 172,
        "state_id": "97efad9ddfb1ed4e918d7e7f5b9aeed40c9bd642d0c3b41aec2ad6d58748d10e",
        "work_sha256": "de71f9e4a14919bb43a3e0c94d6643d9af20e3f5b4fbfc09bf8cc5e900f61908",
        "operations": 22,
        "factor_inputs": 12,
        "max_factor_bits": 68,
        "upper_closures": 3,
        "trace_sha256": "dae871be1f2a6f0e1bd265370b3f48299daa4902b7ad8bf34f1a1fa47b814bfc",
    },
)


def file_sha(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def canonical_digest(value):
    return sha256(json.dumps(
        value, sort_keys=True, separators=(",", ":"), ensure_ascii=True,
        allow_nan=False,
    ).encode("ascii")).hexdigest()


def main():
    optimised = run(
        [sys.executable, "-O", str(Path(__file__).resolve())],
        stdout=PIPE, stderr=PIPE, text=True, timeout=5, check=False,
    )
    assert optimised.returncode != 0
    assert "next two bounded DFS closures refuse optimised Python" in optimised.stderr
    pins = {
        FRONTIER_PATH: FRONTIER_SHA256,
        AUDIT_PATH: AUDIT_SHA256,
        PRIOR_PATH: PRIOR_SHA256,
    }
    assert {path: file_sha(path) for path in pins} == pins
    protected = {**pins, Path(__file__).resolve(): file_sha(Path(__file__).resolve())}

    prior = run_path(str(PRIOR_PATH))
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
    assert len(new_indices | PREVIOUS_CLOSED_INDICES) == 8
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
            if REQUIRE_UNCACHED_FACTOR_INPUTS:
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
                    upper_records.append(prior["exact_upper_bound_record"](
                        item["state"], runtime, functions, exact_factors))
                work = result["replacement"] + work[1:]
        finally:
            if old_callback is None:
                helper_globals.pop("certified_factors", None)
            else:
                helper_globals["certified_factors"] = old_callback

        assert not work and len(trace) == case["operations"]
        trace_digest = canonical_digest(trace)
        if not case["trace_sha256"]:
            raise AssertionError(
                f"fill trace_sha256 for index {case['index']}: {trace_digest}")
        assert trace_digest == case["trace_sha256"]
        assert len(upper_records) == case["upper_closures"]
        assert len(factor_inputs) == case["factor_inputs"], \
            (case["index"], len(factor_inputs),
             max(value.bit_length() for value in factor_inputs))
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
        "a55 next two bounded DFS closures: PASS "
        "(frontier indices 171,172; operations 29,22; "
        "logical remainder 169; max factor input 68 bits)"
    )


if __name__ == "__main__":
    main()
