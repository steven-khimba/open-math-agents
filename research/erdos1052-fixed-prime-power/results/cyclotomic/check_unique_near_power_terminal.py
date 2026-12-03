"""Check small simultaneous residue instances without using the block bounds."""

from collections import defaultdict
from math import isqrt, lcm


def primes_through(limit: int) -> list[bool]:
    flags = [False, False] + [True] * (limit - 1)
    for divisor in range(2, isqrt(limit) + 1):
        if flags[divisor]:
            for multiple in range(divisor * divisor, limit + 1, divisor):
                flags[multiple] = False
    return flags


def check() -> tuple[int, int, int, int]:
    is_prime = primes_through(11 * 2**11)
    by_cut: defaultdict[tuple[int, int, int], set[int]] = defaultdict(set)
    by_negative_cut: defaultdict[tuple[int, int, int], set[tuple[int, int, bool]]] = defaultdict(set)
    checked = admitted = 0
    for k in range(3, 12):
        for center_factor in (1, 3, 5, 9):
            center = center_factor << k
            for delta in range(1, center // 8 + 1, 2):
                labels = [label for label in (center - delta, center + delta) if is_prime[label]]
                if not labels:
                    continue
                for exponent in range(1, 9 * k):
                    quotient, remainder = divmod(exponent, k)
                    power = delta**quotient
                    if 8 * power * delta > center:
                        break
                    for coefficient in (1, 3, 5, 7, 9):
                        weight = coefficient * power
                        if 8 * weight * delta > center:
                            break
                        for label in labels:
                            if quotient:
                                overage = (coefficient * pow(2, exponent, label)) % label or label
                                if overage % 2 and 4 * weight * center_factor**quotient * overage < center:
                                    above = label > center
                                    assert not above or quotient % 2 == 0
                                    assert remainder == 0 and center_factor**quotient * overage == weight
                                    by_negative_cut[exponent, coefficient, overage].add((label, quotient, above))
                            # The second threshold forces a qualifying defect
                            # below the modulus, so the least positive residue
                            # suffices to enumerate all candidates.
                            defect = (-coefficient * pow(2, exponent, label)) % label or label
                            checked += 1
                            if defect % 2 == 0 or 4 * weight * center_factor**quotient * defect >= center:
                                continue
                            assert label == center + delta and quotient % 2 == 1 and remainder == 0
                            assert center_factor**quotient * defect == weight
                            by_cut[exponent, coefficient, defect].add(label)
                            admitted += 1
    assert all(len(labels) == 1 for labels in by_cut.values())
    for entries in by_negative_cut.values():
        common_exponent = lcm(*(quotient for _, quotient, _ in entries))
        upper_labels = {label for label, _, above in entries if above}
        powers_of_two = (common_exponent & -common_exponent).bit_length()
        assert len(upper_labels) <= powers_of_two
    return checked, admitted, len(by_cut), len(by_negative_cut)


if __name__ == "__main__":
    checked, admitted, cuts, negative_cuts = check()
    print(f"Checked {checked} exact residue cases, including {admitted} qualifying presentations")
    print(f"Unique prime in each of {cuts} qualifying (exponent, coefficient, defect) triples")
    print(f"Upper-side prime count checked in {negative_cuts} negative-defect triples")
