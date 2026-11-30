"""Exclude small prime divisors of the odd exponent part at bases 5 and 11."""

import importlib.util
from math import gcd
from pathlib import Path


# For base 5 these divide 5**d+1. For base 11 they divide 11**(2*d)+1.
BLOCKS = {
    5: {7: 29, 19: 761, 31: 21207101, 37: 29010221, 61: 9029,
        73: 63554310563, 79: 18251687, 97: 261707},
    11: {7: 29, 17: 137, 29: 32637413, 31: 4311672901046383796549,
         37: 149, 41: 2789, 43: 173, 47: 6678701, 53: 410982353,
         59: 1291321673, 67: 47271776033, 73: 293, 79: 2325820989287069,
         83: 4331273},
}
PATHS = {
    5: {13: ((5227,), 1307), 67: ((11293772630057337854244300009061892827351888021, 7717), 17)},
    11: {5: ((212601841,), 29), 11: ((251857, 125929), 5),
         13: ((9768997162071483134919121,), 929), 19: ((1990415149,), 5),
         23: ((201757,), 281), 71: ((192553, 2239), 5)},
}
# Empty path means the repeated component supplies the factor directly.
DUPLICATES = {
    5: {43: ((1549,), (9547,), 31)},
    11: {3: ((), (1117,), 13), 89: ((61,), (46993, 23497), 31)},
}
LUCAS = {
    9768997162071483134919121:
        (47, {2: 4, 3: 2, 5: 1, 7: 1, 11: 2, 13: 1, 19: 1, 37: 1, 1117: 1,
              7321: 1, 10657: 1, 20113: 1}),
    11293772630057337854244300009061892827351888021:
        (2, {2: 2, 3: 1, 5: 1, 7: 1, 23: 1, 31: 1, 67: 1, 199: 1, 5281: 1,
             12207031: 1, 595123: 1, 190771747: 1, 386478495679: 1}),
    386478495679: (3, {2: 1, 3: 1, 11: 1, 5855734783: 1}),
}


def verify():
    path = Path(__file__).with_name("erdos1052-sole-repeat-list.py")
    spec = importlib.util.spec_from_file_location("sole_list", path)
    sole = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(sole)

    seed = sole.load_helper("three-v11-seed")
    seed.LUCAS.update(LUCAS)
    pure = sole.load_helper("large-repeat-pure-forest")
    fifth = sole.load_helper("fifth-core")
    pure.CUTOFF = sole.CUTOFF
    least = pure.least_factors()
    primes = tuple(p for p in range(3, sole.CUTOFF + 1, 2) if least[p] == p)
    fermat = {5: 1, 17: 2, 257: 3, 641: 5}
    modes = set()
    sole.initial_states(11, pure, sole.tail_helpers(11, fifth)[0], fermat, primes, modes=modes)
    assert modes == {(5, 1)}

    def verify_path(r, power, chain):
        assert all(q != r and seed.certified_prime(q) for q in chain)
        assert pow(r, power, chain[0]) == chain[0] - 1
        assert all((p + 1) % q == 0 for p, q in zip(chain, chain[1:]))

    for r, stride, first in ((5, 1, 103), (11, 2, 97)):
        excluded = set(BLOCKS[r]) | set(PATHS[r]) | set(DUPLICATES[r])
        for d, block in BLOCKS[r].items():
            assert block % 2 == 1 and block % 3 == 2
            assert pow(r, stride * d, block) == block - 1
        for d, (chain, block) in PATHS[r].items():
            verify_path(r, stride * d, chain)
            assert block % 2 == 1 and block % 3 == 2 and gcd(r, block) == 1
            assert (chain[-1] + 1) % block == 0
        for d, (left, right, q) in DUPLICATES[r].items():
            assert seed.certified_prime(q) and q != r
            assert (left[-1:] != right[-1:])
            for chain in (left, right):
                if chain:
                    verify_path(r, stride * d, chain)
                    assert (chain[-1] + 1) % q == 0
                else:
                    assert pow(r, stride * d, q) == q - 1

        if r == 11:
            assert seed.certified_prime(61) and pow(11, 122, 61**2) == 61**2 - 1
            excluded.add(61)
            # Independently exclude e=2 in the dyadic range under consideration.
            core = fifth.sole_core
            closure = core.forced_closure(11, 2)
            assert closure is not None
            core.exclude_large_a(11, 2, closure, minimum=14, max_horizon=10**18)

        remaining = next(d for d in primes if d not in excluded and (r == 11 or d % 3 == 1))
        assert remaining == first
        print(f"Base {r}, valuation {stride.bit_length()-1}: exponent at least {stride * first}.")


if __name__ == "__main__":
    verify()
