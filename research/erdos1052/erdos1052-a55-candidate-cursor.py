#!/usr/bin/env python3
"""Immutable, resumable cursors for the exact row generators.

This module is deliberately separate from every existing a=55 driver and
checkpoint.  It reproduces the order of ``candidate_rows`` and
``one_or_two_rows`` in the hash-pinned generic enumerator, but represents the
next unexamined loop position as canonical JSON data.  A caller must commit a
returned successor cursor atomically with the outcome of processing the
corresponding candidate; retaining the input cursor after any interruption is
therefore fail closed.

The module does not itself mutate a checkpoint or run the a=55 search.
"""

from fractions import Fraction
from hashlib import sha256
import json
from math import gcd, isqrt, prod
from pathlib import Path
from runpy import run_path

from sympy import integer_nthroot, primerange


SCHEMA = "erdos1052-row-cursor-v1"
DIRECTORY = Path(__file__).resolve().parent
GENERIC_PATH = DIRECTORY / "erdos1052-fixed-exponent-abundance.py"
GENERIC_SHA256 = "c94138a1e66589a1702b4eba68a27902114d5a0cadbb7f2c830ca5c7c9b78bc3"


def require(condition, message):
    if not condition:
        raise ValueError(message)


require(sha256(GENERIC_PATH.read_bytes()).hexdigest() == GENERIC_SHA256,
        "hash-pinned generic enumerator changed")
REFERENCE = run_path(str(GENERIC_PATH))


def canonical(value):
    """Convert exact generator inputs into a stable JSON value."""
    if isinstance(value, Fraction):
        return {"fraction": [value.numerator, value.denominator]}
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    if isinstance(value, (set, frozenset)):
        return [canonical(item) for item in sorted(value)]
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    require(type(value) in (int, str, bool) or value is None,
            f"unsupported cursor input: {type(value).__name__}")
    return value


def fingerprint(kind, inputs):
    payload = {"kind": kind, "inputs": canonical(inputs),
               "generic_sha256": GENERIC_SHA256}
    return sha256(json.dumps(
        payload, sort_keys=True, separators=(",", ":"),
    ).encode()).hexdigest()


def envelope(kind, inputs, position):
    input_fingerprint = fingerprint(kind, inputs)
    cursor = {"schema": SCHEMA, "kind": kind,
              "fingerprint": input_fingerprint, "position": position}
    cursor["digest"] = cursor_digest(cursor)
    return cursor


def cursor_digest(cursor):
    payload = {key: cursor[key] for key in
               ("schema", "kind", "fingerprint", "position")}
    return sha256(json.dumps(
        payload, sort_keys=True, separators=(",", ":"),
    ).encode()).hexdigest()


def validate(cursor, kind, inputs):
    require(isinstance(cursor, dict), "cursor must be an object")
    require(cursor.get("schema") == SCHEMA, "cursor schema mismatch")
    require(cursor.get("kind") == kind, "cursor kind mismatch")
    require(cursor.get("fingerprint") == fingerprint(kind, inputs),
            "cursor input fingerprint mismatch")
    require(isinstance(cursor.get("position"), dict), "cursor position missing")
    require(cursor.get("digest") == cursor_digest(cursor), "cursor digest mismatch")


def transition_receipt(cursor, item, successor):
    """Return ledger data that a checkpoint validator can replay exactly.

    The receipt is not a substitute for an append-only ledger rooted at an
    initial cursor: hashes are unkeyed, so a writer able to replace a whole
    checkpoint could fabricate them.  It does make every recorded edge
    independently replayable under a driver-pinned copy of this module.
    """
    return {
        "before": cursor["digest"],
        "item": canonical(item),
        "after": None if successor is None else successor["digest"],
    }


def first_prime_at_least(lower, upper):
    if lower > upper:
        return None
    return next(iter(primerange(max(2, lower), upper + 1)), None)


class SmoothSpace:
    """Old-order bounded smooth products with a mixed-radix cursor."""

    def __init__(self, factors, limit):
        self.items = tuple(sorted(factors.items()))
        self.limit = limit
        require(type(limit) is int and limit >= 0, "invalid smooth limit")
        require(all(type(p) is int and p > 1 and type(e) is int and e >= 0
                    for p, e in self.items), "invalid smooth factors")

    def first(self):
        return [0] * len(self.items)

    def product(self, exponents):
        self.validate(exponents)
        return prod(base**power for (base, _), power in zip(self.items, exponents))

    def validate(self, exponents):
        require(isinstance(exponents, list) and len(exponents) == len(self.items),
                "invalid smooth exponent vector")
        require(all(type(value) is int and 0 <= value <= maximum
                    for value, (_, maximum) in zip(exponents, self.items)),
                "smooth exponent out of range")
        require(prod(base**power for (base, _), power in zip(self.items, exponents))
                <= self.limit, "smooth product exceeds limit")

    def advance(self, exponents):
        """Return the next vector in the generic generator's exact order."""
        self.validate(exponents)
        candidate = list(exponents)
        for index, (base, maximum) in enumerate(self.items):
            old = candidate[index]
            candidate[index] = old + 1
            for lower in range(index):
                candidate[lower] = 0
            value = prod(
                candidate_base**power
                for (candidate_base, _), power in zip(self.items, candidate)
            )
            if candidate[index] <= maximum and value <= self.limit:
                return candidate
            candidate[index] = 0
        return None


def candidate_inputs(required, budget, minimum, maximum, residual, bases,
                     saturated, row_limit, repeated_only=False):
    return {
        "required": tuple(required), "budget": budget, "minimum": minimum,
        "maximum": maximum, "residual": residual, "bases": tuple(sorted(bases)),
        "saturated": tuple(saturated), "row_limit": row_limit,
        "repeated_only": repeated_only,
    }


def initial_candidate_cursor(required, budget, minimum, maximum, residual, bases,
                             saturated, row_limit, repeated_only=False):
    inputs = candidate_inputs(required, budget, minimum, maximum, residual, bases,
                              saturated, row_limit, repeated_only)
    if repeated_only:
        position = {"phase": "repeated", "exponent": 2, "next_base": 3}
    else:
        spare = budget - len(required)
        optional_limit = row_limit - len(required)
        if optional_limit > 1 and (spare > 2 or maximum - minimum < 1000):
            position = {"phase": "direct", "next_row": minimum}
        else:
            position = {"phase": "required", "index": 0, "row": None}
    return envelope("candidate_rows", inputs, position)


def _candidate_next_position(inputs, position):
    required = tuple(tuple(item) for item in inputs["required"])
    budget, minimum, maximum = inputs["budget"], inputs["minimum"], inputs["maximum"]
    residual = inputs["residual"]
    bases, saturated = set(inputs["bases"]), tuple(inputs["saturated"])
    row_limit = inputs["row_limit"]
    spare = budget - len(required)
    optional_limit = row_limit - len(required)
    phase = position.get("phase")

    if phase == "repeated":
        exponent = position.get("exponent")
        next_base = position.get("next_base")
        require(type(exponent) is int and exponent >= 2 and type(next_base) is int,
                "bad repeated cursor")
        if 3**exponent > maximum:
            return None, None
        least = max(3, integer_nthroot(minimum - 1, exponent)[0] + 1)
        greatest = integer_nthroot(maximum, exponent)[0]
        base = first_prime_at_least(max(least, next_base), greatest)
        if base is None:
            return None, {"phase": phase, "exponent": exponent + 1,
                          "next_base": 3}
        successor = {"phase": phase, "exponent": exponent,
                     "next_base": base + 1}
        item = (base**exponent, base) if base not in bases else None
        return item, successor

    if phase == "direct":
        row = position.get("next_row")
        require(type(row) is int and row >= minimum and row % 2 == minimum % 2,
                "bad direct cursor")
        if row > maximum:
            return None, None
        return (row, None), {"phase": phase, "next_row": row + 2}

    if phase == "required":
        index, row = position.get("index"), position.get("row")
        require(type(index) is int and 0 <= index <= len(required),
                "bad required index")
        if index < len(required):
            base, exponent = required[index]
            if row is None:
                row = REFERENCE["first_eligible_power"](base, exponent, minimum)
            require(type(row) is int and row > 0, "bad required row")
            if row <= maximum:
                return (row, base), {"phase": phase, "index": index,
                                     "row": row * base}
            return None, {"phase": phase, "index": index + 1, "row": None}
        if optional_limit < 1:
            return None, None
        allowed, limit = _allowed(inputs), (maximum + 1) // 2
        smooth = SmoothSpace(allowed, limit)
        return None, {"phase": "smooth1", "smooth": smooth.first(), "cost": 1}

    if phase == "smooth1":
        if optional_limit < 1:
            return None, None
        allowed, limit = _allowed(inputs), (maximum + 1) // 2
        smooth = SmoothSpace(allowed, limit)
        vector, cost = position.get("smooth"), position.get("cost")
        compulsory = prod(base for base, _ in required)
        if spare < 1:
            vector = None
        else:
            require(type(cost) is int and 1 <= cost <= spare, "bad smooth1 cost")
        if vector is not None and spare >= 1:
            smooth.validate(vector)
            product_value = smooth.product(vector)
            row = (product_value << cost) - 1
            successor_vector, successor_cost = vector, cost + 1
            if successor_cost > spare:
                successor_vector, successor_cost = smooth.advance(vector), 1
            successor = {"phase": phase, "smooth": successor_vector,
                         "cost": successor_cost}
            item = ((row, None) if minimum <= row <= maximum
                    and gcd(row, compulsory) == 1 else None)
            return item, successor
        if optional_limit < 2:
            return None, None
        ceiling = _ceiling(required, minimum, saturated)
        if not ceiling:
            return None, None
        return None, {
            "phase": "smooth2", "smooth": smooth.first(),
            "power_exponent": 1, "next_prime": 3,
        }

    if phase == "smooth2":
        require(optional_limit >= 2, "smooth2 unavailable")
        allowed, smooth_limit = _allowed(inputs), (maximum + 1) // 2
        smooth = SmoothSpace(allowed, smooth_limit)
        vector = position.get("smooth")
        exponent, next_prime = position.get("power_exponent"), position.get("next_prime")
        if vector is None:
            return None, None
        smooth.validate(vector)
        require(type(exponent) is int and exponent >= 1 and type(next_prime) is int,
                "bad smooth2 power cursor")
        compulsory = prod(base for base, _ in required)
        ceiling = _ceiling(required, minimum, saturated)
        excluded = bases | set(allowed)
        product_value = smooth.product(vector)
        scale = 2 * product_value
        lower = max(3, (minimum + scale) // scale)
        upper = (maximum + 1) // scale
        if lower > upper or 3**exponent > upper:
            return None, {"phase": phase, "smooth": smooth.advance(vector),
                          "power_exponent": 1, "next_prime": 3}
        target = residual / REFERENCE["abundance"](
            max(minimum, scale * lower - 1)
        )
        prime_limit = upper
        if target > ceiling:
            cap = ceiling / (target - ceiling)
            prime_limit = min(prime_limit,
                              isqrt(cap.numerator // cap.denominator))
        least = max(3, integer_nthroot(lower - 1, exponent)[0] + 1)
        greatest = min(prime_limit, integer_nthroot(upper, exponent)[0])
        prime = first_prime_at_least(max(least, next_prime), greatest)
        if prime is None:
            return None, {"phase": phase, "smooth": vector,
                          "power_exponent": exponent + 1, "next_prime": 3}
        successor = {"phase": phase, "smooth": vector,
                     "power_exponent": exponent, "next_prime": prime + 1}
        row = scale * prime**exponent - 1
        item = ((row, None) if prime not in excluded
                and gcd(row, compulsory) == 1 else None)
        return item, successor

    raise ValueError(f"unknown candidate cursor phase: {phase!r}")


def _allowed(inputs):
    required = tuple(tuple(item) for item in inputs["required"])
    bases = set(inputs["bases"])
    residual = inputs["residual"]
    limit = (inputs["maximum"] + 1) // 2
    allowed = {base: limit.bit_length() for base, _ in required}
    for base in bases:
        exponent, value = 0, residual.numerator
        while value % base == 0:
            exponent += 1
            value //= base
        if exponent:
            allowed[base] = exponent
    return allowed


def _ceiling(required, minimum, saturated):
    return prod(
        REFERENCE["compulsory_options"](base, exponent, minimum + 2, saturated).get(1, 0)
        for base, exponent in required
    )


def next_candidate(cursor, required, budget, minimum, maximum, residual, bases,
                   saturated, row_limit, repeated_only=False):
    inputs = candidate_inputs(required, budget, minimum, maximum, residual, bases,
                              saturated, row_limit, repeated_only)
    validate(cursor, "candidate_rows", inputs)
    item, position = _candidate_next_position(inputs, cursor["position"])
    successor = None if position is None else envelope("candidate_rows", inputs, position)
    return item, successor


def tail_inputs(residual, budget, minimum, known_bases, denominator_factors):
    return {"residual": residual, "budget": budget, "minimum": minimum,
            "known_bases": tuple(sorted(known_bases)),
            "denominator_factors": tuple(denominator_factors)}


def _tail_context(inputs):
    residual, budget = inputs["residual"], inputs["budget"]
    numerator, denominator = residual.numerator, residual.denominator
    odd_numerator = numerator >> budget
    factors = dict(inputs["denominator_factors"])
    remaining = odd_numerator
    for base in inputs["known_bases"]:
        exponent = 0
        while remaining % base == 0:
            exponent += 1
            remaining //= base
        if exponent:
            factors[base] = factors.get(base, 0) + exponent
    require(remaining == 1 and numerator == odd_numerator << budget,
            "residual numerator does not match the prefix")
    odd_product = odd_numerator * denominator
    return numerator, denominator, numerator - denominator, odd_product, factors


def initial_tail_cursor(residual, budget, minimum, known_bases, denominator_factors):
    inputs = tail_inputs(residual, budget, minimum, known_bases, denominator_factors)
    return envelope("one_or_two_rows", inputs, {"phase": "single"})


def next_tail(cursor, residual, budget, minimum, known_bases, denominator_factors):
    inputs = tail_inputs(residual, budget, minimum, known_bases, denominator_factors)
    validate(cursor, "one_or_two_rows", inputs)
    numerator, denominator = residual.numerator, residual.denominator
    difference = numerator - denominator
    position = cursor["position"]
    phase = position.get("phase")
    if phase == "single":
        row, remainder = divmod(denominator, difference)
        if budget < 2:
            successor = None
        else:
            _, _, _, odd_product, factors = _tail_context(inputs)
            smooth = SmoothSpace(factors, isqrt(odd_product))
            successor = envelope("one_or_two_rows", inputs, {
                "phase": "pair", "smooth": smooth.first(),
                "first_cost": 1, "orientation": 0,
            })
        if not remainder and row >= minimum and REFERENCE["dyadic_cost"](row) == budget:
            return (row,), successor
        return None, successor
    if phase != "pair":
        raise ValueError(f"unknown tail cursor phase: {phase!r}")
    _, denominator, difference, odd_product, factors = _tail_context(inputs)
    smooth = SmoothSpace(factors, isqrt(odd_product))
    vector = position.get("smooth")
    first_cost, orientation = position.get("first_cost"), position.get("orientation")
    smooth.validate(vector)
    require(type(first_cost) is int and 1 <= first_cost < budget,
            "bad tail cost cursor")
    require(orientation in (0, 1), "bad tail orientation cursor")
    divisor = smooth.product(vector)
    other = odd_product // divisor
    first, second = ((divisor, other), (other, divisor))[orientation]
    next_vector, next_cost, next_orientation = vector, first_cost, orientation + 1
    if next_orientation == 2:
        next_cost, next_orientation = first_cost + 1, 0
        if next_cost >= budget:
            next_vector, next_cost = smooth.advance(vector), 1
    successor = None if next_vector is None else envelope(
        "one_or_two_rows", inputs,
        {"phase": "pair", "smooth": next_vector,
         "first_cost": next_cost, "orientation": next_orientation},
    )
    x, remainder = divmod((first << first_cost) + denominator, difference)
    if remainder or x < minimum:
        return None, successor
    y, remainder = divmod(
        (second << (budget - first_cost)) + denominator, difference
    )
    return ((x, y) if not remainder and y > x else None), successor


def collect_candidates(arguments):
    cursor = initial_candidate_cursor(**arguments)
    result = []
    while cursor is not None:
        item, cursor = next_candidate(cursor, **arguments)
        if item is not None:
            result.append(item)
    return tuple(result)


def collect_tails(arguments):
    cursor = initial_tail_cursor(**arguments)
    result = []
    while cursor is not None:
        item, cursor = next_tail(cursor, **arguments)
        if item is not None:
            result.append(item)
    return tuple(result)


def selftest():
    original_rows = REFERENCE["candidate_rows"]
    candidate_cases = (
        dict(required=(), budget=4, minimum=3, maximum=51,
             residual=Fraction(7, 5), bases=set(), saturated=(), row_limit=4),
        dict(required=((3, 1),), budget=2, minimum=5, maximum=2001,
             residual=Fraction(11, 7), bases={5}, saturated=(5,), row_limit=2),
        dict(required=((3, 1),), budget=2, minimum=5, maximum=5005,
             residual=Fraction(101, 100), bases=set(), saturated=(), row_limit=3),
        dict(required=((3, 1), (7, 1)), budget=4, minimum=9, maximum=5011,
             residual=Fraction(13 * 5, 3**2), bases={5, 11}, saturated=(5, 11),
             row_limit=4),
        dict(required=(), budget=5, minimum=3, maximum=500,
             residual=Fraction(17, 13), bases={3}, saturated=(3,), row_limit=3,
             repeated_only=True),
        # Regression: ``range(1, spare + 1)`` is empty when spare is zero.
        dict(required=((5, 2), (13, 1)), budget=2, minimum=41, maximum=165,
             residual=Fraction(17, 3), bases={17, 7}, saturated=(7, 17),
             row_limit=3),
    )
    phases = set()
    for arguments in candidate_cases:
        expected = tuple(original_rows(**arguments))
        cursor = initial_candidate_cursor(**arguments)
        actual = []
        while cursor is not None:
            phases.add(cursor["position"]["phase"])
            frozen = json.dumps(cursor, sort_keys=True)
            item, successor = next_candidate(cursor, **arguments)
            require(json.dumps(cursor, sort_keys=True) == frozen, "cursor mutated")
            receipt = transition_receipt(cursor, item, successor)
            require(receipt["before"] == cursor["digest"]
                    and receipt["after"] == (
                        None if successor is None else successor["digest"]
                    ), "transition receipt mismatch")
            # Replaying the same cursor must return the same item and successor.
            require((item, successor) == next_candidate(cursor, **arguments),
                    "candidate replay changed")
            require((item, successor) == next_candidate(
                json.loads(json.dumps(cursor)), **arguments
            ), "JSON-round-tripped candidate replay changed")
            if item is not None:
                actual.append(item)
            cursor = successor
        require(tuple(actual) == expected, "candidate sequence mismatch")
    require({"direct", "required", "smooth1", "smooth2", "repeated"} <= phases,
            f"candidate phase coverage incomplete: {phases}")
    tampered_arguments = candidate_cases[0]
    tampered = initial_candidate_cursor(**tampered_arguments)
    tampered["position"]["next_row"] += 2
    try:
        next_candidate(tampered, **tampered_arguments)
    except ValueError as error:
        require(str(error) == "cursor digest mismatch", "unexpected tamper failure")
    else:
        raise AssertionError("tampered cursor accepted")

    # Capture generator calls from fully exhausted small searches, then compare
    # every reachable exact sequence.  This exercises coherent inputs rather
    # than relying only on hand-built unit examples.
    enumerate_function = REFERENCE["enumerate_unitary_perfect_numbers"]
    generic_globals = enumerate_function.__globals__
    reachable_candidate_calls = {}
    reachable_tail_calls = {}
    actual_original_rows = generic_globals["candidate_rows"]
    actual_original_tail = generic_globals["one_or_two_rows"]

    def recording_rows(*args, **kwargs):
        names = ("required", "budget", "minimum", "maximum", "residual", "bases",
                 "saturated", "row_limit", "repeated_only")
        values = dict(zip(names, args))
        values.update(kwargs)
        values.setdefault("repeated_only", False)
        key = fingerprint("candidate_rows", candidate_inputs(**values))
        reachable_candidate_calls[key] = values
        yield from actual_original_rows(*args, **kwargs)

    def recording_tail(*args, **kwargs):
        names = ("residual", "budget", "minimum", "known_bases",
                 "denominator_factors")
        values = dict(zip(names, args))
        values.update(kwargs)
        key = fingerprint("one_or_two_rows", tail_inputs(**values))
        reachable_tail_calls[key] = values
        yield from actual_original_tail(*args, **kwargs)

    generic_globals["candidate_rows"] = recording_rows
    generic_globals["one_or_two_rows"] = recording_tail
    try:
        for exponent in (*range(1, 16), 17, 19, 21):
            enumerate_function(exponent)
    finally:
        generic_globals["candidate_rows"] = actual_original_rows
        generic_globals["one_or_two_rows"] = actual_original_tail
    require(reachable_candidate_calls, "no reachable candidate call captured")
    require(reachable_tail_calls, "no reachable tail call captured")
    for arguments in reachable_candidate_calls.values():
        require(collect_candidates(arguments) == tuple(actual_original_rows(**arguments)),
                "reachable candidate sequence mismatch")
    for arguments in reachable_tail_calls.values():
        require(collect_tails(arguments) == tuple(actual_original_tail(**arguments)),
                "reachable tail sequence mismatch")

    tail_cases = []
    original_tail = REFERENCE["one_or_two_rows"]
    for residual, budget, minimum, bases, factors in (
        (Fraction(4, 3), 2, 3, set(), ((3, 1),)),
        (Fraction(8, 5), 3, 3, {3}, ((5, 1),)),
        (Fraction(16, 11), 4, 5, {3, 5}, ((11, 1),)),
    ):
        arguments = dict(residual=residual, budget=budget, minimum=minimum,
                         known_bases=bases, denominator_factors=factors)
        try:
            expected = tuple(original_tail(**arguments))
            actual = collect_tails(arguments)
        except ArithmeticError:
            continue
        require(actual == expected, "tail sequence mismatch")
        tail_cases.append(arguments)
    require(tail_cases, "no valid tail case exercised")

    # Smooth cursor independently matches the old eager helper, including
    # truncation that makes mixed-radix bounds depend on outer exponents.
    for factors, limit in (({}, 1), ({3: 4, 5: 2, 11: 1}, 10_000),
                           ({3: 8, 29: 2, 227: 1}, 10**7)):
        space = SmoothSpace(factors, limit)
        vector, actual = space.first(), []
        while vector is not None:
            actual.append(space.product(vector))
            vector = space.advance(vector)
        require(tuple(actual) == tuple(REFERENCE["small_divisors"](factors, limit)),
                "smooth sequence mismatch")
    print("immutable candidate/tail cursor self-test passed")


if __name__ == "__main__":
    selftest()
