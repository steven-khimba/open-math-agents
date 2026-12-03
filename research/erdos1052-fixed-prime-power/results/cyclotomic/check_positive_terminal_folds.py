"""Exact replay of positive terminal folds and both final-terminal estimates."""

from math import gcd, prod
from random import Random


def ceil_log2(value):
    return (value - 1).bit_length()


def lattice_count(scales, budget):
    if not scales:
        return int(budget >= 0)
    scale = scales[0]
    return sum(
        lattice_count(scales[1:], budget - scale * multiplicity)
        for multiplicity in range(1, budget // scale + 1)
    )


def replay(terminals, budget, coefficient):
    terminals = [(terminal[0], terminal[1], terminal[2] if len(terminal) == 3 else 1)
                 for terminal in terminals]
    shifts = [valuation for _, valuation, _ in terminals]
    labels = [(odd << valuation) - residual for odd, valuation, residual in terminals]
    for index, label in enumerate(labels):
        assert all(gcd(label, other) == 1 for other in labels[:index])
    seed = prod(labels)
    deficit = (-coefficient * (1 << budget)) % seed or seed
    current = deficit
    terms = [(1, budget)]
    multipliers = []
    residues = []
    coefficient_bounds = []
    counts = [1]
    for index, (odd, valuation, residual) in enumerate(terminals[:-1]):
        max_quotient = max(0, (budget - sum(shifts[:index])) // valuation)
        multiplier = odd**max_quotient
        residue = 0
        next_terms = []
        for term_coefficient, exponent in terms:
            quotient, remainder = divmod(exponent, valuation)
            residue_term = term_coefficient * odd ** (max_quotient - quotient)
            residue += (residue_term * residual**quotient) << remainder
            next_terms.extend(
                (residue_term * odd**step * residual**(quotient - 1 - step),
                 remainder + step * valuation)
                for step in range(quotient)
            )
        old_poly = sum(value << exponent for value, exponent in terms)
        new_poly = sum(value << exponent for value, exponent in next_terms)
        assert multiplier * old_poly == residue + labels[index] * new_poly
        assert (multiplier * current + coefficient * residue) % labels[index] == 0
        current = (multiplier * current + coefficient * residue) // labels[index]
        terms = next_terms
        assert len(terms) == lattice_count(shifts[:index + 1], budget)
        assert all((current + coefficient * new_poly) % p == 0 for p in labels[index + 1:])
        assert current > 0
        multipliers.append(multiplier)
        coefficient_bounds.append((odd * residual)**max_quotient)
        residues.append(residue)
        counts.append(len(terms))

    multiplier = prod(multipliers)
    prefix_product = prod(labels[:-1])
    correction = sum(
        residue * prod(multipliers[index + 1:]) * prod(labels[:index])
        for index, residue in enumerate(residues)
    )
    assert multiplier * deficit == prefix_product * current - coefficient * correction
    coefficient_bound = prod(coefficient_bounds)
    penalty = coefficient * coefficient_bound * sum(counts[:-1])
    assert coefficient * correction <= prefix_product * penalty

    odd, valuation, residual = terminals[-1]
    mersenne_checked = 0
    rotation_checked = 0
    if odd == residual == 1:
        loss = bin(coefficient).count("1") * (1 + ceil_log2(coefficient_bound)) * len(terms)
        precision = valuation - loss
        if precision >= 1:
            assert current >= (1 << precision) - 1
            if (1 << (precision - 1)) >= 1 + penalty:
                assert deficit * multiplier >= prefix_product << (precision - 1)
                mersenne_checked = 1

    if terms:
        rotation_bound = (max(exponent for _, exponent in terms) + valuation - 1) // valuation
        scale = 4 if residual == 1 else 8
        margin = ceil_log2(scale * (odd * residual)**rotation_bound *
                           coefficient * sum(value for value, _ in terms))
        if len(terms) * margin < valuation:
            shift = next(
                shift for shift in range(len(terms) * margin + 1)
                if all(
                    (exponent + shift) % valuation < valuation - margin
                    for _, exponent in terms
                )
            )
            rotated = sum(
                coefficient * value * odd ** (rotation_bound - ((exponent + shift) // valuation))
                * residual ** ((exponent + shift) // valuation) << ((exponent + shift) % valuation)
                for value, exponent in terms
            )
            scaled = (odd**rotation_bound * current) << shift
            assert rotated <= (1 << valuation) // scale
            assert (scaled + rotated) % labels[-1] == 0
            lower_power = valuation - (1 if residual == 1 else 2)
            assert scaled >= labels[-1] - rotated >= 1 << lower_power
            bound_power = lower_power - 1 - len(terms) * margin
            if bound_power >= 0 and (1 << bound_power) >= penalty * odd**rotation_bound:
                assert deficit * multiplier * odd**rotation_bound >= prefix_product << bound_power
            rotation_checked = 1
    else:
        assert current >= labels[-1]
        rotation_checked = 1
    return mersenne_checked, rotation_checked


def main():
    random = Random(1052)
    mersenne_checks = 0
    rotation_checks = 0
    trials = 0
    # Pairwise coprimality is enough for the integer quotient identity.
    exponents = [3, 5, 7, 11, 13, 17, 19, 23, 31, 47, 53, 61, 89, 107, 127]
    for index in range(1200):
        shifts = random.sample(exponents, random.randrange(1, 6))
        if index % 2:
            terminals = [(1, shift) for shift in shifts]
        else:
            terminals = []
            labels = []
            for shift in shifts:
                choices = [3, 5, 7, 9, 11, 13, 15, 1]
                random.shuffle(choices)
                for odd in choices:
                    label = (odd << shift) - 1
                    if all(gcd(label, other) == 1 for other in labels):
                        terminals.append((odd, shift))
                        labels.append(label)
                        break
            if not terminals:
                continue
        top = sum(shift for _, shift in terminals)
        budget = random.randrange(max(1, top // 2), 3 * top // 2 + 1)
        mersenne, rotation = replay(terminals, budget, random.randrange(1, 32, 2))
        mersenne_checks += mersenne
        rotation_checks += rotation
        trials += 1
    print(f"{trials} positive fold chains, {mersenne_checks} Mersenne bounds, "
          f"{rotation_checks} general final-terminal checks")

    checks = 0
    for _ in range(500):
        terminals = []
        labels = []
        for shift in random.sample(exponents[5:], random.randrange(1, 5)):
            for _ in range(20):
                odd, residual = random.randrange(1, 8, 2), random.randrange(3, 12, 2)
                label = (odd << shift) - residual
                if all(gcd(label, other) == 1 for other in labels):
                    terminals.append((odd, shift, residual))
                    labels.append(label)
                    break
        budget = sum(shift for _, shift, _ in terminals)
        _, rotation = replay(terminals, budget, 1)
        checks += rotation
    print(f"500 chains with larger dyadic defects, {checks} final rotations")


if __name__ == "__main__":
    main()
