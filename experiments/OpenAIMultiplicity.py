"""Low-multiplicity successor restrictions from the OpenAI repunit estimate.

The mathematical input is the negative-base specialisation recorded in
research/erdos1052/2026-12-15-openai.md.  This module does not treat the
specialisation as a proof checker.  It turns that input into reusable,
conservative successor-graph obligations and checks them against exact data.

There are two deliberately separate kinds of obligation.  Corollary 7.3
gives a low-multiplicity prime in the *full* successor ``p^e + 1`` when
``e >= 4``.  The signed repunit calculation gives an odd low-multiplicity
prime in an alternating-quotient layer.  A layer witness is not promoted to
a low-multiplicity full-successor edge unless the intervening LTE terms have
also been checked.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from math import gcd

from sympy import factorint, isprime, primerange

import upn


# The completed negative-base calculation covers every a >= 2 and odd n >= 13.
THRESHOLDS = ((2, 13),)


@dataclass(frozen=True)
class Layer:
    """One factor H_length(base^denominator_exponent) of p^e + 1."""

    component_base: int
    component_exponent: int
    layer_prime: int
    layer_level: int
    denominator_exponent: int
    numerator_exponent: int

    @property
    def effective_base(self) -> int:
        return self.component_base**self.denominator_exponent

    @property
    def odd_length(self) -> int:
        return self.layer_prime

    @property
    def certified(self) -> bool:
        return low_multiplicity_certified(
            self.effective_base, self.odd_length
        ) or mersenne_quotient_certified(self.effective_base, self.odd_length)

    def value(self) -> int:
        a = self.effective_base
        return (a**self.odd_length + 1) // (a + 1)


@dataclass(frozen=True)
class WholeQuotient:
    """The full odd-index quotient after removing p^(2^s) + 1."""

    component_base: int
    component_exponent: int
    two_part: int
    odd_length: int

    @property
    def effective_base(self) -> int:
        return self.component_base**self.two_part

    @property
    def certified(self) -> bool:
        return self.odd_length > 1 and (
            low_multiplicity_certified(self.effective_base, self.odd_length)
            or mersenne_quotient_certified(self.effective_base, self.odd_length)
        )

    def value(self) -> int:
        if self.odd_length == 1:
            return 1
        a = self.effective_base
        return (a**self.odd_length + 1) // (a + 1)


@dataclass(frozen=True)
class ClosedTargetResult:
    certified: bool
    witnesses: tuple[tuple[int, int], ...]
    allowed: bool


def low_multiplicity_certified(effective_base: int, odd_length: int) -> bool:
    """Return whether the proved monotone region covers H_n(a)."""
    if effective_base < 2 or odd_length < 3 or odd_length % 2 == 0:
        return False
    return any(effective_base >= base and odd_length >= length
               for base, length in THRESHOLDS)


def successor_low_multiplicity_certified(base: int, exponent: int) -> bool:
    """Whether the primitive-sum witness covers the full successor."""
    if base < 2 or exponent < 1:
        return False
    return exponent >= 4 or (exponent == 3 and base in (2, 3))


def is_mersenne_base(base: int) -> bool:
    return (
        base >= 7
        and isprime(base)
        and base + 1 == 1 << ((base + 1).bit_length() - 1)
    )


def mersenne_quotient_certified(base: int, odd_length: int) -> bool:
    """Corollary 7.3 shortcut when the baseline is a large power of two."""
    return is_mersenne_base(base) and odd_length >= 5 and odd_length % 2 == 1


def two_part(n: int) -> int:
    if n < 1:
        raise ValueError("exponent must be positive")
    return n & -n


def whole_odd_quotient(base: int, exponent: int) -> WholeQuotient:
    power = two_part(exponent)
    return WholeQuotient(base, exponent, power, exponent // power)


def prime_power_layers(base: int, exponent: int) -> tuple[Layer, ...]:
    """Return every odd prime-power layer known to divide base^exponent+1.

    If exponent = 2^s m with m odd and ell^j divides m, the returned layer is

        (base^(2^s ell^j) + 1) / (base^(2^s ell^(j-1)) + 1).
    """
    if base < 2 or exponent < 1:
        raise ValueError("base >= 2 and exponent >= 1 are required")
    power = two_part(exponent)
    odd = exponent // power
    layers = []
    for prime, multiplicity in sorted(factorint(odd).items()):
        prime = int(prime)
        previous = power
        for level in range(1, int(multiplicity) + 1):
            current = previous * prime
            layers.append(Layer(base, exponent, prime, level, previous, current))
            previous = current
    return tuple(layers)


def geometric_sum_mod(x: int, count: int, modulus: int) -> int:
    """Return 1 + x + ... + x^(count-1) modulo modulus in O(log count)."""
    if count < 0 or modulus < 1:
        raise ValueError("nonnegative count and positive modulus required")

    def rec(n: int) -> tuple[int, int]:
        if n == 0:
            return 1 % modulus, 0
        power, total = rec(n // 2)
        doubled_power = power * power % modulus
        doubled_total = total * (1 + power) % modulus
        if n % 2 == 0:
            return doubled_power, doubled_total
        return doubled_power * x % modulus, (doubled_total + doubled_power) % modulus

    return rec(count)[1]


def quotient_valuation(effective_base: int, odd_length: int, prime: int,
                       cap: int = 3) -> int:
    """Return min(v_p(H_n(a)), cap) without constructing H_n(a)."""
    if not isprime(prime):
        raise ValueError("target must be prime")
    # H_n(a) = 1 - a + a^2 - ... + a^(n-1) for odd n.
    for valuation in range(1, cap + 1):
        modulus = prime**valuation
        if geometric_sum_mod(-effective_base % modulus, odd_length, modulus):
            return valuation - 1
    return cap


def successor_valuation(base: int, exponent: int, prime: int, cap: int = 3) -> int:
    """Return min(v_q(base^exponent + 1), cap) by modular powering."""
    if not isprime(prime):
        raise ValueError("target must be prime")
    for valuation in range(1, cap + 1):
        modulus = prime**valuation
        if (pow(base, exponent, modulus) + 1) % modulus:
            return valuation - 1
    return cap


def integer_valuation(number: int, prime: int) -> int:
    """Return the ordinary valuation of a positive integer at ``prime``."""
    if number < 1 or not isprime(prime):
        raise ValueError("a positive number and a prime are required")
    valuation = 0
    while number % prime == 0:
        valuation += 1
        number //= prime
    return valuation


def quotient_witness_transfer(
    base: int,
    denominator_exponent: int,
    numerator_exponent: int,
    full_exponent: int,
    prime: int,
    cap: int = 3,
) -> dict:
    """Check, rather than assume, transfer of a layer witness by LTE.

    The quotient is

        (base^numerator_exponent + 1) /
        (base^denominator_exponent + 1),

    and both exponent ratios must be odd.  For an odd quotient prime ``q``,
    LTE gives

        v_q(base^full_exponent + 1)
          = v_q(quotient) + v_q(base^denominator_exponent + 1)
            + v_q(full_exponent / numerator_exponent).

    The returned valuations are capped at ``cap``.  In particular,
    ``survives_low`` is false when a valuation-one or valuation-two quotient
    witness is amplified to valuation at least three in the full successor.
    """
    if prime == 2 or not isprime(prime):
        raise ValueError("an odd prime quotient witness is required")
    if not (
        denominator_exponent >= 1
        and numerator_exponent % denominator_exponent == 0
        and full_exponent % numerator_exponent == 0
        and (numerator_exponent // denominator_exponent) % 2 == 1
        and (full_exponent // numerator_exponent) % 2 == 1
    ):
        raise ValueError("both exponent ratios must be positive and odd")

    odd_length = numerator_exponent // denominator_exponent
    quotient_order = quotient_valuation(
        base**denominator_exponent, odd_length, prime, cap
    )
    if quotient_order == 0:
        raise ValueError("prime does not divide the quotient")
    baseline_order = successor_valuation(
        base, denominator_exponent, prime, cap
    )
    remaining_order = integer_valuation(
        full_exponent // numerator_exponent, prime
    )
    predicted_numerator_order = min(cap, quotient_order + baseline_order)
    predicted_full_order = min(
        cap, quotient_order + baseline_order + remaining_order
    )
    actual_numerator_order = successor_valuation(
        base, numerator_exponent, prime, cap
    )
    actual_full_order = successor_valuation(base, full_exponent, prime, cap)
    if actual_numerator_order != predicted_numerator_order:
        raise AssertionError("LTE numerator transfer check failed")
    if actual_full_order != predicted_full_order:
        raise AssertionError("LTE full-successor transfer check failed")
    return {
        "prime": prime,
        "quotient_valuation": quotient_order,
        "baseline_valuation": baseline_order,
        "remaining_multiplier_valuation": remaining_order,
        "full_successor_valuation": actual_full_order,
        "survives_low": actual_full_order in (1, 2),
        "lte_verified": True,
    }


def closed_target_filter(effective_base: int, odd_length: int,
                         closed_targets: tuple[int, ...] | list[int] | set[int]
                         ) -> ClosedTargetResult:
    """Test an exhaustive closed target set for one quotient obligation.

    This function is sound only when ``closed_targets`` is exhaustive for the
    odd factors of the quotient.  With partial factor data, absence of a
    witness must be reported as unresolved rather than as an exclusion.
    """
    certified = (
        low_multiplicity_certified(effective_base, odd_length)
        or mersenne_quotient_certified(effective_base, odd_length)
    )
    witnesses = tuple(sorted(
        (target, valuation)
        for target in set(closed_targets)
        if (valuation := quotient_valuation(effective_base, odd_length, target)) in (1, 2)
    ))
    return ClosedTargetResult(certified, witnesses, not certified or bool(witnesses))


def closed_component_filter(base: int, exponent: int,
                            closed_targets: tuple[int, ...] | list[int] | set[int]
                            ) -> dict:
    """Apply every certified obligation to an exhaustive successor target set.

    The result keeps each layer separate and makes no distinctness claim.  A
    caller may reject the closed candidate exactly when ``allowed`` is false.
    """
    # Quotient witnesses are always odd, but the full-successor theorem may
    # be witnessed only by 2.  Add that structural factor automatically so a
    # caller supplying an exhaustive set of odd targets cannot create a false
    # exclusion.
    targets = tuple(sorted(
        set(closed_targets) | ({2} if base % 2 == 1 else set())
    ))
    whole = whole_odd_quotient(base, exponent)
    rows = []
    successor_certified = successor_low_multiplicity_certified(base, exponent)
    successor_witnesses = tuple(sorted(
        (target, valuation)
        for target in targets
        if (valuation := successor_valuation(base, exponent, target)) in (1, 2)
    ))
    rows.append({
        "kind": "full_successor",
        "certified": successor_certified,
        "witnesses": successor_witnesses,
        "allowed": not successor_certified or bool(successor_witnesses),
    })
    if whole.odd_length > 1:
        negative_certified = low_multiplicity_certified(
            whole.effective_base, whole.odd_length
        ) or mersenne_quotient_certified(whole.effective_base, whole.odd_length)
        quotient_witnesses = tuple(sorted(
            (target, valuation)
            for target in targets
            if (valuation := quotient_valuation(
                whole.effective_base, whole.odd_length, target
            )) in (1, 2)
        ))
        rows.append({
            "kind": "whole",
            "effective_base": whole.effective_base,
            "odd_length": whole.odd_length,
            "result": ClosedTargetResult(
                negative_certified, quotient_witnesses,
                not negative_certified or bool(quotient_witnesses),
            ),
            "transferred_witnesses": tuple(
                quotient_witness_transfer(
                    base, whole.two_part, exponent, exponent, target
                )
                for target, _ in quotient_witnesses
            ),
        })
    for layer in prime_power_layers(base, exponent):
        layer_certified = layer.certified
        quotient_witnesses = tuple(sorted(
            (target, valuation)
            for target in targets
            if (valuation := quotient_valuation(
                layer.effective_base, layer.odd_length, target
            )) in (1, 2)
        ))
        result = ClosedTargetResult(
            layer_certified, quotient_witnesses,
            not layer_certified or bool(quotient_witnesses),
        )
        rows.append({
            "kind": "prime_power_layer",
            "layer_prime": layer.layer_prime,
            "layer_level": layer.layer_level,
            "effective_base": layer.effective_base,
            "odd_length": layer.odd_length,
            "result": result,
            "transferred_witnesses": tuple(
                quotient_witness_transfer(
                    base,
                    layer.denominator_exponent,
                    layer.numerator_exponent,
                    exponent,
                    target,
                )
                for target, _ in result.witnesses
            ),
        })
    return {
        "component": (base, exponent),
        "targets": targets,
        "obligations": rows,
        "allowed": all(
            row["allowed"] if row["kind"] == "full_successor"
            else row["result"].allowed
            for row in rows
        ),
    }


def successor_dichotomy_filter(
    base: int,
    exponent: int,
    target_exponents: dict[int, int],
    incoming_sources: dict[int, set[int]],
    successor_edges: dict[int, int] | None = None,
) -> dict:
    """Apply the full successor graph dichotomy to an exact closed candidate.

    An odd low-multiplicity receiver is legal when its row exponent is at
    most two or another source also supplies it.  Prime 2 is the exceptional
    legal witness for an odd source.  A binary source has an odd successor.
    """
    targets = tuple(
        exact_successor_edges(base, exponent)
        if successor_edges is None else successor_edges
    )
    filtered = closed_component_filter(base, exponent, targets)
    full = filtered["obligations"][0]
    acceptable = []
    rejected = []
    for target, multiplicity in full["witnesses"]:
        others = tuple(sorted(incoming_sources.get(target, set()) - {base}))
        target_exponent = target_exponents.get(target, 0)
        legal = (
            target == 2 and base != 2
            or 1 <= target_exponent <= 2
            or bool(others)
        )
        row = (target, multiplicity, target_exponent, others)
        (acceptable if legal else rejected).append(row)
    return {
        "component": (base, exponent),
        "certified": full["certified"],
        # Retain signed-quotient obligations in the graph report, but do not
        # promote their witnesses to full-successor edges here.
        "quotient_obligations": tuple(filtered["obligations"][1:]),
        "acceptable_witnesses": tuple(acceptable),
        "rejected_witnesses": tuple(rejected),
        "allowed": not full["certified"] or bool(acceptable),
    }


def exact_closed_graph_report(
    components: dict[int, int], max_bits: int = 8192
) -> dict:
    """Apply the full-successor restriction to an exact component graph.

    ``components`` is the candidate factorisation ``{prime: exponent}``.
    Every successor is factored, including the binary successor.  A theorem
    rejection is reported only when every successor target is present in the
    component set, so partial component ledgers remain unresolved rather than
    being rejected.
    """
    if not components:
        raise ValueError("at least one component is required")
    for base, exponent in components.items():
        if not isprime(base) or exponent < 1:
            raise ValueError("components must have prime bases and positive exponents")
        if exponent * base.bit_length() > max_bits:
            raise ValueError("component too large for exact graph audit")

    edge_rows = {
        (base, exponent): exact_successor_edges(base, exponent)
        for base, exponent in sorted(components.items())
    }
    incoming_sources: dict[int, set[int]] = {}
    incoming_valuations: dict[int, int] = {}
    for (base, _), edges in edge_rows.items():
        for target, multiplicity in edges.items():
            incoming_sources.setdefault(target, set()).add(base)
            incoming_valuations[target] = (
                incoming_valuations.get(target, 0) + multiplicity
            )

    missing_targets = tuple(sorted(set(incoming_sources) - set(components)))
    closed = not missing_targets
    theorem_rows = []
    for (base, exponent), edges in edge_rows.items():
        if not successor_low_multiplicity_certified(base, exponent):
            continue
        theorem_rows.append(successor_dichotomy_filter(
            base,
            exponent,
            components,
            incoming_sources,
            successor_edges=edges,
        ))

    conservation = {
        target: {
            "incoming": incoming_valuations.get(target, 0),
            "required": exponent + (1 if target == 2 else 0),
        }
        for target, exponent in sorted(components.items())
    }
    conservation_ok = closed and all(
        row["incoming"] == row["required"] for row in conservation.values()
    )
    excluded = closed and any(not row["allowed"] for row in theorem_rows)
    return {
        "components": dict(sorted(components.items())),
        "edges": edge_rows,
        "incoming_sources": incoming_sources,
        "missing_targets": missing_targets,
        "closed": closed,
        "conservation": conservation,
        "conservation_ok": conservation_ok,
        "theorem_rows": tuple(theorem_rows),
        "excluded_by_multiplicity": excluded,
        "multiplicity_allowed": None if not closed else not excluded,
        "allowed": None if not closed else conservation_ok and not excluded,
    }


def exact_layer_overlaps(layers: tuple[Layer, ...], max_bits: int = 8192
                         ) -> tuple[tuple[int, int, int], ...]:
    """Return nontrivial pairwise gcds, refusing layers above max_bits."""
    values = []
    for layer in layers:
        estimated_bits = layer.numerator_exponent * layer.component_base.bit_length()
        if estimated_bits > max_bits:
            raise ValueError("layer too large for exact disjointness check")
        values.append(layer.value())
    return tuple(
        (i, j, common)
        for i in range(len(values))
        for j in range(i + 1, len(values))
        if (common := gcd(values[i], values[j])) > 1
    )


def exact_successor_edges(base: int, exponent: int,
                          include_two: bool = True) -> dict[int, int]:
    return {
        int(prime): int(multiplicity)
        for prime, multiplicity in factorint(base**exponent + 1).items()
        if include_two or prime != 2
    }


def audit_exact_component(base: int, exponent: int, max_bits: int = 8192) -> dict:
    """Audit theorem obligations and layer overlap on one exact component."""
    if exponent * base.bit_length() > max_bits:
        raise ValueError("component too large for exact audit")
    edges = exact_successor_edges(base, exponent)
    layers = prime_power_layers(base, exponent)
    filtered = closed_component_filter(base, exponent, tuple(edges))
    if not filtered["allowed"]:
        raise AssertionError("exact graph violates a certified quotient obligation")
    layer_rows = [
        {
            "layer_prime": row["layer_prime"],
            "layer_level": row["layer_level"],
            "effective_base": row["effective_base"],
            "certified": row["result"].certified,
            "witnesses": row["result"].witnesses,
        }
        for row in filtered["obligations"]
        if row["kind"] == "prime_power_layer"
    ]
    whole_rows = [row for row in filtered["obligations"] if row["kind"] == "whole"]
    whole_result = whole_rows[0]["result"] if whole_rows else ClosedTargetResult(False, (), True)
    return {
        "component": (base, exponent),
        "edges": edges,
        "successor_certified": filtered["obligations"][0]["certified"],
        "successor_witnesses": filtered["obligations"][0]["witnesses"],
        "whole_certified": whole_result.certified,
        "whole_witnesses": whole_result.witnesses,
        "layers": layer_rows,
        "layer_overlaps": exact_layer_overlaps(layers, max_bits),
    }


CERTIFICATES = {
    17: {3: 7, 5: 11, 7: 211, 11: 23, 13: 131},
    19: {3: 13, 5: 31, 7: 71, 11: 11305933, 13: 53},
    31: {3: 13, 5: 25793611, 7: 71, 11: 23, 13: 55823},
}


def self_test() -> None:
    # The fifteen exact width-eight certificates.
    for index, row in CERTIFICATES.items():
        base = 2**index - 1
        for exponent, witness in row.items():
            assert isprime(witness)
            assert quotient_valuation(base, exponent, witness) == 1

    # Fast modular valuation agrees with exact factorisation on small inputs.
    for base in (3, 5, 7, 11, 31):
        for length in (3, 5, 9, 15, 17, 19, 23):
            factors = factorint((base**length + 1) // (base + 1))
            for prime, multiplicity in factors.items():
                assert quotient_valuation(base, length, int(prime)) == min(3, multiplicity)

    # Prime-power layers need not be disjoint for a general base.  The first
    # control is small.  The second has two certified 17-layers sharing 17.
    overlaps = exact_layer_overlaps(prime_power_layers(5, 9))
    assert overlaps == ((0, 1, 3),)
    certified_overlaps = exact_layer_overlaps(prime_power_layers(67, 17**2))
    assert certified_overlaps == ((0, 1, 17),)
    assert quotient_valuation(67, 17, 17) == 1
    assert successor_valuation(67, 17**2, 17) == 3
    transfer = quotient_witness_transfer(67, 1, 17, 17**2, 17)
    assert transfer == {
        "prime": 17,
        "quotient_valuation": 1,
        "baseline_valuation": 1,
        "remaining_multiplier_valuation": 1,
        "full_successor_valuation": 3,
        "survives_low": False,
        "lte_verified": True,
    }

    # For a Mersenne source the corresponding checked 17-layers are disjoint.
    assert exact_layer_overlaps(prime_power_layers(31, 17**2)) == ()

    # Odd and even exponent paths through an actual exact successor graph.
    odd_audit = audit_exact_component(31, 17)
    assert odd_audit["whole_certified"] and odd_audit["whole_witnesses"]
    assert closed_component_filter(31, 17, tuple(odd_audit["edges"]))["allowed"]
    assert not closed_component_filter(31, 17, (13,))["allowed"]
    even_audit = audit_exact_component(5, 34)
    assert even_audit["whole_certified"] and even_audit["whole_witnesses"]

    # Full-successor and graph-wide consequences, including the actual 3^19
    # component and the binary source.
    core = audit_exact_component(3, 19)
    assert core["successor_witnesses"] == ((2, 2), (2851, 1), (101917, 1))
    assert quotient_witness_transfer(3, 1, 19, 19, 2851)["survives_low"]
    assert successor_dichotomy_filter(
        3, 19, {2: 100, 2851: 1, 101917: 1},
        {2: {3}, 2851: {3}, 101917: {3}},
    )["allowed"]
    assert not successor_dichotomy_filter(
        7, 5, {2: 100, 11: 3, 191: 3},
        {2: {7}, 11: {7}, 191: {7}},
    )["allowed"]
    assert not successor_dichotomy_filter(
        2, 8, {257: 3}, {257: {2}},
    )["allowed"]
    assert successor_dichotomy_filter(
        2, 8, {257: 3}, {257: {2, 3}},
    )["allowed"]

    # Supplying only exhaustive odd targets is safe: the structural factor 2
    # is retained for the full-successor theorem.
    assert closed_component_filter(5, 4, (313,))["allowed"]

    # Exercise complete graph integration, including binary source rows in
    # the two largest known examples.
    for number in upn.KNOWN_UPNS:
        graph = exact_closed_graph_report(upn.factorization(number))
        assert graph["closed"] and graph["conservation_ok"]
        assert graph["allowed"] and not graph["excluded_by_multiplicity"]
        components = upn.odd_components(number)
        for base, exponent in components.items():
            edges = exact_successor_edges(base, exponent)
            odd_edges = {prime: order for prime, order in edges.items() if prime != 2}
            assert odd_edges == upn.successor_odd_factors((base, exponent))


def coverage_scan(max_exponent: int = 40) -> dict:
    """Measure obligations on the real z < 1269 cascade search domain."""
    bases = tuple(int(prime) for prime in primerange(3, 1269))
    rows = []
    for exponent in range(3, max_exponent + 1):
        full = sum(successor_low_multiplicity_certified(base, exponent) for base in bases)
        whole = sum(whole_odd_quotient(base, exponent).certified for base in bases)
        obligations = sum(
            layer.certified
            for base in bases
            for layer in prime_power_layers(base, exponent)
        )
        if full or whole or obligations:
            rows.append({
                "exponent": exponent,
                "certified_full_successors": full,
                "certified_whole_rows": whole,
                "certified_layer_obligations": obligations,
            })
    return {
        "base_count": len(bases),
        "max_exponent": max_exponent,
        "binary_full_successor_exponents": tuple(
            exponent for exponent in range(3, max_exponent + 1)
            if successor_low_multiplicity_certified(2, exponent)
        ),
        "rows": rows,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-exponent", type=int, default=40)
    args = parser.parse_args()
    self_test()
    print("Self-test passed, including 15 width-eight certificates and overlap controls.")
    scan = coverage_scan(args.max_exponent)
    print(f"Cascade domain has {scan['base_count']} odd prime bases below 1269.")
    print("Binary full-successor exponents:", scan["binary_full_successor_exponents"])
    for row in scan["rows"]:
        print(
            f"e={row['exponent']}: full={row['certified_full_successors']}, "
            f"whole={row['certified_whole_rows']}, "
            f"prime-power layers={row['certified_layer_obligations']}"
        )


if __name__ == "__main__":
    main()
