"""A row-count refinement of the 641-squared residual pure-gap bound."""

from fractions import Fraction
from math import prod
from pathlib import Path
from runpy import run_path


SEED = 641
UPPER = Fraction(32, 25)
TARGET = Fraction(2**19, SEED**2)
PREFIX_CAPS = (1_000_001, 1_142_858, 1_230_770, 1_270_472, 1_271_754, 1_272_519,
               1_272_679, 1_272_835, 1_272_912, 1_272_922, 1_272_924) + (1_272_926,) * 8
RECEIVER_CUTOFFS = (738, 1240, 1623, 1917, 2112, 2300, 2195, 1830, 1501,
                    1202, 924, 695, 468, 244, 59, 22, 13, 9)


def finite_gap(width, lower, next_vertices):
    stack = [(3, Fraction(1), (), 0)]
    states = 0
    while stack:
        last, abundance, roots, count = stack.pop()
        states += 1
        assert abundance < lower, (width, abundance, roots)
        if count == width:
            continue
        # A first omitted row x and at most width-count such rows
        # contribute at most (1+1/x)**(width-count).
        count_horizon = int((width - count) * lower / (lower - abundance))
        pure_horizon = int(Fraction(2 * len(roots) + 8) / (1 - abundance / lower)) + 1
        horizon = min(count_horizon, pure_horizon)
        cutoff = max(last, int(abundance / (UPPER - abundance)))
        if horizon <= cutoff:
            continue
        for prime, children in next_vertices(roots, cutoff, horizon):
            weight = abundance * Fraction(prime + 1, prime)
            if weight < UPPER:
                remaining = tuple(p for p in roots if p not in children)
                stack.append((prime, weight, (*remaining, prime), count + 1))
    return states


def verify_many_repeats(factor):
    primes = tuple(p for p in range(3, 150, 2) if factor(p) == {p: 1})

    def repeat_upper(number, simple=None, no_square_at=None):
        floors = [p**2 for p in primes if p not in (simple, no_square_at)]
        if no_square_at is not None:
            floors.append(no_square_at ** (4 if no_square_at % 4 == 3 else 3))
        floors.sort()
        return (1 + Fraction(1, SEED**2)) * prod(1 + Fraction(1, x) for x in floors[:number])

    # No simple rows is impossible by abundance, regardless of the
    # count of additional repeated rows (at most eighteen).
    assert repeat_upper(18) < TARGET
    maximum = repeat_upper(17)
    assert 18 < maximum / (TARGET - maximum) < 20
    candidates = tuple(p for p in primes if p <= 19 and p % 4 == 1)
    assert candidates == (5, 13, 17)
    for simple in candidates:
        target = TARGET / (1 + Fraction(1, simple))
        if simple == 5:
            assert 3 in factor(simple + 1)
            assert target < 1 + Fraction(1, 3**2)
            assert repeat_upper(17, simple, 3) < target
        else:
            for base in (3, 5, 7):
                assert repeat_upper(17, simple, base) < target
            assert factor(3**2 + 1)[5] + factor(7**2 + 1)[5] > 2
    print('The downstream group cannot have seventeen or eighteen further repeated bases.')


def verify_sixteen_and_one(factor):
    primes = tuple(p for p in range(3, 150, 2) if factor(p) == {p: 1})

    def upper(simple, floors):
        powers = sorted(p ** floors.get(p, 2) for p in primes if p != simple)[:16]
        assert len(powers) == 16 and powers[-1] < 150**2
        return (1 + Fraction(1, SEED**2)) * prod(1 + Fraction(1, x) for x in powers)

    maximum = upper(None, {})
    assert 18 < maximum / (TARGET - maximum) < 20
    # With one simple row, sixteen other repeats and the seed repeat,
    # only one row can have dyadic cost two, and no row has higher cost.
    assert tuple(p for p in primes if 3 < p <= 19 and (p + 1) % 8) == (5, 11, 13, 17, 19)
    assert upper(19, {}) < TARGET / (1 + Fraction(1, 19))
    for simple in (13, 17):
        target = TARGET / (1 + Fraction(1, simple))
        assert all(upper(simple, {p: 3}) < target for p in (3, 5, 7))
        assert factor(3**2 + 1)[5] + factor(7**2 + 1)[5] > 2

    target_five = TARGET / (1 + Fraction(1, 5))
    assert factor(5 + 1)[3] == 1 and target_five < 1 + Fraction(1, 3**2)
    assert upper(5, {3: 4}) < target_five
    assert factor(3**3 + 1)[7] == 1 and factor(7**2 + 1)[5] > 1
    assert all(upper(5, {3: 3, 7: 4, p: 3}) < target_five for p in (13, 17))
    assert factor(13**2 + 1)[5] + factor(17**2 + 1)[5] > 1

    target_eleven = TARGET / (1 + Fraction(1, 11))
    assert all(upper(11, {p: 3}) < target_eleven for p in (3, 5))
    assert factor(3**2 + 1)[5] == 1 and factor(7**2 + 1)[5] == 2
    assert upper(11, {7: 4, 13: 3, 17: 3}) < target_eleven

    def restrictions(chosen):
        return {p: 4 if p % 4 == 3 else 3 for p in primes
                if p not in (3, chosen) and (p**2 + 1) % 5 == 0}

    assert upper(11, restrictions(17)) < target_eleven
    assert upper(11, restrictions(13) | {19: 4}) < target_eleven
    assert factor(13**2 + 1)[17] == 1 and factor(19**2 + 1)[181] == 1
    print('With sixteen further repeats and one simple row, it is 11 and 3,5,13,19 occur squared.')


def verify():
    if not __debug__:
        raise RuntimeError('Run the verifier without Python optimization.')
    directory = Path(__file__).parent
    pure = run_path(str(directory / 'erdos1052-pure-prime-layer-gap.py'))
    binary = run_path(str(directory / 'erdos1052-small-binary-transfer.py'))
    factor = binary['factor_counts']

    lowers = tuple(Fraction(value, 10**6) for value in PREFIX_CAPS)
    states = [finite_gap(width, lower, pure['next_vertices']) for width, lower in enumerate(lowers[:11])]
    assert states == [1, 2, 3, 4, 5, 6, 10, 14, 16, 17, 20]
    assert pure['verify_gap'](lowers[-1], UPPER, omit_three=True)[0] == 55

    # If all other repeated bases exceed a proposed cutoff, 3 is
    # absent. Thus every simple donor is 1 mod 3, and a donor to 641
    # is 2*641*j-1 with j = 2 mod 3.
    seed_donors = tuple(p for p in range(4 * SEED - 1, 248_708, 6 * SEED)
                        if factor(p) == {p: 1})
    assert seed_donors == (25639, 33331, 41023, 52561, 98713, 102559, 110251, 121789, 133327,
                           148711, 175633, 179479, 187171, 194863, 210247, 233323, 244861, 248707)
    seed_losses = tuple(prod(Fraction(p + 1, p - 1) for p in seed_donors[:count])
                        for count in range(19))

    cases = 0
    for repeated, cutoff in enumerate(RECEIVER_CUTOFFS, 1):
        atom_loss = (1 + Fraction(1, SEED**2)) * (1 + Fraction(1, cutoff**2))**repeated
        increments = tuple(Fraction(cutoff * j, cutoff * j - 1) for j in range(1, 55, 3))
        for retained in range(19 - repeated):
            for donors_to_seed in range(19 - retained - repeated):
                other_donors = 18 - retained - repeated - donors_to_seed
                quotient, remainder = divmod(other_donors, repeated)
                other_loss = prod(increments[:quotient])**repeated * increments[quotient]**remainder
                deleted = atom_loss * seed_losses[donors_to_seed] * other_loss
                assert lowers[retained] <= TARGET / deleted < UPPER, (repeated, retained, donors_to_seed)
                cases += 1
        print(f'{repeated} additional repeats: one lies strictly below {cutoff:,}.')
    assert cases == 1140
    verify_many_repeats(factor)
    verify_sixteen_and_one(factor)


if __name__ == '__main__':
    verify()
