#!/usr/bin/env python3
"""Bounded standalone primitive-order pruning for saturated residual states."""

from __future__ import annotations

from dataclasses import dataclass
from hashlib import sha256
from json import dumps
from math import gcd
from subprocess import PIPE, TimeoutExpired, run


SCHEMA = "erdos1052-primitive-order-saturation-decision-v1"
THEOREM = "erdos1052-primitive-order-saturation-v1"
HARD_MAX_INTEGER_BITS = 16_384
HARD_MAX_PRIMES = 256
HARD_MAX_EXPONENT_BITS = 128
HARD_MAX_GP_TIMEOUT_SECONDS = 60


class PruneInputError(ValueError):
    """The caller did not supply a complete bounded proof input."""


@dataclass(frozen=True)
class Limits:
    max_integer_bits: int = 4096
    max_primes: int = 128
    max_exponent_bits: int = 64
    gp_timeout_seconds: int = 20


def _integer(value, description, *, positive=True):
    if isinstance(value, bool) or not isinstance(value, int):
        raise PruneInputError(f"{description} must be an integer")
    if positive and value <= 0:
        raise PruneInputError(f"{description} must be positive")
    return value


def _bounded_integer(value, description, limits):
    value = _integer(value, description)
    if value.bit_length() > limits.max_integer_bits:
        raise PruneInputError(f"{description} exceeds the bit limit")
    return value


def _canonical_digest(value):
    encoded = dumps(value, sort_keys=True, separators=(",", ":")).encode()
    return sha256(encoded).hexdigest()


def _prime_certificate(values, limits):
    values = tuple(sorted(set(values)))
    if len(values) > limits.max_primes:
        raise PruneInputError("prime set exceeds the count limit")
    for index, value in enumerate(values):
        _bounded_integer(value, f"prime[{index}]", limits)
        if value < 2:
            raise PruneInputError("prime candidates must be at least two")
    vector = ",".join(map(str, values))
    program = f"v=[{vector}];for(i=1,#v,print(isprime(v[i])))\n"
    try:
        result = run(
            ["gp", "-q", "-f", "-s", "256M"], input=program, text=True,
            stdout=PIPE, stderr=PIPE, timeout=limits.gp_timeout_seconds,
            check=False,
        )
    except (OSError, TimeoutExpired) as error:
        raise PruneInputError(f"prime certification failed: {error}") from error
    if result.returncode != 0 or result.stderr.strip():
        raise PruneInputError("prime certification process failed")
    answers = tuple(line.strip() for line in result.stdout.splitlines())
    if len(answers) != len(values) or any(answer not in {"0", "1"} for answer in answers):
        raise PruneInputError("prime certification output is malformed")
    composite = tuple(value for value, answer in zip(values, answers) if answer == "0")
    if composite:
        raise PruneInputError(f"claimed prime is composite: {composite[0]}")
    document = {"engine": "pari-gp-isprime", "values": list(values)}
    document["digest"] = _canonical_digest(document)
    return document


def _validate_limits(limits):
    if not isinstance(limits, Limits):
        raise PruneInputError("limits must be a Limits value")
    for name in (
        "max_integer_bits", "max_primes", "max_exponent_bits",
        "gp_timeout_seconds",
    ):
        _integer(getattr(limits, name), f"limits.{name}")
    ceilings = {
        "max_integer_bits": HARD_MAX_INTEGER_BITS,
        "max_primes": HARD_MAX_PRIMES,
        "max_exponent_bits": HARD_MAX_EXPONENT_BITS,
        "gp_timeout_seconds": HARD_MAX_GP_TIMEOUT_SECONDS,
    }
    for name, ceiling in ceilings.items():
        if getattr(limits, name) > ceiling:
            raise PruneInputError(f"limits.{name} exceeds the hard ceiling")


def _dyadic_cost(base, exponent):
    if exponent % 2 == 0:
        return 1
    value = base + 1
    cost = 0
    while value % 2 == 0:
        cost += 1
        value //= 2
    return cost


def validate_decision(document):
    """Validate canonical framing and digest of a decision returned by this module."""
    if not isinstance(document, dict):
        raise PruneInputError("decision must be an object")
    expected_keys = {
        "schema", "theorem", "residual", "budget", "candidate", "support",
        "prefix_bases", "prime_certificate", "limits", "applies", "pruned",
        "reason", "congruent_available", "compatible_available", "digest",
    }
    if set(document) != expected_keys:
        raise PruneInputError("decision keys mismatch")
    if document["schema"] != SCHEMA:
        raise PruneInputError("decision schema mismatch")
    if document["theorem"] != THEOREM:
        raise PruneInputError("decision theorem mismatch")
    supplied = document["digest"]
    if not isinstance(supplied, str) or len(supplied) != 64 \
            or any(character not in "0123456789abcdef" for character in supplied):
        raise PruneInputError("decision digest framing is invalid")
    body = {key: value for key, value in document.items() if key != "digest"}
    if _canonical_digest(body) != supplied:
        raise PruneInputError("decision digest mismatch")
    return document


def verify_decision(document):
    """Recompute a framed decision, including fresh primality certification."""
    validate_decision(document)
    if not isinstance(document["residual"], list) or len(document["residual"]) != 2:
        raise PruneInputError("decision residual is malformed")
    if not isinstance(document["candidate"], dict) \
            or set(document["candidate"]) != {"base", "exponent"}:
        raise PruneInputError("decision candidate is malformed")
    if not isinstance(document["limits"], dict) or set(document["limits"]) != {
        "max_integer_bits", "max_primes", "max_exponent_bits",
        "gp_timeout_seconds",
    }:
        raise PruneInputError("decision limits are malformed")
    limits = Limits(**document["limits"])
    replayed = decide(
        residual_numerator=document["residual"][0],
        residual_denominator=document["residual"][1],
        support_factors=document["support"],
        prefix_bases=document["prefix_bases"],
        budget=document["budget"],
        candidate_base=document["candidate"]["base"],
        candidate_exponent=document["candidate"]["exponent"],
        limits=limits,
    )
    if replayed != document:
        raise PruneInputError("decision differs from arithmetic replay")
    return document


def decide(
    *, residual_numerator, residual_denominator, support_factors,
    prefix_bases, budget, candidate_base, candidate_exponent,
    limits=Limits(),
):
    """Return a canonical decision document and never mutate caller state.

    ``support_factors`` is the complete prime-power factorisation of the
    reduced residual denominator. ``prefix_bases`` are physical odd prime
    bases, rather than prime-power row values. Invalid input fails closed.
    """
    _validate_limits(limits)
    numerator = _bounded_integer(residual_numerator, "residual numerator", limits)
    denominator = _bounded_integer(residual_denominator, "residual denominator", limits)
    budget = _integer(budget, "budget")
    if budget > limits.max_primes:
        raise PruneInputError("budget exceeds the count limit")
    candidate_base = _bounded_integer(candidate_base, "candidate base", limits)
    candidate_exponent = _integer(candidate_exponent, "candidate exponent")
    if candidate_exponent.bit_length() > limits.max_exponent_bits:
        raise PruneInputError("candidate exponent exceeds the bit limit")
    if gcd(numerator, denominator) != 1:
        raise PruneInputError("residual must be reduced")
    if not isinstance(support_factors, (tuple, list)):
        raise PruneInputError("support factors must be a sequence")
    if not isinstance(prefix_bases, (tuple, list)):
        raise PruneInputError("prefix bases must be a sequence")
    if len(support_factors) > limits.max_primes or len(prefix_bases) > limits.max_primes:
        raise PruneInputError("support or prefix exceeds the count limit")

    factors = []
    seen = set()
    for index, entry in enumerate(support_factors):
        if not isinstance(entry, (tuple, list)) or len(entry) != 2:
            raise PruneInputError(f"support factor {index} is malformed")
        prime = _bounded_integer(entry[0], f"support prime {index}", limits)
        exponent = _integer(entry[1], f"support exponent {index}")
        if exponent.bit_length() > limits.max_exponent_bits:
            raise PruneInputError("support exponent exceeds the bit limit")
        if prime == 2 or prime % 2 == 0:
            raise PruneInputError("residual support must contain odd primes")
        if prime in seen:
            raise PruneInputError("support primes must be distinct")
        # p^e has at most e*bit_length(p) bits.  Check that upper bound before
        # constructing the prime power, rather than rejecting only afterwards.
        if exponent * prime.bit_length() > limits.max_integer_bits:
            raise PruneInputError("support prime power exceeds the bit limit")
        seen.add(prime)
        factors.append((prime, exponent))
    factors.sort()

    prefixes = []
    for index, prime in enumerate(prefix_bases):
        prime = _bounded_integer(prime, f"prefix prime {index}", limits)
        if prime == 2 or prime % 2 == 0:
            raise PruneInputError("prefix bases must be odd primes")
        prefixes.append(prime)
    if len(set(prefixes)) != len(prefixes):
        raise PruneInputError("prefix bases must be distinct")
    prefixes.sort()

    support = tuple(prime for prime, _ in factors)
    if set(support) & set(prefixes):
        raise PruneInputError("prefix and residual support must be disjoint")
    certificate = _prime_certificate((*support, *prefixes), limits)

    recomposed = 1
    for prime, exponent in factors:
        recomposed *= prime**exponent
        if recomposed.bit_length() > limits.max_integer_bits:
            raise PruneInputError("recomposed denominator exceeds the bit limit")
    if recomposed != denominator:
        raise PruneInputError("support factors do not recompose the denominator")

    unsupported = numerator
    while unsupported % 2 == 0:
        unsupported //= 2
    for prime in prefixes:
        while unsupported % prime == 0:
            unsupported //= prime
    if unsupported != 1:
        raise PruneInputError("numerator has odd support outside the prefix")

    base_document = {
        "schema": SCHEMA,
        "theorem": THEOREM,
        "residual": [numerator, denominator],
        "budget": budget,
        "candidate": {"base": candidate_base, "exponent": candidate_exponent},
        "support": [[prime, exponent] for prime, exponent in factors],
        "prefix_bases": list(prefixes),
        "prime_certificate": certificate,
        "limits": {
            "max_integer_bits": limits.max_integer_bits,
            "max_primes": limits.max_primes,
            "max_exponent_bits": limits.max_exponent_bits,
            "gp_timeout_seconds": limits.gp_timeout_seconds,
        },
    }

    def finish(*, applies, pruned, reason, compatible=(), congruent=()):
        document = dict(base_document)
        document.update({
            "applies": applies, "pruned": pruned, "reason": reason,
            "congruent_available": list(congruent),
            "compatible_available": list(compatible),
        })
        document["digest"] = _canonical_digest(document)
        return document

    if len(support) != budget:
        return finish(applies=False, pruned=False, reason="support_not_saturated")
    if candidate_base not in support:
        return finish(applies=False, pruned=False, reason="candidate_base_not_required")
    if candidate_base % 2 == 0:
        return finish(applies=False, pruned=False, reason="candidate_base_not_odd")
    if candidate_exponent == 1:
        return finish(applies=False, pruned=False, reason="zsigmondy_index_two_exception")
    if _dyadic_cost(candidate_base, candidate_exponent) != 1:
        return finish(applies=True, pruned=True, reason="candidate_cost_exceeds_saturation")

    order = 2 * candidate_exponent
    available = tuple(sorted(set(prefixes) | (set(support) - {candidate_base})))
    congruent = tuple(prime for prime in available if (prime - 1) % order == 0)
    # These are necessary, not sufficient, exact-order conditions. Retaining
    # lower-order false positives can only decline a valid prune.
    compatible = tuple(
        prime for prime in congruent if pow(candidate_base, order, prime) == 1
    )
    if compatible:
        return finish(
            applies=True, pruned=False, reason="compatible_recipient_may_exist",
            compatible=compatible, congruent=congruent,
        )
    return finish(
        applies=True, pruned=True, reason="primitive_order_recipient_unavailable",
        congruent=congruent,
    )


def _expect_error(function, fragment):
    try:
        function()
    except PruneInputError as error:
        assert fragment in str(error), (fragment, str(error))
        return
    raise AssertionError(f"expected input error containing {fragment!r}")


def selftest():
    positive = decide(
        residual_numerator=22, residual_denominator=21,
        support_factors=((3, 1), (7, 1)), prefix_bases=(11,), budget=2,
        candidate_base=3, candidate_exponent=2,
    )
    assert positive["pruned"] and positive["reason"] \
        == "primitive_order_recipient_unavailable"
    assert validate_decision(positive) is positive
    assert verify_decision(positive) is positive
    changed = dict(positive)
    changed["residual"] = [positive["residual"][0] + 1, positive["residual"][1]]
    _expect_error(lambda: validate_decision(changed), "decision digest mismatch")
    changed = dict(positive)
    changed["reason"] = "compatible_recipient_may_exist"
    changed["pruned"] = False
    changed["digest"] = _canonical_digest(
        {key: value for key, value in changed.items() if key != "digest"}
    )
    validate_decision(changed)
    _expect_error(lambda: verify_decision(changed), "arithmetic replay")

    compatible = decide(
        residual_numerator=14, residual_denominator=15,
        support_factors=((3, 1), (5, 1)), prefix_bases=(7,), budget=2,
        candidate_base=3, candidate_exponent=2,
    )
    assert not compatible["pruned"] and compatible["compatible_available"] == [5]

    index_two = decide(
        residual_numerator=10, residual_denominator=3,
        support_factors=((3, 1),), prefix_bases=(5,), budget=1,
        candidate_base=3, candidate_exponent=1,
    )
    assert not index_two["applies"] and not index_two["pruned"]
    assert index_two["reason"] == "zsigmondy_index_two_exception"

    _expect_error(lambda: decide(
        residual_numerator=5, residual_denominator=2,
        support_factors=((2, 1),), prefix_bases=(), budget=1,
        candidate_base=2, candidate_exponent=3,
    ), "odd primes")

    costly = decide(
        residual_numerator=10, residual_denominator=21,
        support_factors=((3, 1), (7, 1)), prefix_bases=(5,), budget=2,
        candidate_base=3, candidate_exponent=3,
    )
    assert costly["pruned"] and costly["reason"] == "candidate_cost_exceeds_saturation"

    _expect_error(lambda: decide(
        residual_numerator=21, residual_denominator=63,
        support_factors=((3, 2), (7, 1)), prefix_bases=(11,), budget=2,
        candidate_base=3, candidate_exponent=2,
    ), "residual must be reduced")
    _expect_error(lambda: decide(
        residual_numerator=22, residual_denominator=27,
        support_factors=((3, 1), (9, 1)), prefix_bases=(11,), budget=2,
        candidate_base=3, candidate_exponent=2,
    ), "claimed prime is composite")
    _expect_error(lambda: decide(
        residual_numerator=26, residual_denominator=21,
        support_factors=((3, 1), (7, 1)), prefix_bases=(11,), budget=2,
        candidate_base=3, candidate_exponent=2,
    ), "numerator has odd support")
    _expect_error(lambda: decide(
        residual_numerator=22, residual_denominator=21,
        support_factors=((3, 1), (7, 1)), prefix_bases=(11,), budget=2,
        candidate_base=3, candidate_exponent=2,
        limits=Limits(max_integer_bits=HARD_MAX_INTEGER_BITS + 1),
    ), "hard ceiling")

    unsaturated = decide(
        residual_numerator=22, residual_denominator=21,
        support_factors=((3, 1), (7, 1)), prefix_bases=(11,), budget=3,
        candidate_base=3, candidate_exponent=2,
    )
    assert not unsaturated["applies"] and not unsaturated["pruned"]
    print("primitive-order saturation module self-test: ok")


if __name__ == "__main__":
    selftest()
