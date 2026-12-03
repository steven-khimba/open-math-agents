"""Check the residue and binomial conclusions using direct modular powers."""


def check_residues(center_factor: int) -> int:
    checked = 0
    for k in range(3, 13):
        center = center_factor << k
        for delta in range(1, center // 8 + 1, 2):
            for coefficient in range(1, 10):
                weight = coefficient
                for quotient in range(8):
                    if weight * delta > center // 8:
                        break
                    for remainder in range(k):
                        exponent = quotient * k + remainder
                        lower = center - delta
                        defect = (-coefficient * pow(2, exponent, lower)) % lower or lower
                        assert 4 * weight * center_factor**quotient * defect >= center
                        checked += 1
                        if coefficient % 2 == 0:
                            continue
                        upper = center + delta
                        defect = (-coefficient * pow(2, exponent, upper)) % upper or upper
                        adjusted_defect = center_factor**quotient * defect
                        if quotient % 2 == 0:
                            assert 4 * weight * adjusted_defect >= center
                        elif weight << remainder <= center // 2:
                            assert adjusted_defect >= weight << remainder
                        else:
                            assert 2 * adjusted_defect > 1 << remainder
                        checked += 1
                    weight *= delta
    return checked


def check_binomial_divisors(center_factor: int) -> tuple[int, int]:
    checked = divisors = 0
    for k in range(3, 13):
        center = center_factor << k
        for exponent in range(1, 12 * k):
            quotient, remainder = divmod(exponent, k)
            for delta in range(1, center // 8 + 1, 2):
                if delta ** (quotient + 1) > center // 8:
                    break
                if 4 * (center_factor * delta)**quotient >= center:
                    break
                for sign in (-1, 1):
                    label = center + sign * delta
                    checked += 1
                    if (pow(2, exponent, label) + 1) % label == 0:
                        assert sign == 1 and delta == center_factor
                        assert remainder == 0 and quotient % 2 == 1
                        divisors += 1
    return checked, divisors


def check_rational_centers() -> tuple[int, int]:
    checked = divisors = 0
    for denominator, numerator in ((3, 1), (3, 5), (5, 1), (7, 3)):
        for k in range(3, 13):
            center = numerator << k
            for exponent in range(1, 12 * k):
                quotient, remainder = divmod(exponent, k)
                for delta in range(1, center // (8 * denominator) + 1, 2):
                    weight = delta**quotient
                    if 8 * denominator * weight * delta > center:
                        break
                    if 4 * denominator**2 * numerator**quotient * weight >= center:
                        break
                    for sign in (-1, 1):
                        label, leftover = divmod(center + sign * delta, denominator)
                        if leftover or label <= 1:
                            continue
                        checked += 1
                        if (pow(2, exponent, label) + 1) % label == 0:
                            assert sign == 1 and delta == numerator
                            assert remainder == 0 and quotient % 2 == 1
                            divisors += 1
    return checked, divisors


if __name__ == "__main__":
    for center_factor in (1, 3, 5, 9):
        print(f"Center factor {center_factor}: {check_residues(center_factor)} residue inequalities")
        checks, matches = check_binomial_divisors(center_factor)
        print(f"Center factor {center_factor}: {checks} binomial checks, {matches} divisors")
    checks, matches = check_rational_centers()
    print(f"Rational centers: {checks} binomial checks, {matches} divisors")
