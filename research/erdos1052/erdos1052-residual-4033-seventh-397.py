"""Exact replay of the six-repeat exclusion after (121, 241, 397)."""

from fractions import Fraction
from math import lcm, prod
from pathlib import Path
from runpy import run_path


def abundance(power):
    return Fraction(power + 1, power)


def repeated_upper(minima):
    return prod(abundance(p**e) for p, e in minima.items())


def main():
    directory = Path(__file__).parent
    residual = run_path(str(directory / 'erdos1052-residual-4033.py'))
    binary = run_path(str(directory / 'erdos1052-small-binary-transfer.py'))
    pure = run_path(str(directory / 'erdos1052-pure-forest-gap.py'))
    gaps = run_path(str(directory / 'erdos1052-one-return-layer-gaps.py'))
    factor_counts = binary['factor_counts']
    forest_interval = residual['forest_interval']
    reserved = (3, 5, 7, 11, 13)
    modulus = prod(reserved)
    base_prefix = (241, 397)
    fixed_bases = (37, 61, 109, 199)
    target = residual['TARGET'] / Fraction(122, 121)

    def successor_allowed(w):
        return all((w + 1) % p for p in reserved)

    def allowed_simple(p):
        return p > 397 and p % 3 == 1 and successor_allowed(p) and pure['could_be_prime'](p)

    def check_forest(bases, minimum, cost, admissible=allowed_simple):
        return forest_interval(bases, minimum, target, cost, set(), admissible, simple_prefix=base_prefix)

    def forced_factor(base, valuation, p):
        assert factor_counts(p) == {p: 1}
        assert pow(base, 1 << valuation, p) == p - 1

    def forced_chain(base, valuation, *primes, final_factor):
        forced_factor(base, valuation, primes[0])
        for p, q in zip(primes, primes[1:]):
            assert factor_counts(q) == {q: 1}
            assert (p + 1) % q == 0
        assert factor_counts(final_factor) == {final_factor: 1}
        assert (primes[-1] + 1) % final_factor == 0


    # The binary component supplies one copy each of 37 and 109. The prefix
    # forces 11, 61 and 199 to be repeated, with the exponent at 11 saturated.
    assert 2**18 + 1 == 5 * 13 * 37 * 109
    assert 121 == 11**2 and factor_counts(122) == {2: 1, 61: 1}
    assert factor_counts(241) == {241: 1} and factor_counts(242) == {2: 1, 11: 2}
    assert factor_counts(397) == {397: 1} and factor_counts(398) == {2: 1, 199: 1}
    residual['verify_mandatory_exponents']()
    residual['verify_extra_successors'](factor_counts)
    assert 37 + 1 == 2 * 19
    assert 37**3 + 1 == 2 * 19 * 31 * 43
    assert factor_counts(61**2 + 1) == {2: 1, 1861: 1}
    assert (1861 + 1) % 7 == (61**3 + 1) % 7 == 0
    forced_factor(109, 2, 1721441)
    assert (1721441 + 1) % 3 == 0

    # Exactly six bases would leave a single variable extra base r. For r >= 5000,
    # delete its repeated component, all simple suppliers of r, and their simple
    # ancestors. The two fixed terminals do not supply r, so both remain.
    bound = 5000
    large_checked = 0
    for removed in range(5):
        loss = abundance(bound**2) * abundance(2 * bound - 1)**removed
        lower = target / (loss * repeated_upper({37: 16, 61: 4, 109: 32, 199: 2}))
        scanned, possible = check_forest(fixed_bases, lower, 6 - removed)
        large_checked += scanned
        assert not possible, removed

    # Coarse ranges for the remaining primes. The v2(e)=2 phase at 109 needs
    # both 41 and 1721441, and its v2(e)=3 phase needs both 17 and 97.
    candidate_minima = {}
    coarse_checked = 0
    for extra in gaps['primes_below'](bound):
        if extra <= 13 or extra in fixed_bases:
            continue
        minima = {
            37: 5 if extra == 19 else 8 if extra == 17 else 16,
            61: 2 if extra == 1861 else 4,
            109: 16 if extra == 1601 else 32,
            199: 2,
            extra: 2,
        }
        for p, e in minima.items():
            while not successor_allowed(pow(p, e, modulus)):
                e += 1
            minima[p] = e
        lower = target / repeated_upper(minima)
        scanned, possible = check_forest((*fixed_bases, extra), lower, 6)
        coarse_checked += scanned
        if possible:
            candidate_minima[extra] = minima
    assert len(candidate_minima) == 44
    assert not {619, 4951}.intersection(candidate_minima)
    assert (199 + 1) % 5 == 0
    forced_chain(199, 1, 19801, 9901, 4951, 619, final_factor=5)
    assert 9901 > bound

    # All 109 supply beyond its single binary copy must be simple. An admissible
    # 199 exponent is a multiple of four. The surviving extra bases that could
    # supply 109 in a residue class are ruled out by the indicated forced chains.
    period = lcm(*(p - 1 for p in (*reserved, 109)))
    for base, step in ((37, 1), (61, 1), (199, 4)):
        assert all(pow(base, e, 109) != 108 or not successor_allowed(pow(base, e, modulus))
                   for e in range(0, period, step))
    return_phases = {}
    for extra in candidate_minima:
        phases = tuple(e for e in range(period)
                       if pow(extra, e, 109) == 108 and successor_allowed(pow(extra, e, modulus)))
        if phases:
            return_phases[extra] = phases
    assert set(return_phases) == {331, 521, 701, 1459, 2089}
    assert all(e % 2 == 1 for e in return_phases[331])
    assert all(e % 4 == 2 for p in (521, 701, 1459, 2089) for e in return_phases[p])
    forced_factor(331, 0, 83)
    forced_chain(521, 1, 135721, final_factor=79)
    forced_factor(701, 1, 17)
    forced_chain(1459, 1, 1064341, final_factor=19)
    forced_chain(2089, 1, 3301, final_factor=13)
    assert all(p < 397 and p not in fixed_bases and p != 11 for p in (83, 79, 17, 19))
    assert 122 % 109 and 242 % 109 and 398 % 109

    # At most six simple vertices provide >=31 copies of 109. Some supplier is
    # at least H; deleting it and all simple ancestors keeps 241 and 397.
    horizon = 2 * 109**6 - 1
    after_deletion = {}
    deletion_checked = 0
    for extra, minima in candidate_minima.items():
        minima[199] = 4
        lower = target / repeated_upper(minima)
        for removed in range(1, 5):
            scanned, possible = check_forest((*fixed_bases, extra), lower / abundance(horizon)**removed, 6 - removed)
            deletion_checked += scanned
            if possible:
                after_deletion[extra] = minima
                break
    assert set(after_deletion) == {19, 29, 41, 59, 829, 877}

    # Raise the minima for the six extra bases surviving the first deletion.
    assert not any(successor_allowed(p) for p in (19, 29, 41, 59, 829))
    forced_factor(19, 1, 181)
    forced_factor(19, 2, 17)
    forced_chain(29, 1, 421, final_factor=211)
    forced_chain(29, 2, 353641, final_factor=151)
    forced_factor(41, 1, 29)
    forced_factor(41, 2, 137)
    forced_chain(59, 1, 1741, final_factor=13)
    forced_factor(59, 2, 17)
    forced_factor(829, 1, 17)
    forced_chain(877, 0, 439, final_factor=5)
    assert (877**2 + 1) % 5 == 0
    forced_chain(877, 2, 41912953, final_factor=229)
    assert all(p < 397 and p not in fixed_bases and p != 11 for p in (181, 17, 211, 151, 29, 137, 229))

    final_checked = 0
    for extra, minima in after_deletion.items():
        minima[extra] = 4 if extra == 829 else 8
        lower = target / repeated_upper(minima)
        for removed in range(1, 5):
            scanned, possible = check_forest((*fixed_bases, extra), lower / abundance(horizon)**removed, 6 - removed)
            final_checked += scanned
            assert possible == (extra == 877 and removed == 1), (extra, removed)

    # For the sole surviving branch, show every visible prime in the tuple is
    # necessary by repeating the search with it forbidden. Its cost exhausts the
    # visible budget, so there is exactly one omitted simple supplier.
    extra = 877
    visible = (*base_prefix, 1753, 23761, 1087873)
    minima = after_deletion[extra]
    assert sum(residual['twos'](p + 1) for p in visible) == 5
    lower = target / (repeated_upper(minima) * abundance(horizon))
    for prime in visible[len(base_prefix):]:
        scanned, possible = check_forest((*fixed_bases, extra), lower, 5,
                                         lambda p: p != prime and allowed_simple(p))
        final_checked += scanned
        assert not possible, prime

    # If e61 >= 5 the remaining abundance is too small. But e61=4 forces
    # a simple prime outside the visible tuple and smaller than the omitted one.
    minima[61] = 5
    assert prod(abundance(p) for p in visible) * abundance(horizon) * repeated_upper(minima) < target
    assert factor_counts(61**4 + 1) == {2: 1, 6922921: 1}
    assert max(visible) < 6922921 < horizon
    print('Prefix (121, 241, 397) requires at least seven repeated bases.')
    print(f'Checked {large_checked} large-base, {coarse_checked} coarse, {deletion_checked} deletion and '
          f'{final_checked} final forest states.')


if __name__ == "__main__":
    main()
