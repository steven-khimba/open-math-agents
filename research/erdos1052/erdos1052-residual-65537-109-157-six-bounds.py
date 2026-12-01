"""Bound the six-future-component case of the 65537, 109, 157 branch."""

from fractions import Fraction
from math import ceil, floor, gcd, prod
from pathlib import Path
from runpy import run_path


PREFIX = (3, 5, 7, 13, 109, 157)
TRANSFER = 65537
LARGE_79_FACTOR = 1_126_264_880_017_822_513_862_177


def abundance(value):
    return Fraction(value + 1, value)


def verify_large_79_factor(factor):
    certified = set()
    for value, witness, factors in (
        (1_107_768_827_257_283, 2, ((2, 1), (31, 1), (203431, 1), (87829481, 1))),
        (LARGE_79_FACTOR, 3, ((2, 5), (31771771, 1), (1_107_768_827_257_283, 1))),
    ):
        assert prod(p**e for p, e in factors) == value - 1
        assert pow(witness, value - 1, value) == 1
        for p, _ in factors:
            assert p in certified or factor(p) == {p: 1}
            assert gcd(pow(witness, (value - 1) // p, value) - 1, value) == 1
        certified.add(value)
    return certified


def verify():
    if not __debug__:
        raise RuntimeError('Run the verifier without Python optimization.')
    directory = Path(__file__).parent
    binary = run_path(str(directory / 'erdos1052-small-binary-transfer.py'))
    caps = run_path(str(directory / 'erdos1052-residual-65537-109-caps.py'))
    fermat = run_path(str(directory / 'erdos1052-residual-65537-prefix.py'))
    factor, twos = binary['factor_counts'], binary['twos']
    phase_at = caps['transfer_phase']
    q = TRANSFER

    assert all(factor(value) == {value: 1} for value in PREFIX)
    supplied = {q: 1}
    for value in PREFIX:
        for p, exponent in factor(value + 1).items():
            if p != 2:
                supplied[p] = supplied.get(p, 0) + exponent
    assert all(supplied.get(p, 0) <= 1 for p in PREFIX)
    assert all(supplied[p] == 1 for p in (3, 5, 7))
    assert supplied.keys() - set(PREFIX) == {q, 11, 79}
    assert 17 - sum(twos(value + 1) for value in PREFIX) == 8
    target = Fraction(1 << 17, q) / prod(map(abundance, PREFIX))
    low = ceil(1 / (target - 1))
    assert low == 138569 > max(supplied.keys() | set(PREFIX))

    # The low bound makes the three compulsory components repeat. Saturation
    # at 3 and 5 makes all their exponents even, and makes the q exponent a
    # multiple of four. Their cost is one each. Of the three optional bases,
    # at least one has cost greater than one and hence base 3 modulo 4. It
    # cannot receive from an even exponent. Only two optional bases can
    # receive from the three compulsory repeats.
    known = supplied.keys() | set(PREFIX)
    assert (q % 3, q % 5, q**2 % 5, 11 % 3, 79 % 5) == (2, 2, 4, 2, 4)
    assert 11**4 < low and 79**2 < low
    assert all(phase_at(p) in (None, 0, 1) for p in known - {q})

    # Check every lower even exponent. Two distinct outside factors which
    # cannot receive the q cyclotomic factor would consume both slots.
    certified = verify_large_79_factor(factor)
    large = fermat['verify_phase_two_factor'](factor)
    witnesses_11 = {
        6: (61, 1117), 10: (61, 212601841), 12: (7321, 10657), 14: (29, 61),
        16: (51329, 447600088289), 18: (61, 1117), 20: (41, 7321),
        22: (61, 251857), 24: (97, 241),
    }
    witnesses_79 = {
        4: (41, 433), 6: (3121, 3169), 8: (97, 6481), 10: (1601, 3121),
        12: (41, 433), 14: (29, 3121), 16: (1021793, LARGE_79_FACTOR),
        18: (37, 1621), 20: (41, 433), 22: (89, 3121), 24: (97, 6481),
    }
    assert witnesses_11.keys() == set(range(6, 26, 2)) - {8}
    assert witnesses_79.keys() == set(range(4, 26, 2))
    for p, rows in ((11, witnesses_11), (79, witnesses_79)):
        for exponent, witnesses in rows.items():
            assert len(set(witnesses)) == 2 and not set(witnesses) & known
            for r in witnesses:
                assert r in certified or factor(r) == {r: 1}
                assert (p**exponent + 1) % r == 0 and phase_at(r) is None

    # Outside phase two both factors of 11^8+1 below are incompatible
    # with the transfer. At phase two the transfer needs both 17 and
    # the large prime, so the extra factor 6304673 still excludes 11^8.
    assert q**4 + 1 == 2 * 17 * large
    assert not {17, large, 6304673} & known
    assert factor(17) == {17: 1} and factor(6304673) == {6304673: 1}
    assert (11**8 + 1) % (17 * 6304673) == 0
    assert phase_at(17) == 2 and phase_at(6304673) is None

    # Phases three, four and six each require at least three new recipients.
    for phase, extras in ((3, (257, 311537, 70569649)), (6, (641, 2689, 21377))):
        assert len(set(extras)) == 3 and not set(extras) & known
        assert all(factor(r) == {r: 1} and pow(q, 1 << phase, r) == r - 1 for r in extras)
    extras = (4365089, 58689313)
    assert all(factor(r) == {r: 1} and r not in known for r in extras)
    quotient, remainder = divmod(q**16 + 1, 2 * prod(extras))
    assert not remainder and quotient > 1 and gcd(quotient, 2 * prod(extras) * prod(known)) == 1

    # At phase two the last optional atom must supply all three units of
    # the remaining cost. The other five components have unit cost.
    assert (17 % 3, 17 % 5, large % 3, large % 5) == (2, 2, 2, 3)
    assert 17**4 < low
    other_bound = prod(map(abundance, (q**4, 11**26, 79**26, 17**8, large**4)))
    assert target > other_bound
    high = floor(1 / (target / other_bound - 1))
    assert high == 138571
    assert all(twos(w + 1) != 3 for w in range(low, high + 1))
    print(f'{PREFIX}: six further components force e11, e79 >= 26 and q phase >= 5, excluding phase 6.')


if __name__ == '__main__':
    verify()
