#!/usr/bin/env python3
"""Bounded meet-in-the-middle enumeration of a smooth cursor interval.

Coordinate zero is the least-significant (fastest) mixed-radix coordinate.
The requested start and stop vectors are both inclusive. This module has no
search-driver import and never writes a file.
"""

from bisect import bisect_right
from hashlib import sha256
from itertools import product as cartesian_product
import json
from math import gcd, prod
import sys
from time import monotonic


if sys.flags.optimize != 0:
    raise RuntimeError("smooth MITM interval refuses optimised Python")


SCHEMA = "erdos1052-smooth-mitm-interval-v1"
ALGORITHM = "disjoint-colex-boxes-mitm-v1"
DEFAULT_LIMITS = {
    "max_factors": 64, "max_exponent": 512,
    "max_integer_bits": 8192, "max_boxes": 256,
    "max_half_states": 50_000, "max_results": 25_000,
    "max_seconds": 10.0, "max_artifact_bytes": 64 * 1024,
}


class InputError(ValueError):
    pass


class QuotaExceeded(RuntimeError):
    pass


def require(condition, message, error=InputError):
    if not condition:
        raise error(message)


def canonical_bytes(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=True, allow_nan=False).encode("ascii")


def digest(value):
    return sha256(canonical_bytes(value)).hexdigest()


def ceil_div(numerator, denominator):
    return -(-numerator // denominator)


def colex_key(vector):
    return tuple(reversed(vector))


def _bounded_vector_product(factors, vector, cap):
    """Return the product when at most cap, without constructing an overshoot."""
    value = 1
    for (base, _), exponent in zip(factors, vector):
        for _ in range(exponent):
            if value > cap // base:
                return None
            value *= base
    return value


def _limits(overrides):
    result = dict(DEFAULT_LIMITS)
    if overrides is not None:
        require(isinstance(overrides, dict)
                and set(overrides) <= set(result), "unknown limit")
        result.update(overrides)
    for key in ("max_factors", "max_exponent", "max_integer_bits",
                "max_boxes", "max_half_states", "max_results",
                "max_artifact_bytes"):
        require(type(result[key]) is int and result[key] > 0, f"bad {key}")
    require(isinstance(result["max_seconds"], (int, float))
            and not isinstance(result["max_seconds"], bool)
            and result["max_seconds"] > 0, "bad max_seconds")
    for key, ceiling in DEFAULT_LIMITS.items():
        require(result[key] <= ceiling, f"{key} exceeds hard ceiling")
    return result


def _validate_vector(vector, maxima, name):
    require(isinstance(vector, (tuple, list)) and len(vector) == len(maxima),
            f"{name} length mismatch")
    result = tuple(vector)
    require(all(type(value) is int and 0 <= value <= maximum
                for value, maximum in zip(result, maxima)),
            f"{name} exponent out of range")
    return result


def _lex_boxes(low, high, maxima):
    """Disjoint boxes covering one inclusive ordinary lexicographic interval."""
    low, high, maxima = tuple(low), tuple(high), tuple(maxima)
    require(low <= high, "reversed colex bounds are empty")

    def recurse(lower, upper, caps):
        if not caps:
            return [((), ())]
        if lower == tuple(0 for _ in caps) and upper == caps:
            return [(lower, upper)]
        if lower[0] == upper[0]:
            return [
                ((lower[0], *lo), (upper[0], *hi))
                for lo, hi in recurse(lower[1:], upper[1:], caps[1:])
            ]
        boxes = []
        for lo, hi in recurse(lower[1:], caps[1:], caps[1:]):
            boxes.append(((lower[0], *lo), (lower[0], *hi)))
        if lower[0] + 1 <= upper[0] - 1:
            boxes.append(((lower[0] + 1, *(0 for _ in caps[1:])),
                          (upper[0] - 1, *caps[1:])))
        for lo, hi in recurse(tuple(0 for _ in caps[1:]),
                              upper[1:], caps[1:]):
            boxes.append(((upper[0], *lo), (upper[0], *hi)))
        return boxes

    return recurse(low, high, maxima)


def colex_boxes(start, stop, maxima, max_boxes):
    reversed_boxes = _lex_boxes(
        tuple(reversed(start)), tuple(reversed(stop)), tuple(reversed(maxima)))
    require(len(reversed_boxes) <= max_boxes, "box quota crossed", QuotaExceeded)
    return tuple((tuple(reversed(low)), tuple(reversed(high)))
                 for low, high in reversed_boxes)


def _split_indices(lows, highs):
    """Greedily balance the logarithm of coordinate option counts."""
    left, right, left_weight, right_weight = [], [], 0, 0
    weighted = sorted(
        range(len(lows)), key=lambda index: highs[index] - lows[index], reverse=True)
    for index in weighted:
        weight = (highs[index] - lows[index] + 1).bit_length()
        if left_weight <= right_weight:
            left.append(index)
            left_weight += weight
        else:
            right.append(index)
            right_weight += weight
    return tuple(sorted(left)), tuple(sorted(right))


def _half_states(indices, factors, lows, highs, product_cap, limits, deadline):
    states = []

    def recurse(offset, value, exponents):
        if monotonic() > deadline:
            raise QuotaExceeded("wall-clock quota crossed")
        if offset == len(indices):
            require(len(states) < limits["max_half_states"],
                    "half-state quota crossed", QuotaExceeded)
            states.append((value, tuple(exponents)))
            return
        index = indices[offset]
        base = factors[index][0]
        require(lows[index] * base.bit_length() <= limits["max_integer_bits"],
                "prime-power construction bound crossed", QuotaExceeded)
        power = base**lows[index]
        for exponent in range(lows[index], highs[index] + 1):
            if power > product_cap // value:
                break
            candidate = value * power
            recurse(offset + 1, candidate, (*exponents, exponent))
            if exponent == highs[index] or power > product_cap // base:
                break
            power *= base

    recurse(0, 1, ())
    return states


def _box_vectors(box, factors, product_cap, limits, deadline):
    lows, highs = box
    left_indices, right_indices = _split_indices(lows, highs)
    require(set(left_indices).isdisjoint(right_indices)
            and set(left_indices) | set(right_indices) == set(range(len(factors))),
            "MITM split lost or duplicated a coordinate")
    left = _half_states(
        left_indices, factors, lows, highs, product_cap, limits, deadline)
    right = _half_states(
        right_indices, factors, lows, highs, product_cap, limits, deadline)
    right.sort(key=lambda item: item[0])
    right_products = [item[0] for item in right]
    require(len(right_products) == len(set(right_products)),
            "right-half products collide")
    results = []
    for left_product, left_exponents in left:
        if monotonic() > deadline:
            raise QuotaExceeded("wall-clock quota crossed")
        end = bisect_right(right_products, product_cap // left_product)
        for right_offset in range(end):
            right_product, right_exponents = right[right_offset]
            vector = [0] * len(factors)
            for index, exponent in zip(left_indices, left_exponents):
                vector[index] = exponent
            for index, exponent in zip(right_indices, right_exponents):
                vector[index] = exponent
            require(len(results) < limits["max_results"],
                    "result quota crossed", QuotaExceeded)
            results.append((tuple(vector), left_product * right_product))
    return results, len(left), len(right)


def enumerate_interval(*, factors, smooth_limit, minimum_row, maximum_row,
                       compulsory, forbidden, start_vector, stop_vector,
                       limits=None):
    """Enumerate one inclusive saved-cursor slice exactly, or fail by quota."""
    limits = _limits(limits)
    require(isinstance(factors, (tuple, list))
            and 0 < len(factors) <= limits["max_factors"], "bad factors")
    factors = tuple(tuple(item) for item in factors)
    require(all(len(item) == 2 and type(item[0]) is int and item[0] > 1
                and type(item[1]) is int and 0 <= item[1] <= limits["max_exponent"]
                for item in factors), "bad factor entry")
    require(all(base.bit_length() <= limits["max_integer_bits"]
                for base, _ in factors), "factor exceeds integer bound")
    require(tuple(sorted(factors)) == factors
            and len({base for base, _ in factors}) == len(factors),
            "factors must have distinct sorted bases")
    require(type(smooth_limit) is int and smooth_limit > 0
            and smooth_limit.bit_length() <= limits["max_integer_bits"],
            "bad smooth limit")
    require(type(minimum_row) is int and type(maximum_row) is int
            and 1 <= minimum_row <= maximum_row <= 2 * smooth_limit - 1,
            "bad row interval")
    require(type(compulsory) is int and compulsory > 0
            and compulsory.bit_length() <= limits["max_integer_bits"],
            "bad compulsory product")
    require(type(forbidden) is int and forbidden > 0
            and forbidden.bit_length() <= limits["max_integer_bits"],
            "bad forbidden product")
    maxima = tuple(maximum for _, maximum in factors)
    start = _validate_vector(start_vector, maxima, "start vector")
    stop = _validate_vector(stop_vector, maxima, "stop vector")
    require(colex_key(start) <= colex_key(stop), "cursor interval is reversed")
    require(_bounded_vector_product(factors, start, smooth_limit) is not None,
            "start product exceeds smooth limit")
    require(_bounded_vector_product(factors, stop, smooth_limit) is not None,
            "stop product exceeds smooth limit")

    deadline = monotonic() + limits["max_seconds"]
    boxes = colex_boxes(start, stop, maxima, limits["max_boxes"])
    consumed, half_state_max = [], 0
    for box in boxes:
        values, left_count, right_count = _box_vectors(
            box, factors, smooth_limit, limits, deadline)
        consumed.extend(values)
        half_state_max = max(half_state_max, left_count, right_count)
        require(len(consumed) <= limits["max_results"],
                "result quota crossed", QuotaExceeded)
    consumed.sort(key=lambda item: colex_key(item[0]))
    vectors = [vector for vector, _ in consumed]
    products = [value for _, value in consumed]
    require(len(vectors) == len(set(vectors)), "MITM boxes duplicate a vector")
    require(len(products) == len(set(products)),
            "factorisation is not injective on products")
    require(all(colex_key(start) <= colex_key(vector) <= colex_key(stop)
                for vector in vectors), "result escaped cursor interval")
    require(vectors and vectors[0] == start and vectors[-1] == stop,
            "inclusive cursor endpoints were lost")

    # Cursor rows are 2P-1. These exact integer formulas preserve both
    # inclusive row endpoints without floating point or open-bound drift.
    product_lower = ceil_div(minimum_row + 1, 2)
    product_upper = (maximum_row + 1) // 2
    interval = [(vector, value) for vector, value in consumed
                if product_lower <= value <= product_upper]
    cursor_candidates = [
        (vector, value, 2 * value - 1) for vector, value in interval
        if gcd(2 * value - 1, compulsory) == 1
    ]
    acceptance_gcd = [item for item in cursor_candidates
                      if gcd(item[2] + 1, forbidden) == 1]
    document = {
        "schema": SCHEMA, "algorithm": ALGORITHM,
        "coverage": "inclusive-colex-slice",
        "factor_count": len(factors),
        "factors_sha256": digest([list(item) for item in factors]),
        "smooth_limit": smooth_limit,
        "row_interval": [minimum_row, maximum_row],
        "product_interval": [product_lower, product_upper],
        "compulsory_sha256": sha256(str(compulsory).encode("ascii")).hexdigest(),
        "forbidden_sha256": sha256(str(forbidden).encode("ascii")).hexdigest(),
        "start_vector": list(start), "stop_vector": list(stop),
        "box_count": len(boxes), "half_state_max": half_state_max,
        "consumed_count": len(consumed), "interval_count": len(interval),
        "cursor_candidate_count": len(cursor_candidates),
        "acceptance_gcd_count": len(acceptance_gcd),
        "consumed_sha256": digest([[list(vector), value]
                                    for vector, value in consumed]),
        "interval_sha256": digest([[list(vector), value]
                                    for vector, value in interval]),
        "cursor_candidates_sha256": digest([[list(vector), value, row]
                                              for vector, value, row
                                              in cursor_candidates]),
        "acceptance_gcd_sha256": digest([[list(vector), value, row]
                                          for vector, value, row
                                          in acceptance_gcd]),
        "limits": dict(limits), "complete": True,
    }
    document["digest"] = digest(document)
    require(len(canonical_bytes(document)) <= limits["max_artifact_bytes"],
            "artifact byte quota crossed", QuotaExceeded)
    return document, consumed, interval, cursor_candidates, acceptance_gcd


def _brute(factors, smooth_limit, minimum_row, maximum_row, compulsory,
           forbidden, start, stop):
    values = []
    for vector in cartesian_product(*[range(maximum + 1)
                                      for _, maximum in factors]):
        value = prod(base**power for (base, _), power in zip(factors, vector))
        if value <= smooth_limit and colex_key(start) <= colex_key(vector) \
                <= colex_key(stop):
            values.append((tuple(vector), value))
    values.sort(key=lambda item: colex_key(item[0]))
    lower, upper = ceil_div(minimum_row + 1, 2), (maximum_row + 1) // 2
    interval = [item for item in values if lower <= item[1] <= upper]
    candidates = [(vector, value, 2 * value - 1) for vector, value in interval
                  if gcd(2 * value - 1, compulsory) == 1]
    acceptance_gcd = [item for item in candidates
                      if gcd(item[2] + 1, forbidden) == 1]
    return values, interval, candidates, acceptance_gcd


def selftest():
    factors = ((3, 4), (5, 3), (7, 2), (11, 1))
    maxima = tuple(item[1] for item in factors)
    cases = (
        ((0, 0, 0, 0), (0, 0, 0, 1), 1, 39_999),
        ((2, 1, 0, 0), (3, 1, 1, 1), 29, 19_999),
        ((0, 0, 0, 0), (1, 1, 1, 0), 209, 209),
    )
    for start, stop, minimum, maximum in cases:
        actual = enumerate_interval(
            factors=factors, smooth_limit=20_000,
            minimum_row=minimum, maximum_row=maximum,
            compulsory=15, forbidden=77,
            start_vector=start, stop_vector=stop)
        expected = _brute(
            factors, 20_000, minimum, maximum, 15, 77, start, stop)
        require(actual[1:] == expected, "MITM differs from exhaustive enumeration")
        require(actual[0]["consumed_count"] == len(expected[0]),
                "consumed count mismatch")
        require(actual[0]["cursor_candidate_count"] == len(expected[2]),
                "cursor candidate count mismatch")
    # The row 209 is exactly an endpoint in the third case.
    require(any(row == 209 for _, _, row in actual[3]),
            "inclusive endpoint was lost")
    try:
        enumerate_interval(
            factors=factors, smooth_limit=20_000, minimum_row=1,
            maximum_row=39_999, compulsory=15, forbidden=77,
            start_vector=(0, 0, 0, 0), stop_vector=(0, 0, 0, 1),
            limits={"max_results": 1})
    except QuotaExceeded:
        pass
    else:
        raise AssertionError("result quota did not fail closed")
    print("smooth MITM interval self-test: ok")


if __name__ == "__main__":
    selftest()
