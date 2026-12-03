"""Certify restrictions on small primitive terminal components at e=556."""

from itertools import combinations
from math import gcd, isqrt

from check_q5_s2_exact_core import could_be_prime


EXPONENT = 556
ODD_ORDER = 139
PRIMITIVE = (5**EXPONENT+1)//626
SPAN = PRIMITIVE.bit_length()
FIVE = tuple(5**j for j in range(EXPONENT+1))
INVERSE_TWO = tuple(pow(2, -b, ODD_ORDER) for b in range(SPAN+1))
CHARGES = {}
for charge in range(EXPONENT+1):
    CHARGES.setdefault(pow(5, charge, ODD_ORDER), []).append(charge)


def main():
    assert pow(2, PRIMITIVE-1, PRIMITIVE) != 1 and gcd(2, PRIMITIVE) == 1
    assert pow(5, EXPONENT, 313**2) != 313**2-1 and PRIMITIVE % 313
    assert pow(5, 69, ODD_ORDER) == 1
    assert all(pow(5, 69//p, ODD_ORDER) != 1 for p in (3, 23))
    charges = tuple(range(138, EXPONENT+1, 138))
    for charge in charges:
        assert gcd(PRIMITIVE, 2*FIVE[charge]-1) == 1
    print('Leaf root charges', charges, 'all coprime to the primitive factor')

    checked = {}

    def check(shape, label, charge):
        if charge > EXPONENT or label > PRIMITIVE or label < 7:
            return
        assert label % ODD_ORDER == 1 and gcd(label, PRIMITIVE) == 1
        checked[shape] = checked.get(shape, 0) + 1

    for span in range(1, SPAN):
        for charge in range((span+1)%2, EXPONENT+1, 2):
            child = (FIVE[charge] << span)-1
            if child < 7 or child % ODD_ORDER == 0:
                continue
            for root_charge in CHARGES.get(pow(child, -1, ODD_ORDER), ()):
                if root_charge % 2 == 0:
                    check('pair', 2*FIVE[root_charge]*child-1, charge+root_charge)

    neutral = []
    for span in range(3, SPAN, 2):
        if any(span % divisor == 0 for divisor in range(2, isqrt(span)+1)):
            continue
        label = (1 << span)-1
        if could_be_prime(label):
            assert label % ODD_ORDER != 0
            neutral.append((span, label))
    print('Neutral leaf exponents', [span for span, _ in neutral])

    for leaf_span, leaf in neutral:
        inverse = pow(leaf, -1, ODD_ORDER)
        for span in range(1, SPAN-leaf_span):
            middle = (leaf << span)-1
            if span % 2 and middle % ODD_ORDER:
                for charge in CHARGES.get(pow(middle, -1, ODD_ORDER), ()):
                    if charge % 2 == 0:
                        check('chain root charge', 2*FIVE[charge]*middle-1, charge)
            charge_residue = 2*INVERSE_TWO[span]*inverse % ODD_ORDER
            for charge in CHARGES.get(charge_residue, ()):
                if charge > 0 and (span+charge) % 2:
                    check('chain middle charge', 2*((leaf*FIVE[charge] << span)-1)-1, charge)

    for span in range(1, SPAN, 2):
        requirement = (1+2*INVERSE_TWO[span]) % ODD_ORDER
        for leaf_span in range(1, SPAN-span):
            for charge in CHARGES.get(requirement*INVERSE_TWO[leaf_span] % ODD_ORDER, ()):
                if charge > 0 and (leaf_span+charge) % 2:
                    leaf = (FIVE[charge] << leaf_span)-1
                    if leaf >= 7:
                        check('chain leaf charge', 2*((leaf << span)-1)-1, charge)

    for (_, one), (_, two) in combinations(neutral, 2):
        for charge in CHARGES.get(pow(one*two, -1, ODD_ORDER), ()):
            if charge % 2 == 0:
                check('fork root charge', 2*FIVE[charge]*one*two-1, charge)

    for neutral_span, neutral_leaf in neutral:
        requirement = (1+pow(neutral_leaf, -1, ODD_ORDER)) % ODD_ORDER
        for leaf_span in range(1, SPAN-neutral_span):
            for charge in CHARGES.get(requirement*INVERSE_TWO[leaf_span] % ODD_ORDER, ()):
                if charge > 0 and (leaf_span+charge) % 2:
                    leaf = (FIVE[charge] << leaf_span)-1
                    if leaf >= 7:
                        check('fork leaf charge', 2*leaf*neutral_leaf-1, charge)
    print('Coprimality checks by shape', checked)


if __name__ == '__main__':
    main()
