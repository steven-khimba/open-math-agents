"""Exclude further exponent phases using mandatory factors of a sole repeated core."""

import importlib.util
from math import gcd, prod
from pathlib import Path


BLOCKS = {
    11: {4: 51329, 7: 111489577217, 8: 15190529,
         9: 1578535964835518545627495431146947018052208210150401,
         10: 42237203863381694192672035203997697},
    17: {7: 3329, 8: 416420137483480695801857},
    19: {8: 295667201, 9: 2191178753, 10: 3901455554561},
    23: {7: 179130288069377, 8: 60982384663752733499877167536356353,
         9: 19927944770561, 10: 333174736076801},
    41: {5: 31468795771145892353, 6: 93040814849, 8: 59393, 10: 133121},
    53: {4: 136593761, 5: 3283525959862263846587393, 6: 10775964591637121,
         8: 36353, 9: 25601},
    257: {5: 65537, 7: 19978241, 8: 25601, 9: 40961, 11: 114689,
          13: 124665857, 14: 163841, 15: 11272193},
}
# A chain of forced simple primes whose last successor contains a forbidden block.
PATHS = {
    11: {2: ((7321, 523), 131), 6: ((316955440822738177,), 251)},
    17: {3: ((184417,), 41)},
    19: {3: ((563377,), 101), 5: ((151681,), 149), 6: ((36097, 18049), 5)},
    23: {2: ((139921, 43), 11), 6: ((1260241990896941895937, 307), 11)},
    41: {4: ((31879515457326527173216321, 15939757728663263586608161, 17729415768919), 5),
         9: ((218416129,), 5)},
    53: {3: ((31129845205681, 157, 79), 5)},
    257: {12: ((319489,), 743)},
}
LUCAS = {
    316955440822738177: (5, {2: 8, 3: 2, 19: 1, 156901: 1, 46146251: 1}),
    1260241990896941895937: (5, {2: 8, 3: 1, 31: 1, 4013: 1, 811163: 1, 16261243: 1}),
    31879515457326527173216321:
        (26, {2: 6, 3: 1, 5: 1, 7: 1, 17: 1, 29: 2, 137: 1, 10313: 1, 234850742033: 1}),
    15939757728663263586608161:
        (26, {2: 5, 3: 1, 5: 1, 7: 1, 17: 1, 29: 2, 137: 1, 10313: 1, 234850742033: 1}),
    17729415768919: (7, {2: 1, 3: 1, 7: 1, 23: 1, 43: 1, 13337: 1, 32003: 1}),
    31129845205681: (19, {2: 4, 3: 3, 5: 1, 13: 1, 17: 1, 281: 1, 232073: 1}),
    234850742033: (3, {2: 4, 239: 1, 61414943: 1}),
}


def verify_binary_seed_restrictions(seed, factors):
    # These orders rule out the repeated base as a factor of the binary seed.
    for r, order in ((11, 10), (19, 18), (23, 11), (41, 20), (53, 52)):
        assert pow(2, order, r) == 1
        assert all(pow(2, order // p, r) != 1 for p in factors(order))
    assert (2**10 + 1) % 25 == 0
    assert seed.certified_prime(1613) and 1613 % 3 == 2 and (2**26 + 1) % 1613 == 0

    # For odd d, the low residues of the two split factors depend only on d mod 8.
    allowed = []
    for d in (1, 3, 5, 7):
        low = 2**d + 1
        step = 2**((d+1)//2)
        pieces = (low - step, low + step)
        assert sorted(p % 3 for p in pieces) == [1, 2]
        assert sum(p % 5 == 0 for p in pieces) == 1
        if any(p % 3 == 2 and p % 5 == 0 for p in pieces):
            allowed.append(d)
    assert allowed == [1, 3]


def verify_base257_seed(sole, seed, factors, roots):
    r = 257
    cutoff = sole.CUTOFF
    assert len(roots) == 13 and not any(5 in available for available in roots)
    assert all(q % 32 != 1 for available in roots for q in available)
    screen = sole.load_helper("three-v11-small-seed-roots")

    def obstructed(q):
        pending, supplied, visible = [q], {q}, set()
        while pending:
            p = pending.pop()
            if p <= cutoff:
                visible.add(p)
                continue
            if p % 3 == 2:
                return True
            for child, exponent in factors(p + 1).items():
                if child in (2, r):
                    continue
                if exponent > 1 or child in supplied:
                    return True
                supplied.add(child)
                pending.append(child)
        return not any(visible <= available for available in roots)

    forbidden = set()
    for d, q in seed.SMALL_WITNESSES.items():
        if d <= 300 and q <= 10**13:
            seed.check_path(d, (q,))
            if obstructed(q):
                forbidden.add(d)

    # These certificates give long paths without factoring their large successors.
    odd_factors = {3: 2, 5: 1, 7: 1, 13: 1, 17: 1, 97: 1, 193: 1, 241: 1,
                   673: 1, 65537: 1, 22253377: 1}
    for q, twos, witness in seed.THIRTEEN_CHAIN:
        seed.LUCAS[q] = witness, {2: twos, **odd_factors}
    chain = tuple(q for q, _, _ in seed.THIRTEEN_CHAIN)
    seed.check_path(13, chain)
    assert (chain[-1] + 1) % 11 == 0 and not any(11 in available for available in roots)
    forbidden.add(13)

    for d, path, child in seed.COLLISIONS:
        if r in path or child == r:
            continue
        front = next((q for q in path if q <= cutoff), child)
        if (not any(front in available for available in roots)
            or (path[-1] + 1) % child**2 == 0
            or any((q % 3 == 2 and q != 5) or (q > cutoff and (q + 1) % 5 == 0) for q in path)):
            seed.check_path(d, path)
            assert (path[-1] + 1) % child == 0
            forbidden.add(d)
    for d, path, p in ((149, seed.PATH_149, 29), (197, seed.PATH_197, 5)):
        seed.check_path(d, path)
        assert r not in path and (path[-1] + 1) % p**2 == 0
        forbidden.add(d)
    seed.check_path(199, (1835550529,))
    assert obstructed(1835550529)
    forbidden.add(199)

    for q in screen.prime_candidates(seed, 10_000_000):
        if q == r:
            continue
        odd_part = (q - 1) // ((q - 1) & -(q - 1))
        if pow(2, 8 * odd_part, q) != q - 1:
            continue
        prime_factors = factors(odd_part)
        d = screen.odd_order_divisor(q, odd_part, prime_factors)
        if not screen.has_excluded_divisor(d, prime_factors, forbidden) and obstructed(q):
            forbidden.add(d)
    assert len(forbidden) == 2351
    assert next(m for m in range(3, 242, 2) if all(m % d for d in forbidden)) == 241
    print(f"Base 257, {len(forbidden):,} seed divisors excluded and a is at least 1,928.")


def verify():
    path = Path(__file__).with_name("erdos1052-sole-repeat-list.py")
    spec = importlib.util.spec_from_file_location("sole_list", path)
    sole = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(sole)

    pure = sole.load_helper("large-repeat-pure-forest")
    fifth = sole.load_helper("fifth-core")
    seed = sole.load_helper("three-v11-seed")
    seed.LUCAS.update(LUCAS)
    pure.CUTOFF = sole.CUTOFF
    least = pure.least_factors()
    primes = tuple(p for p in range(3, sole.CUTOFF + 1, 2) if least[p] == p)
    fermat = {5: 1, 17: 2, 257: 3, 641: 5}

    excluded = {}
    for r, blocks in BLOCKS.items():
        terminal, _ = sole.tail_helpers(r, fifth)
        modes = set()
        sole.initial_states(r, pure, terminal, fermat, primes, modes=modes)
        if r == 17:
            assert modes == {(5, 1), (5, 2), (11, 2)}
        elif r == 257:
            assert modes == {(5, 3)}
        else:
            assert modes == {(5, 1)}

        possible_simple = prod(t for t, s in modes if fermat.get(t) != s)
        for v, d in blocks.items():
            assert d % 2 == 1 and d % 3 == 2 and gcd(d, possible_simple) == 1
            assert pow(r, 2**v, d) == d - 1
        for v, (chain, d) in PATHS[r].items():
            assert all(q != r and seed.certified_prime(q) for q in chain)
            assert pow(r, 2**v, chain[0]) == chain[0] - 1
            assert all((p + 1) % q == 0 for p, q in zip(chain, chain[1:]))
            assert (chain[-1] + 1) % d == 0 and d % 2 == 1 and d % 3 == 2
            assert gcd(d, r * possible_simple) == 1
        excluded[r] = set(sole.FORBIDDEN_PHASES[r]).union(blocks, PATHS[r])

    # If v_2(e) = 2 for base 17, two different simple successors supply 5.
    assert all(seed.certified_prime(q) for q in (41761, 19, 157, 79))
    assert pow(17, 4, 41761) == 41760 and (41761 + 1) % (19 * 157) == 0
    assert (157 + 1) % 79 == 0 and (19 + 1) % 5 == 0 and (79 + 1) % 5 == 0
    excluded[17].add(2)

    for r, values in excluded.items():
        print(f"Base {r}, excluded valuations of the repeated exponent: {sorted(values)}")
    assert excluded[11].issuperset(set(range(11)) - {1})
    assert excluded[17].issuperset(range(9))
    assert all(excluded[r].issuperset(range(11)) for r in (19, 23, 41))
    assert all(excluded[r].issuperset(range(10)) for r in (53, 257))
    verify_binary_seed_restrictions(seed, fifth.sole_core.factor_counts)
    print("For bases 11, 19, 23, 41 and 53 every divisor of a/2 is 1 or 3 modulo 8.")

    terminal, _ = sole.tail_helpers(257, fifth)
    modes = set()
    states = sole.initial_states(257, pure, terminal, fermat, primes, minimum_e=1024, modes=modes)
    assert modes == {(5, 3)}
    verify_base257_seed(sole, seed, fifth.sole_core.factor_counts, [set(s[2]) for s in states])


if __name__ == "__main__":
    verify()
