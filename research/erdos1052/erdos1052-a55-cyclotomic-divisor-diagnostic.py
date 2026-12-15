#!/usr/bin/env python3
"""Bounded exact divisor diagnostic for the 196 a55 missing layers."""

if not __debug__:
    raise RuntimeError("cyclotomic divisor diagnostic refuses optimised Python")

from hashlib import sha256
from math import gcd, prod
from pathlib import Path
from runpy import run_path

from sympy import Symbol, cyclotomic_poly


DIRECTORY = Path(__file__).resolve().parent
UNIFORM_PATH = DIRECTORY / "erdos1052-a55-uniform-multilayer-sieve-replay.py"
UNIFORM_SHA256 = "ed960689714a178e58f4a56e5270be33d2997e0ad15c82d7f70ace41e079a293"
AUDIT_PATH = DIRECTORY / "erdos1052-a55-saved-head-terminal-audit-replay.py"
AUDIT_SHA256 = "ebcaa6dc95f1ab4dd84da30b8204dc209d75d94ad055da34b1020904e228b4ec"

SMALL_FACTORS = {
    (49391, 26, 2): (2, 337, 3619393),
    (7241830529, 14, 2): (2, 821, 1733, 2309, 7981804133),
    (7241830529, 15, 5):
        (5, 151, 1201, 29671, 187769958151, 544433922570490171),
    (41275621, 35, 7):
        (211, 18397, 1381871, 921859465297376749693133571721973),
    (7241830529, 21, 7):
        (42349861, 4406359666370423208965603,
         772962120749504443841926319),
    (5393, 33, 33):
        (433200478427422132980271563222323724783089083300970958900935824324851308449,),
}
SHARED_PRIMES = {
    97, 113, 149, 257, 277, 373, 409, 509, 557, 593, 641, 733,
    761, 1217, 5153,
}
EXPECTED_INTERVAL_SHARED = {409: 46, 733: 42, 1217: 39}


def file_sha(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def cyclotomic_value(base, half_order):
    variable = Symbol("x")
    value = int(cyclotomic_poly(2 * half_order, variable).subs(variable, base))
    assert value > 1
    return value


def strip(value, primes):
    valuations = []
    for prime in sorted(primes):
        exponent = 0
        while value % prime == 0:
            value //= prime
            exponent += 1
        if exponent:
            valuations.append((prime, exponent))
    return value, tuple(valuations)


def interval_power(base, lower, upper):
    value, exponent = base, 1
    while value < lower:
        value *= base
        exponent += 1
        assert exponent <= 512
    return (exponent, value) if value <= upper else None


def main():
    assert file_sha(UNIFORM_PATH) == UNIFORM_SHA256
    assert file_sha(AUDIT_PATH) == AUDIT_SHA256
    uniform = run_path(str(UNIFORM_PATH))
    audit = run_path(str(AUDIT_PATH))
    before_pins = {path: file_sha(path) for path in audit["PINS"]}
    assert before_pins == audit["PINS"]
    before_bundle = audit["snapshot_bundle"](audit["BRANCH_ROOT"])

    module = audit["load_branch_module"]()
    branch, origin, store_manifest, state = audit["replay_head"](module)
    cache_path = audit["LIVE_ROOT"] / "cache.json"
    audit["validate_expected_head"](
        module, branch, origin, store_manifest, file_sha(cache_path)
    )
    work = state["work"][0]
    arguments = module.v3.core.decode_spec(work)
    residual = module.v3.core.decode_fraction(work["state"]["residual"])
    support = {prime for prime, _ in map(tuple, work["acceptance"]["required"])}
    fixed_odd = set(work["state"]["bases"]) | support
    unavailable = fixed_odd | {2}
    audit["gp_certify_primes"](fixed_odd)
    row_min, row_max = arguments["minimum"], arguments["maximum"]
    row_bound = (2**18 - 1) * residual.denominator * (row_max + 1)

    records = []
    for base in sorted(support):
        row, exponent = base * base, 2
        while row <= row_bound:
            if row > row_min and module.v3.core.GENERIC["dyadic_cost"](row) == 1:
                layers = tuple(
                    divisor for divisor in uniform["divisors"](exponent)
                    if divisor >= 2 and (exponent // divisor) % 2 == 1
                )
                missing = tuple(
                    divisor for divisor in layers
                    if not any(
                        uniform["has_exact_order"](base, recipient, divisor)
                        for recipient in fixed_odd
                    )
                )
                if len(missing) == 1:
                    half_order = missing[0]
                    component = cyclotomic_value(base, half_order)
                    cofactor, removed = strip(component, unavailable)
                    records.append({
                        "key": (base, exponent, half_order),
                        "component": component,
                        "cofactor": cofactor,
                        "removed": removed,
                    })
            exponent += 1
            row *= base

    assert len(records) == 196
    assert len({(record["key"][0], record["key"][2]) for record in records}) == 196
    assert min(record["component"].bit_length() for record in records) == 32
    assert max(record["component"].bit_length() for record in records) == 894
    assert sum(record["component"].bit_length() <= 256 for record in records) == 6
    assert sum(record["component"].bit_length() <= 512 for record in records) == 72
    assert sum(record["component"].bit_length() - 1 for record in records) == 116373
    assert sum(record["cofactor"].bit_length() - 1 for record in records) == 116313
    assert all(record["cofactor"] > 1 for record in records)

    certified_values = {prime for factors in SMALL_FACTORS.values() for prime in factors}
    audit["gp_certify_primes"](certified_values)
    eliminated = set()
    by_key = {record["key"]: record for record in records}
    assert set(SMALL_FACTORS) == {
        record["key"] for record in records
        if record["component"].bit_length() <= 256
    }
    for key, factors in SMALL_FACTORS.items():
        record = by_key[key]
        assert prod(factors) == record["component"]
        base, _exponent, half_order = key
        possible = []
        for prime in factors:
            if prime in unavailable:
                continue
            if not uniform["has_exact_order"](base, prime, half_order):
                continue
            power = interval_power(prime, row_min, row_max)
            if power is not None:
                possible.append((prime, power))
        assert not possible
        eliminated.add(key)
    assert len(eliminated) == 6

    remaining = [record for record in records if record["key"] not in eliminated]
    assert len(remaining) == 190
    assert all(record["key"][2] == record["key"][1] for record in remaining)
    assert sum(record["component"].bit_length() - 1 for record in remaining) == 115552
    assert sum(record["cofactor"].bit_length() - 1 for record in remaining) == 115497

    gcd_hits = []
    for index, record in enumerate(remaining):
        for previous in remaining[:index]:
            common = gcd(record["cofactor"], previous["cofactor"])
            if common > 1:
                gcd_hits.append((previous["key"], record["key"], common))
    assert len(gcd_hits) == 19
    assert {common for _left, _right, common in gcd_hits} == SHARED_PRIMES
    audit["gp_certify_primes"](SHARED_PRIMES)

    cursor_inputs = module.v3.core.cursor.candidate_inputs(**arguments)
    allowed = tuple(sorted(module.v3.core.cursor._allowed(cursor_inputs).items()))
    assert len(allowed) == 31
    shared_interval = {}
    for prime in sorted(SHARED_PRIMES):
        power = interval_power(prime, row_min, row_max)
        if power is None:
            continue
        exponent, row = power
        remainder, _factors = uniform["smooth_factorisation"]((row + 1) // 2, allowed)
        assert remainder > 1
        shared_interval[prime] = exponent
    assert shared_interval == EXPECTED_INTERVAL_SHARED

    for record in remaining:
        record["cofactor"], _removed = strip(record["cofactor"], SHARED_PRIMES)
    assert all(record["cofactor"] > 1 for record in remaining)
    candidate_base_bound = sum(
        record["cofactor"].bit_length() - 1 for record in remaining
    )
    assert candidate_base_bound == 115219
    assert row_max < 3 * row_min
    assert all(record["component"] < row_min**3 for record in remaining)
    assert 2 * len(remaining) == 380

    assert {path: file_sha(path) for path in audit["PINS"]} == before_pins
    assert audit["snapshot_bundle"](audit["BRANCH_ROOT"]) == before_bundle
    assert file_sha(cache_path) == branch["cache_sha256"]
    print(
        "a55 cyclotomic divisor diagnostic: PASS "
        "(6/196 records eliminated; 15 shared factors eliminated; "
        "190 components remain, prime-power bound 115219, prime-row bound 380)"
    )


if __name__ == "__main__":
    main()
