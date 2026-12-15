#!/usr/bin/env python3
"""Bounded feasibility audit for the closest saved a=55 continuation."""

if not __debug__:
    raise RuntimeError("assertions are proof obligations; do not run with -O")

from hashlib import sha256
from math import gcd
from pathlib import Path
from runpy import run_path
from time import monotonic

DIRECTORY = Path(__file__).resolve().parent
AUDIT_PATH = DIRECTORY / "erdos1052-a55-saved-head-terminal-audit-replay.py"
AUDIT_SHA256 = "ebcaa6dc95f1ab4dd84da30b8204dc209d75d94ad055da34b1020904e228b4ec"
SAMPLE_TRANSITIONS = 100_000
EXPECTED_SAVED_VECTOR = [44, 27, 1] + [0] * 28
EXPECTED_SAMPLE_VECTOR = [97, 44, 0, 4] + [0] * 27
EXPECTED_BINARY_FACTORS = (
    37, 43, 47, 53, 61, 71, 1297, 183361, 991721677,
    53681578990427251, 22650191808103744518078542605351,
    31821683207738780445140143019160707736408722977920688323798373,
)


def file_sha(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def count_3_11(limit):
    """Count 3^a*11^b <= limit, with exact finite integer loops."""
    total = 0
    power_11 = 1
    while power_11 <= limit:
        quotient = limit // power_11
        power_3 = 1
        while power_3 <= quotient:
            total += 1
            power_3 *= 3
        power_11 *= 11
    return total


def count_3_11_23(limit):
    return count_3_11(limit) + (
        count_3_11(limit // 23) if limit >= 23 else 0
    )


def disjoint_family_lower_bound(limit, binary_factors):
    # Family A: e_29 >= 1, every index >=4 zero; 3,11 and binary 23 free.
    family_a = 0
    power_29 = 29
    while power_29 <= limit:
        family_a += count_3_11_23(limit // power_29)
        power_29 *= 29

    # Family B: e_29=0, a nonempty subset of the exponent-one factors at
    # indices >=4, every other high index zero; 3,11 and 23 free.
    family_b = 0
    valid_subsets = 0
    for mask in range(1, 1 << len(binary_factors)):
        product = 1
        for index, prime in enumerate(binary_factors):
            if mask >> index & 1:
                product *= prime
                if product > limit:
                    break
        if product <= limit:
            valid_subsets += 1
            family_b += count_3_11_23(limit // product)
    return family_a, family_b, valid_subsets


def main():
    assert file_sha(AUDIT_PATH) == AUDIT_SHA256
    audit = run_path(str(AUDIT_PATH))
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

    work = state["work"][0]
    assert work["state"]["id"] == (
        "b721430ba19a0990c80f2a4fa610047dea66254ea2b1df7327f02ac49a9aea53"
    )
    assert work["kind"] == "candidate_continuation"
    assert work["cursor"]["position"] == {
        "phase": "smooth1", "smooth": EXPECTED_SAVED_VECTOR, "cost": 1,
    }
    arguments = module.v3.core.decode_spec(work)
    cursor_module = module.v3.core.cursor
    allowed = cursor_module._allowed(arguments)
    space = cursor_module.SmoothSpace(
        allowed, (arguments["maximum"] + 1) // 2
    )
    assert len(space.items) == 31
    assert space.items[:4] == (
        (3, 400), (11, 400), (23, 1), (29, 400),
    )
    # There is exactly one cost transition per smooth vector here.  Thus the
    # vector counts below are also counts of distinct remaining transitions.
    assert arguments["budget"] - len(arguments["required"]) == 1
    assert space.limit.bit_length() == 400
    binary_factors = tuple(
        prime for index, (prime, exponent) in enumerate(space.items)
        if index >= 4 and exponent == 1
    )
    assert binary_factors == EXPECTED_BINARY_FACTORS

    family_a, family_b, valid_subsets = disjoint_family_lower_bound(
        space.limit, binary_factors
    )
    assert family_a == 782_167
    assert family_b == 32_559_849
    assert valid_subsets == 3_750
    assert family_a + family_b == 33_342_016

    started = monotonic()
    cursor = work["cursor"]
    yielded = cache_hits = cached_primes = cached_nonpowers = unknown = 0
    for _step in range(SAMPLE_TRANSITIONS):
        item, cursor = cursor_module.next_candidate(cursor, **arguments)
        if item is not None:
            yielded += 1
            row, _base = item
            classification = cache["classifications"].get(str(row))
            if classification is None:
                unknown += 1
            else:
                cache_hits += 1
                if classification["kind"] == "prime":
                    cached_primes += 1
                elif classification["kind"] == "not_prime_power":
                    cached_nonpowers += 1
                else:
                    raise AssertionError("unexpected cached classification")
        assert cursor is not None
    elapsed = monotonic() - started

    assert yielded == cache_hits == 513
    assert cached_primes == 6 and cached_nonpowers == 507 and unknown == 0
    assert cursor["position"] == {
        "phase": "smooth1", "smooth": EXPECTED_SAMPLE_VECTOR, "cost": 1,
    }
    assert gcd(arguments["minimum"], 2) == gcd(arguments["maximum"], 2) == 1

    assert {path: file_sha(path) for path in audit["PINS"]} == before_pins
    assert audit["snapshot_bundle"](audit["BRANCH_ROOT"]) == before_bundle
    assert file_sha(cache_path) == branch["cache_sha256"]
    print(
        "a55 parent feasibility: PASS "
        f"(lower_bound={family_a + family_b}, sample_seconds={elapsed:.3f})"
    )


if __name__ == "__main__":
    main()
