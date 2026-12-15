#!/usr/bin/env python3
"""Certify exact-abundance upper-bound closures in the derived a55 frontier."""

if not __debug__:
    raise RuntimeError("derived upper-bound closures replay refuses optimised Python")

from collections import Counter
from copy import deepcopy
from hashlib import sha256
import json
from math import gcd, prod
from pathlib import Path
from runpy import run_path
from subprocess import PIPE, run
import sys

from sympy import factorint


DIRECTORY = Path(__file__).resolve().parent
ARTIFACT_PATH = (
    DIRECTORY / "checkpoints" / "a55-certified-derived-frontier-20261206-01.json"
)
ARTIFACT_SHA256 = "5c46f586405fc0f1dbdc8a7f3682fb9b622b962b97396e9c4a24dfccd8e324cc"
ARTIFACT_DIGEST = "f5614860eea1ca969d1e65777439503bc646dce6ddf9c1bc838fafc90f1cf6f8"
AUDIT_PATH = DIRECTORY / "erdos1052-a55-saved-head-terminal-audit-replay.py"
AUDIT_SHA256 = "ebcaa6dc95f1ab4dd84da30b8204dc209d75d94ad055da34b1020904e228b4ec"
GENERIC_PATH = DIRECTORY / "erdos1052-fixed-exponent-abundance.py"
GENERIC_SHA256 = "c94138a1e66589a1702b4eba68a27902114d5a0cadbb7f2c830ca5c7c9b78bc3"

EXPECTED_SOURCE_ITEMS = 193
EXPECTED_DERIVED_ITEMS = 189
EXPECTED_DERIVED_WORK_SHA256 = (
    "eaee45b783cf05afef9b96175bc77ff84a04dc8fb63405b27cc3b61515ff8595"
)
EXPECTED_KINDS = {"candidate_continuation": 7, "state": 182}
EXPECTED_REMOVED = (
    (0, "b721430ba19a0990c80f2a4fa610047dea66254ea2b1df7327f02ac49a9aea53"),
    (36, "7ab30e939d33b3665f549a17c83483226ff99aad1143272652fc681e81649442"),
    (59, "96648dff058189fb6bf02bb3c81ff5a256b8f16e966be5e01ef954e465ecfe32"),
    (96, "953d176b0b4914a748119ce626e3f7e4b2abeb79c428da711980373d9bae266c"),
)
EXPECTED_CLOSURES = (
    (60, "4dc98abf2b8ae38c2535e286790ec17df7a108d45993d6d00207693d12410b77"),
    (62, "e69b1fe508dd14b21aa9ab661e1b8c6182b90d7dea9e1cf65c17743751adb21d"),
    (63, "645af20b107a39877d27067c1537a0df2cb2bed8f07fcdf317084fe4da04bcca"),
    (92, "f9fcf11bba78c51106d0d5d60f13455e33cd8aa36dd2219a771f2596902e4149"),
    (113, "75498c66b02a2ea71dcb3528634fab5b03fadad4909656784649e232a27f9d9b"),
    (129, "b27ec12236063ef1dbe736d6a5d06f42f3b9e3f0c8aba43997c95fcfb33abc00"),
    (141, "df64309053b561208b95e842cb8db2fd9599ac81fd4d880b6d5b5ffd2ff93512"),
    (142, "315bab9e7aacd0899b14f213217c6d52f7fc50a3fa0d9309f783323b2f8c0f1a"),
    (160, "8ae7eb4d1c35a937fb4ae18ce794035cbbfeeefcce7b24f5acc491ed2ab4a6d9"),
    (168, "fe33959272900ab8b2508363203bbac05d4d3b26cc367d43783183c16b7e8645"),
    (170, "c4a0ae958ac6777ba01dbf757cd49a7bbfbd98dbf0b348803c202b195eedc26e"),
    (187, "fefa3d9fd63f5e2723ef10b68f5ea84b4a81f377b2ce226e8d8e36e05a49d0db"),
)
EXPECTED_RESULT_SHA256 = "378b39f3b9327728bc253dc9228d40f8461677edb25ad3cb0d61c3f93deba028"
MAX_FACTOR_BITS = 80
MAX_FACTOR_INPUTS = 256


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
    assert "derived upper-bound closures replay refuses optimised Python" in result.stderr


def physical_row_bases(state):
    extracted = []
    for row in state["rows"]:
        matches = []
        for base in state["bases"]:
            value, exponent = row, 0
            while value % base == 0:
                value //= base
                exponent += 1
            if value == 1 and exponent:
                matches.append((base, exponent))
        assert len(matches) == 1
        extracted.append(matches[0])
    assert len({base for base, _exponent in extracted}) == len(extracted)
    assert set(state["bases"]) == {5} | {base for base, _exponent in extracted}
    return tuple(extracted)


def main():
    verify_optimisation_refusal()
    assert file_sha(ARTIFACT_PATH) == ARTIFACT_SHA256
    assert file_sha(AUDIT_PATH) == AUDIT_SHA256
    assert file_sha(GENERIC_PATH) == GENERIC_SHA256
    audit = run_path(str(AUDIT_PATH))
    before_pins = {path: file_sha(path) for path in audit["PINS"]}
    assert before_pins == audit["PINS"]
    before_bundle = audit["snapshot_bundle"](audit["BRANCH_ROOT"])
    protected = {
        ARTIFACT_PATH: file_sha(ARTIFACT_PATH),
        AUDIT_PATH: file_sha(AUDIT_PATH),
        GENERIC_PATH: file_sha(GENERIC_PATH),
        Path(__file__).resolve(): file_sha(Path(__file__).resolve()),
    }

    module = audit["load_branch_module"]()
    branch, origin, store_manifest, source_state = audit["replay_head"](module)
    audit["validate_expected_head"](
        module, branch, origin, store_manifest,
        file_sha(audit["LIVE_ROOT"] / "cache.json"),
    )
    assert len(source_state["work"]) == EXPECTED_SOURCE_ITEMS

    artifact = json.loads(ARTIFACT_PATH.read_text())
    assert artifact["digest"] == ARTIFACT_DIGEST
    assert canonical_digest({
        key: value for key, value in artifact.items() if key != "digest"
    }) == ARTIFACT_DIGEST
    assert artifact["source"]["work_items"] == EXPECTED_SOURCE_ITEMS
    assert artifact["source"]["work_sha256"] == canonical_digest(source_state["work"])
    assert artifact["derived_frontier"]["work_items"] == EXPECTED_DERIVED_ITEMS
    assert artifact["derived_frontier"]["work_sha256"] == EXPECTED_DERIVED_WORK_SHA256

    # Reconstruct the ordered 189 items from the pinned 193-item source rather
    # than trusting only the derived document's embedded list.
    removed = tuple(
        (item["source_index"], item["state_id"])
        for item in artifact["removed"]
    )
    assert removed == EXPECTED_REMOVED
    remove_indices = {index for index, _state_id in removed}
    for index, state_id in removed:
        assert source_state["work"][index]["state"]["id"] == state_id
    reconstructed = [
        deepcopy(work) for index, work in enumerate(source_state["work"])
        if index not in remove_indices
    ]
    assert reconstructed == artifact["derived_frontier"]["items"]
    assert canonical_digest(reconstructed) == EXPECTED_DERIVED_WORK_SHA256
    assert Counter(item["kind"] for item in reconstructed) == EXPECTED_KINDS
    assert all(item["kind"] == "state" for index, item in enumerate(reconstructed)
               if index in {value[0] for value in EXPECTED_CLOSURES})
    assert {state_id for _index, state_id in EXPECTED_CLOSURES}.isdisjoint(
        {state_id for _index, state_id in EXPECTED_REMOVED}
    )

    cache = module.semantic.read_canonical(
        audit["LIVE_ROOT"] / "cache.json", "branch cache")
    factor_inputs = {}
    certified_primes = {5}

    def exact_factors(value):
        assert type(value) is int and value >= 1
        if value in factor_inputs:
            return factor_inputs[value]
        saved = cache["factors"].get(str(value))
        if saved is not None:
            factors = tuple(tuple(pair) for pair in saved)
        else:
            assert value.bit_length() <= MAX_FACTOR_BITS
            factors = tuple(sorted(
                (int(prime), int(exponent))
                for prime, exponent in factorint(value).items()
            ))
        assert prod(prime**exponent for prime, exponent in factors) == value
        assert len({prime for prime, _exponent in factors}) == len(factors)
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

    results = []
    actual_closures = []
    try:
        for derived_index, work in enumerate(reconstructed):
            if work["kind"] != "state":
                continue
            state = work["state"]
            row_bases = physical_row_bases(state)
            certified_primes.update(base for base, _exponent in row_bases)
            residual = module.v3.core.decode_fraction(state["residual"])
            assert residual > 1 and gcd(residual.numerator, residual.denominator) == 1

            denominator_factors = exact_factors(residual.denominator)
            exponents = dict(denominator_factors)
            bases = set(state["bases"])
            for base, minimum_exponent in runtime.case["minima"].items():
                if base not in bases:
                    exponents[base] = max(
                        exponents.get(base, 0), minimum_exponent)
            if runtime.case["repeated_only"]:
                exponents = {
                    base: max(2, exponent) for base, exponent in exponents.items()
                }
            required = tuple(sorted(exponents.items()))
            if len(required) > state["budget"]:
                continue
            minimum = max(
                state["previous"] + 2,
                (residual.numerator - 1) //
                (residual.numerator - residual.denominator),
            ) | 1
            saturated = tuple(sorted(
                base for base in bases if residual.numerator % base))
            forbidden = prod(saturated)
            unavailable = prod(bases) * prod(exponents)
            small_saturated = tuple(base for base in saturated if base <= 13)
            parity = (
                int(residual.numerator % 3 != residual.denominator % 3)
                if 3 in saturated else None
            )
            unpaid = max(
                (base for base in bases if residual.numerator % base == 0),
                default=0,
            )
            if 2 * unpaid - 1 <= minimum:
                unpaid = 0
            bound = functions["upper_bound"](
                required, state["budget"], minimum, small_saturated,
                unavailable, forbidden, unpaid, parity,
                runtime.case["repeated_only"],
            )
            prepared = module.v3.core.prepare_state(work, runtime)
            is_upper_closed = bound < residual
            assert (prepared["outcome"] == {
                "kind": "closed", "reason": "upper_bound"
            }) == is_upper_closed
            if not is_upper_closed:
                continue

            actual_closures.append((derived_index, state["id"]))
            gap = residual - bound
            assert gap > 0
            results.append({
                "derived_index": derived_index,
                "state_id": state["id"],
                "residual": [residual.numerator, residual.denominator],
                "bound": [bound.numerator, bound.denominator],
                "gap": [gap.numerator, gap.denominator],
                "minimum": minimum,
                "budget": state["budget"],
                "required": [list(pair) for pair in required],
            })
    finally:
        if old_callback is None:
            helper_globals.pop("certified_factors", None)
        else:
            helper_globals["certified_factors"] = old_callback

    assert tuple(actual_closures) == EXPECTED_CLOSURES
    result_digest = canonical_digest(results)
    if not EXPECTED_RESULT_SHA256:
        raise AssertionError(f"fill EXPECTED_RESULT_SHA256={result_digest}")
    assert result_digest == EXPECTED_RESULT_SHA256
    assert len(results) == 12
    assert max(value.bit_length() for value in factor_inputs) <= MAX_FACTOR_BITS
    assert len(factor_inputs) <= MAX_FACTOR_INPUTS
    audit["gp_certify_primes"](certified_primes)

    assert {path: file_sha(path) for path in audit["PINS"]} == before_pins
    after_bundle = audit["snapshot_bundle"](audit["BRANCH_ROOT"])
    assert after_bundle == before_bundle, {
        "changed": sorted(
            name for name in set(before_bundle) | set(after_bundle)
            if before_bundle.get(name) != after_bundle.get(name)
        )
    }
    assert {path: file_sha(path) for path in protected} == protected
    print(
        "a55 derived upper-bound closures: PASS "
        f"(193 - 4 = 189; kinds={EXPECTED_KINDS}; exact closures=12; "
        f"logical remainder=177; result_sha256={result_digest})"
    )


if __name__ == "__main__":
    main()
