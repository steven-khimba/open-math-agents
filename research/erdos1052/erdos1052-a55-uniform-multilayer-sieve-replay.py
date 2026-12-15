#!/usr/bin/env python3
"""Uniform first-row sieve for every smooth1 child of the saved a=55 parent."""

if not __debug__:
    raise RuntimeError("uniform multilayer sieve refuses optimised Python")

from hashlib import sha256
from math import gcd, prod
from pathlib import Path
from runpy import run_path


DIRECTORY = Path(__file__).resolve().parent
AUDIT_PATH = DIRECTORY / "erdos1052-a55-saved-head-terminal-audit-replay.py"
AUDIT_SHA256 = "ebcaa6dc95f1ab4dd84da30b8204dc209d75d94ad055da34b1020904e228b4ec"
EXPECTED_COUNTS = {
    "cost_one_rows": 634,
    "two_missing_layers": 432,
    "top_layer_only": 191,
    "lower_layer_only": 5,
    "no_missing_layer": 6,
    "one_missing_layers": 196,
    "candidate_prime_base_bound": 122287,
    "candidate_prime_row_bound": 382,
    "cached_eligible_primes": 14,
}
EXPECTED_LOWER = (
    (49391, 26, 2),
    (41275621, 35, 7),
    (7241830529, 14, 2),
    (7241830529, 15, 5),
    (7241830529, 21, 7),
)
EXPECTED_ZERO = (
    (41275621, 23),
    (41275621, 29),
    (41275621, 33),
    (7241830529, 23),
    (43566774524335144948371487, 6),
    (43566774524335144948371487, 8),
)
MAX_EXPONENT = 1024
MAX_COST_ONE_ROWS = 1000


def file_sha(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def prime_divisors(value):
    result = []
    divisor = 2
    while divisor * divisor <= value:
        if value % divisor == 0:
            result.append(divisor)
            while value % divisor == 0:
                value //= divisor
        divisor = 3 if divisor == 2 else divisor + 2
    if value > 1:
        result.append(value)
    return tuple(result)


def divisors(value):
    small, large = [], []
    divisor = 1
    while divisor * divisor <= value:
        if value % divisor == 0:
            small.append(divisor)
            if divisor * divisor != value:
                large.append(value // divisor)
        divisor += 1
    return tuple(small + large[::-1])


def has_exact_order(base, recipient, half_order):
    order = 2 * half_order
    if base == recipient or (recipient - 1) % order:
        return False
    if pow(base, half_order, recipient) != recipient - 1:
        return False
    return all(
        pow(base, order // prime, recipient) != 1
        for prime in prime_divisors(order)
    )


def strip_fixed(value, fixed):
    valuations = []
    for prime in sorted(fixed):
        exponent = 0
        while value % prime == 0:
            value //= prime
            exponent += 1
        if exponent:
            valuations.append((prime, exponent))
    return value, tuple(valuations)


def smooth_factorisation(value, allowed):
    factors = []
    for prime, maximum in allowed:
        exponent = 0
        while value % prime == 0:
            value //= prime
            exponent += 1
        if exponent:
            assert exponent <= maximum
            factors.append((prime, exponent))
    return value, tuple(factors)


def main():
    assert file_sha(AUDIT_PATH) == AUDIT_SHA256
    audit = run_path(str(AUDIT_PATH))
    before_pins = {path: file_sha(path) for path in audit["PINS"]}
    assert before_pins == audit["PINS"]
    before_bundle = audit["snapshot_bundle"](audit["BRANCH_ROOT"])

    module = audit["load_branch_module"]()
    branch, origin, store_manifest, state = audit["replay_head"](module)
    cache_path = audit["LIVE_ROOT"] / "cache.json"
    cache = module.semantic.read_canonical(cache_path, "branch cache")
    audit["validate_expected_head"](
        module, branch, origin, store_manifest, file_sha(cache_path)
    )

    work = state["work"][0]
    assert work["kind"] == "candidate_continuation"
    parent = work["state"]
    arguments = module.v3.core.decode_spec(work)
    residual = module.v3.core.decode_fraction(parent["residual"])
    support_factors = tuple(map(tuple, work["acceptance"]["required"]))
    support = {prime for prime, _ in support_factors}
    used = set(parent["bases"])
    fixed_available = used | support
    assert parent["budget"] == 19 and len(support) == 18
    assert used.isdisjoint(support) and max(support) < arguments["minimum"]
    assert arguments["budget"] == arguments["row_limit"] == 19
    assert len(arguments["required"]) == 18
    assert arguments["minimum"] % 2 == arguments["maximum"] % 2 == 1
    row_min, row_max = arguments["minimum"], arguments["maximum"]

    # Reconstruct the algebra which makes every accepted smooth1 prime-power
    # child saturated.  The 31 allowed factors are exactly the 18 denominator
    # bases plus the 13 used bases occurring once in the parent numerator.
    cursor_inputs = module.v3.core.cursor.candidate_inputs(**arguments)
    allowed = tuple(sorted(module.v3.core.cursor._allowed(cursor_inputs).items()))
    allowed_map = dict(allowed)
    position = work["cursor"]["position"]
    assert position["phase"] == "smooth1" and position["cost"] == 1
    start_vector = tuple(position["smooth"])
    assert len(start_vector) == len(allowed)
    numerator_used = set()
    for base in used:
        value = residual.numerator
        exponent = 0
        while value % base == 0:
            value //= base
            exponent += 1
        if exponent:
            assert exponent == 1
            numerator_used.add(base)
    assert set(allowed_map) == support | numerator_used
    assert all(allowed_map[base] == 1 for base in numerator_used)
    assert residual.numerator == 2**19 * prod(numerator_used)
    assert residual.denominator == prod(
        prime**exponent for prime, exponent in support_factors
    )
    assert work["acceptance"]["forbidden"] == prod(used - numerator_used)
    assert all(
        classification.get("kind") in {"prime", "not_prime_power"}
        for classification in cache["classifications"].values()
    )

    # These are the fixed primes used in every exact-order availability test.
    audit["gp_certify_primes"](fixed_available)

    # If a child can complete, its least future row x satisfies
    # R <= (1+1/x)^18 <= 1+(2^18-1)/x.  The positive numerator of
    # R-1 is an integer, so 1/(R-1) <= D(y+1) <= D(row_max+1).
    row_bound = (2**18 - 1) * residual.denominator * (row_max + 1)
    assert row_bound.bit_length() == 898
    assert row_min**3 > row_bound + 1
    assert row_max < 3 * row_min

    cost_one_rows = []
    multiple_missing, top_only, lower_only, zero_missing = [], [], [], []
    for base in sorted(support):
        row = base * base
        exponent = 2
        while row <= row_bound:
            assert exponent <= MAX_EXPONENT
            if row > row_min and module.v3.core.GENERIC["dyadic_cost"](row) == 1:
                layers = tuple(
                    divisor for divisor in divisors(exponent)
                    if divisor >= 2 and (exponent // divisor) % 2 == 1
                )
                missing = tuple(
                    divisor for divisor in layers
                    if not any(
                        has_exact_order(base, recipient, divisor)
                        for recipient in fixed_available
                    )
                )
                record = (base, exponent, row, layers, missing)
                cost_one_rows.append(record)
                if len(missing) >= 2:
                    multiple_missing.append(record)
                elif len(missing) == 1 and missing[0] == exponent:
                    top_only.append(record)
                elif len(missing) == 1:
                    lower_only.append(record)
                else:
                    zero_missing.append(record)
            exponent += 1
            row *= base
    assert len(cost_one_rows) <= MAX_COST_ONE_ROWS
    assert len(cost_one_rows) == EXPECTED_COUNTS["cost_one_rows"]
    assert len(multiple_missing) == EXPECTED_COUNTS["two_missing_layers"]
    assert len(top_only) == EXPECTED_COUNTS["top_layer_only"]
    assert len(lower_only) == EXPECTED_COUNTS["lower_layer_only"]
    assert len(zero_missing) == EXPECTED_COUNTS["no_missing_layer"]
    one_missing = top_only + lower_only
    assert len(one_missing) == EXPECTED_COUNTS["one_missing_layers"]

    # In the exponent-one subcase a missing lower layer would force
    # y | base^d+1, but all five such layer values are below the interval.
    assert tuple((base, exponent, missing[0])
                 for base, exponent, _row, _layers, missing in lower_only) \
        == EXPECTED_LOWER
    assert all(base**missing[0] + 1 < row_min
               for base, _exponent, _row, _layers, missing in lower_only)

    # When no primitive layer is missing, strip every possible fixed odd
    # recipient from the complete odd successor.  Any remainder would have
    # to divide the single new-base part b^f=y of the saturated child's
    # numerator.  Each of the six remainders exceeds row_max.
    assert tuple((base, exponent) for base, exponent, *_ in zero_missing) \
        == EXPECTED_ZERO
    zero_remainders = []
    for base, exponent, row, _layers, _missing in zero_missing:
        assert (row + 1) % 2 == 0
        remainder, valuations = strip_fixed((row + 1) // 2, fixed_available)
        assert valuations and remainder > row_max
        zero_remainders.append((base, exponent, remainder))

    # For an arbitrary accepted prime-power row y=b^f, every remaining
    # completion forces its single new prime base b to divide one of the 196
    # fixed missing-layer successors.  omega(n) <= floor(log_2 n), giving the
    # following deliberately coarse union bound.  Since row_max/row_min < 3,
    # each odd b has at most one exponent f with b^f in the parent interval.
    candidate_prime_base_bound = sum(
        (base**missing[0] + 1).bit_length() - 1
        for base, _exponent, _row, _layers, missing in one_missing
    )
    assert candidate_prime_base_bound \
        == EXPECTED_COUNTS["candidate_prime_base_bound"]

    # In the exponent-one subcase b=y is itself at least row_min.  The five
    # lower-layer successors are too small, while every top-layer successor is
    # at most row_bound+1 < row_min^3, so at most two interval primes occur per
    # top-layer row.
    candidate_prime_row_bound = 2 * len(top_only)
    assert candidate_prime_row_bound \
        == EXPECTED_COUNTS["candidate_prime_row_bound"]

    # The pinned cache is not complete coverage, but all currently known
    # eligible prime rows are outside the necessary divisor union.
    compulsory = prod(support)
    forbidden = work["acceptance"]["forbidden"]
    cached_eligible = []
    for text, classification in cache["classifications"].items():
        q = int(text)
        if classification.get("kind") != "prime" or not row_min <= q <= row_max:
            continue
        if gcd(q, compulsory) != 1 or gcd(q + 1, forbidden) != 1:
            continue
        remainder, factors = smooth_factorisation((q + 1) // 2, allowed)
        if remainder == 1:
            cached_eligible.append((q, factors))
    cached_eligible.sort()
    assert len(cached_eligible) == EXPECTED_COUNTS["cached_eligible_primes"]
    for _q, factors in cached_eligible:
        factor_map = dict(factors)
        vector = tuple(factor_map.get(prime, 0) for prime, _maximum in allowed)
        assert tuple(reversed(vector)) >= tuple(reversed(start_vector))
    audit["gp_certify_primes"](q for q, _ in cached_eligible)
    assert all(
        all(base**missing[0] % q != q - 1
            for base, _exponent, _row, _layers, missing in one_missing)
        for q, _factors in cached_eligible
    )

    assert {path: file_sha(path) for path in audit["PINS"]} == before_pins
    assert audit["snapshot_bundle"](audit["BRANCH_ROOT"]) == before_bundle
    assert file_sha(cache_path) == branch["cache_sha256"]
    print(
        "a55 uniform multilayer sieve: PASS "
        f"({len(cost_one_rows)} rows -> {len(one_missing)} fixed successors, "
        f"at most {candidate_prime_base_bound} prime-power rows; "
        f"prime-row subcase at most {candidate_prime_row_bound}; "
        f"{len(cached_eligible)} cached primes excluded)"
    )


if __name__ == "__main__":
    main()
