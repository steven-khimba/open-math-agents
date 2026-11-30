"""Certify inherited seed obstructions when the sole repeat is 3^11 and a=8m."""

import importlib.util
from functools import cache
from math import gcd, isqrt, prod
from pathlib import Path


def load_sole_core():
    path = Path(__file__).with_name("erdos1052-small-sole-core.py")
    spec = importlib.util.spec_from_file_location("single_core", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


SMALL_WITNESSES = {
    3: 97,
    5: 4278255361,
    7: 5153,
    11: 229153,
    19: 27361,
    23: 43717618369,
    25: 25601,
    29: 8353,
    31: 8929,
    37: 80513,
    43: 4129,
    47: 3308801,
    67: 4289,
    89: 290497,
    97: 782209,
    101: 203617,
    103: 19777,
    107: 1489441,
    113: 3617,
    115: 18401,
    131: 1211489,
    211: 94529,
    227: 50849,
    79: 286297736737,
}
THIRTEEN_CHAIN = (
    (78919881726271091143763623681, 8, 47),
    (39459940863135545571881811841, 7, 23),
    (19729970431567772785940905921, 6, 22),
    (9864985215783886392970452961, 5, 22),
)
# (d, forced path, already supplied prime).
COLLISIONS = (
    (41, (12239719573537,), 83),
    (59, (25342605037666235678081, 2964586199370767), 7),
    (61, (1035817877926014488587133818491976759389034764353,
          172636312987669081431188969748662793231505794059), 11),
    (71, (14254355329,), 17),
    (73, (32871186029052837857,), 7),
    (83, (3508428556083287152033, 12062621), 11),
    (109, (17547835073985096343806660481,), 11),
    (127, (131101681409,), 7),
    (137, (457024161409,), 43),
    (139, (934309676929,), 7),
    (151, (53058511043237064262021661839681, 609912029), 7),
    (157, (2024020769633129857, 167), 7),
    (163, (551211233,), 7),
    (167, (109857033950628973150800380121227622775122904993,), 7),
    (173, (166081,), 7),
    (179, (6925153,), 17),
    (181, (314001128134468111824455232504871308929,), 7),
    (191, (6113, 1019), 17),
    (193, (37057,), 7),
    (223, (784961, 43609), 7),
    (233, (7457,), 11),
    (239, (7649,), 17),
)
# Upstream #98913 supplies this chain. Its final successor contains 29 twice.
PATH_149 = (255373980342366346612993, 127686990171183173306497, 4911038083507045127173)
# Upstream #98911 supplies this chain. Its final successor contains 5 twice.
PATH_197 = (16655723119873239323195041, 29582957743223, 2972447, 10321, 397, 199)
STRIPPED_COLLISIONS = (
    (229, (43969,)),
    (317, (182593, 91297, 239)),
    (359, (11489,)),
    (373, (23873, 173, 29)),
    (457, (131617, 65809)),
    (587, (131489,)),
    (991, (348833, 1237, 619)),
)
ADAPTIVE_WITNESSES = {17: 383521, 53: 1697}
FORBIDDEN_ODD_DIVISORS = tuple(sorted(
    SMALL_WITNESSES.keys() | ADAPTIVE_WITNESSES.keys() | {13, 149, 197, 257} | {d for d, _, _ in COLLISIONS}
))

# (Lucas witness, factorisation of q-1).
LUCAS = {
    16655723119873239323195041:
        (21, {2: 5, 3: 1, 5: 1, 13: 1, 197: 1, 1879: 1, 19419649: 1, 371316733: 1}),
    29582957743223: (5, {2: 1, 13: 2, 15349: 1, 5702231: 1}),
    255373980342366346612993: (5, {2: 8, 3: 3, 73: 1, 149: 1, 193: 1, 17599749180031: 1}),
    127686990171183173306497: (5, {2: 7, 3: 3, 73: 1, 149: 1, 193: 1, 17599749180031: 1}),
    17599749180031: (3, {2: 1, 3: 2, 5: 1, 683: 1, 286314449: 1}),
    4911038083507045127173: (2, {2: 2, 3: 1, 37: 1, 11060896584475326863: 1}),
    11060896584475326863: (5, {2: 1, 7: 1, 13: 1, 42089: 1, 1443943953469: 1}),
    1443943953469: (2, {2: 2, 3: 3, 13369851421: 1}),
    53058511043237064262021661839681:
        (19, {2: 6, 3: 3, 5: 1, 7: 1, 151: 1, 677: 1, 1381: 1, 173624569: 1, 35790914947: 1}),
    2024020769633129857: (5, {2: 7, 3: 1, 83: 1, 157: 1, 907: 1, 20897: 1, 21341: 1}),
    109857033950628973150800380121227622775122904993:
        (5, {2: 5, 3: 1, 167: 1, 787: 1, 67878331813: 1, 128272710617725286334033004951: 1}),
    128272710617725286334033004951: (3, {2: 1, 3: 2, 5: 2, 157: 1, 1849934249: 1, 981444652784527: 1}),
    981444652784527: (5, {2: 1, 3: 1, 7: 1, 937: 1, 48989: 1, 509071: 1}),
    314001128134468111824455232504871308929:
        (3, {2: 7, 53: 1, 181: 1, 4637: 1, 20481089189573: 1, 2692629810207157: 1}),
    20481089189573: (2, {2: 2, 11: 1, 59: 1, 7889479657: 1}),
    2692629810207157: (2, {2: 2, 3: 1, 120047: 1, 1869149729: 1}),
    25342605037666235678081: (3, {2: 7, 5: 1, 59: 1, 69439: 1, 41771: 1, 231388057: 1}),
    2964586199370767: (10, {2: 1, 17: 1, 2683: 1, 126961: 1, 255973: 1}),
    1035817877926014488587133818491976759389034764353:
        (3, {2: 6, 23: 1, 29: 1, 61: 1, 40879: 1, 23913791599: 1, 406910649418155548474076559: 1}),
    406910649418155548474076559:
        (3, {2: 1, 3: 2, 19: 1, 30003977429: 1, 39654649898881: 1}),
    39654649898881: (11, {2: 7, 3: 1, 5: 1, 17: 1, 103: 1, 11795239: 1}),
    172636312987669081431188969748662793231505794059:
        (2, {2: 1, 571: 1, 151170151477818810360060393825449030850705599: 1}),
    151170151477818810360060393825449030850705599:
        (11, {2: 1, 7: 1, 11: 1, 981624360245576690649742817048370330199387: 1}),
    981624360245576690649742817048370330199387:
        (2, {2: 1, 3: 1, 103: 1, 1567: 1, 29039512946627: 1, 34905874893880942231853: 1}),
    29039512946627: (2, {2: 1, 7: 1, 13: 2, 7043: 1, 1742677: 1}),
    34905874893880942231853: (2, {2: 2, 11: 1, 13: 1, 22739: 1, 20327: 1, 132025508897: 1}),
    3508428556083287152033: (5, {2: 5, 3: 1, 71: 1, 83: 1, 151: 1, 2607359: 1, 15751691: 1}),
    32871186029052837857: (3, {2: 5, 13: 1, 73: 1, 163: 1, 209333: 1, 31722973: 1}),
    17547835073985096343806660481: (11, {2: 7, 3: 2, 5: 1, 109: 1, 881: 1, 2687: 1, 356299: 1, 33137243899: 1}),
}


@cache
def certified_prime(q):
    if q not in LUCAS:
        return q >= 2 and all(q % d for d in range(2, isqrt(q) + 1))
    witness, factors = LUCAS[q]
    return (
        all(p < q and certified_prime(p) for p in factors)
        and prod(p**e for p, e in factors.items()) == q - 1
        and pow(witness, q - 1, q) == 1
        and all(gcd(pow(witness, (q - 1) // p, q) - 1, q) == 1 for p in factors)
    )


def check_path(d, path):
    assert all(certified_prime(p) for p in path)
    assert pow(2, 8 * d, path[0]) == path[0] - 1
    assert all((p + 1) % q == 0 for p, q in zip(path, path[1:]))


def small_component_scores(sole_core, fixed, *, stripped, score_limit):
    forbidden = FORBIDDEN_ODD_DIVISORS
    if stripped:
        forbidden += tuple(d for d, _ in STRIPPED_COLLISIONS)
    prime_divisors = tuple(d for d in forbidden if certified_prime(d))
    primes, _, width = fixed
    scores = {}
    # A component of score W+2J has root q < 2**(W+2J).
    for q in range(33, 1 << score_limit, 32):
        odd_exponent = (q - 1) // ((q - 1) & -(q - 1))
        for d in prime_divisors:
            while odd_exponent % d == 0:
                odd_exponent //= d
        if q == 257 or pow(2, 8 * odd_exponent, q) != q - 1 or not certified_prime(q):
            continue
        closure = sole_core.forced_closure(3, 11, seed=257 * q)
        if closure is None:
            continue
        vertices, debt, cost = closure
        component = vertices - primes
        if stripped and 5 in component and 19 not in component:
            continue
        score = cost - width + 2 * (fixed[1] - debt)
        if score <= score_limit:
            scores[q] = score
    return scores


def verify():
    sole_core = load_sole_core()
    fixed = sole_core.forced_closure(3, 11, seed=257)
    assert fixed == ({7, 11, 17, 43, 67, 83, 257, 331, 661}, 6, 18)
    for d, q in SMALL_WITNESSES.items():
        assert certified_prime(q) and pow(2, 8 * d, q) == q - 1
        assert sole_core.forced_closure(3, 11, seed=257 * q) is None

    # Each q-1 has the same odd factors, with 3 occurring twice.
    odd_factors = (3, 5, 7, 13, 17, 97, 193, 241, 673, 65537, 22253377)
    assert all(certified_prime(p) for p in odd_factors)
    odd_part = 3 * prod(odd_factors)
    for q, twos, witness in THIRTEEN_CHAIN:
        assert q - 1 == (1 << twos) * odd_part
        assert pow(witness, q - 1, q) == 1
        assert all(
            gcd(pow(witness, (q - 1) // p, q) - 1, q) == 1
            for p in (2, *odd_factors)
        )

    chain = tuple(q for q, _, _ in THIRTEEN_CHAIN)
    assert pow(2, 8 * 13, chain[0]) == chain[0] - 1
    assert all((p + 1) % q == 0 for p, q in zip(chain, chain[1:]))
    assert (chain[-1] + 1) % 11 == 0 and 11 in fixed[0]
    for d, path, child in COLLISIONS:
        check_path(d, path)
        assert (path[-1] + 1) % child == 0 and child in fixed[0]

    check_path(149, PATH_149)
    assert (PATH_149[-1] + 1) % 29**2 == 0

    check_path(197, PATH_197)
    assert (PATH_197[-1] + 1) % 5**2 == 0
    assert pow(2, 8 * 257, 257**2) == 257**2 - 1

    for d, path in STRIPPED_COLLISIONS:
        check_path(d, path)
        assert (path[-1] + 1) % 5 == 0 and path[-1] != 19

    for d, q in ADAPTIVE_WITNESSES.items():
        assert certified_prime(q) and pow(2, 8 * d, q) == q - 1
        closure = sole_core.forced_closure(3, 11, seed=257 * q)
        assert closure is not None
        states, _ = sole_core.exclude_large_a(
            3, 11, closure, minimum=8 * d, max_horizon=14_000_000_000_000_000
        )
        assert states == {17: 67, 53: 51180}[d]

    assert fixed[2] > 8 + 1
    assert next(
        m for m in range(3, 201, 2)
        if all(m % d for d in FORBIDDEN_ODD_DIVISORS)
    ) == 199
    assert small_component_scores(sole_core, fixed, stripped=False, score_limit=15) == {11489: 15}
    assert small_component_scores(sole_core, fixed, stripped=True, score_limit=16) == {27617: 16}
    print("Every additional seed tree has score at least 15, or 16 when 19 is present.")
    print(f"Excluded odd-part divisors: {FORBIDDEN_ODD_DIVISORS}.")
    print("The exponent of 2 is at least 1,592 in this branch.")


if __name__ == "__main__":
    verify()
