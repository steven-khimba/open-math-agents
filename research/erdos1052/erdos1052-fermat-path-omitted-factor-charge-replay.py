#!/usr/bin/env python3
"""Replay omitted-factor charges on the explicit Fermat paths."""

from sympy import factorint, isprime, n_order


R = 58_652_428_033
T = 14_643_556_198_657
BLOCK_OUTPUT = 7_047

CASES = (
    (257, 9_775_404_672, (14_081, 19_978_241, 25_724_161, 65_410_049), 27),
    (65_537, 14_663_107_008, (641, 2_689, 21_377, 11_582_209), 12),
)
BLOCK_BASES = {3, 5, 29, 271, 16_493, 17, 2_749, 11, 521, 225_503}
BRANCH_ENDPOINT_BASES = {53, 83, 2719, 19}


def valuation_of_plus(base: int, exponent: int, prime: int) -> int:
    value = 0
    modulus = prime
    while (pow(base, exponent, modulus) + 1) % modulus == 0:
        value += 1
        modulus *= prime
    return value


assert all(isprime(x) for x in (257, 65_537, R, T, 211, 1321, 2719, 9661))
assert n_order(257, T) == 2 * CASES[0][1]
assert valuation_of_plus(257, CASES[0][1], T) == 1
assert T != R

assert factorint(T + 1) == {2: 1, 211: 1, 1321: 1, 2719: 1, 9661: 1}
chains = (
    (211, 53),
    (1321, 661, 331, 83),
    (2719,),
    (9661, 4831, 151, 19),
)
for chain in chains:
    assert all(isprime(x) for x in chain)
    for parent, child in zip(chain, chain[1:]):
        factors = factorint(parent + 1)
        assert factors == {2: factors[2], child: 1}

assert factorint(53 + 1) == {2: 1, 3: 3}
assert factorint(83 + 1) == {2: 2, 3: 1, 7: 1}
assert factorint(2719 + 1) == {2: 5, 5: 1, 17: 1}
assert factorint(19 + 1) == {2: 2, 5: 1}
branch_output_floor = 53 * 83 * 2719 * 19
assert branch_output_floor == 227_256_739 < T

expected_successors = {
    14_081: {2: 1, 3: 1, 2347: 1},
    19_978_241: {2: 1, 3: 1, 3_329_707: 1},
    25_724_161: {2: 1, 17: 1, 756_593: 1},
    65_410_049: {2: 1, 3: 1, 5: 2, 17: 1, 113: 1, 227: 1},
    641: {2: 1, 3: 1, 107: 1},
    2_689: {2: 1, 5: 1, 269: 1},
    21_377: {2: 1, 3: 1, 7: 1, 509: 1},
    11_582_209: {2: 1, 5: 1, 19: 1, 47: 1, 1297: 1},
}

# More direct factors give a uniform repeated-output floor whether their own
# row is repeated or simple.  In a simple branch, the listed endpoint factors
# are forced repeated by a saturated-column collision.  Repeated endpoints
# are counted with their incoming multiplicity, so the shared endpoint 41 in
# two 257 branches causes no loss in the product.
conditional_branches = {
    257: (
        (7_681, {2: 1, 23: 1, 167: 1}, ((23, {2: 3, 3: 1}), (167, {2: 3, 3: 1, 7: 1})), 23 * 167),
        (23_041, {2: 1, 41: 1, 281: 1}, ((41, {2: 1, 3: 1, 7: 1}), (281, {2: 1, 3: 1, 47: 1})), 41 * 281),
        (24_882_848_257, {2: 1, 41: 1, 303_449_369: 1}, ((41, {2: 1, 3: 1, 7: 1}), (303_449_369, {2: 1, 3: 1, 5: 1, 7: 1, 409: 1, 3533: 1})), 41 * 303_449_369),
    ),
    65_537: (
        (291_457, {2: 1, 61: 1, 2389: 1}, ((2389, {2: 1, 5: 1, 239: 1}),), 2389),
        (6_700_417, {2: 1, 3_350_209: 1}, ((3_350_209, {2: 1, 5: 1, 335_021: 1}),), 3_350_209),
        (9_775_404_673, {2: 1, 7: 1, 1279: 1, 545_929: 1}, ((1279, {2: 8, 5: 1}),), 1279),
        (1_182_823_965_313, {2: 1, 73: 1, 17_321: 1, 467_729: 1}, ((17_321, {2: 1, 3: 1, 2887: 1}), (467_729, {2: 1, 3: 2, 5: 1, 5197: 1})), 17_321 * 467_729),
    ),
}

all_forced = {q for _, _, forced, _ in CASES for q in forced}
all_parents = [row[0] for branches in conditional_branches.values() for row in branches]
all_endpoints = [
    endpoint
    for branches in conditional_branches.values()
    for _, _, endpoints, _ in branches
    for endpoint, _ in endpoints
]
assert len(all_parents) == len(set(all_parents))
assert set(all_parents).isdisjoint(
    all_forced | BLOCK_BASES | BRANCH_ENDPOINT_BASES | {R, T, 257, 65_537}
)
assert set(all_endpoints).isdisjoint(
    all_forced | set(all_parents) | BLOCK_BASES | BRANCH_ENDPOINT_BASES | {R, T, 257, 65_537}
)
assert all_endpoints.count(41) == 2
assert all(all_endpoints.count(q) == 1 for q in set(all_endpoints) - {41})
# The two simple parents sharing endpoint 41 each supply one copy, so the
# combined repeated boundary output contains 41^2 rather than only 41.
assert sum(factorint(q + 1).get(41, 0) for q in (23_041, 24_882_848_257)) == 2

for source, exponent, forced_repeated, minimum_d in CASES:
    assert all(isprime(q) for q in forced_repeated)
    assert len(set(forced_repeated)) == len(forced_repeated)
    assert set(forced_repeated).isdisjoint(BLOCK_BASES | BRANCH_ENDPOINT_BASES)
    for q in forced_repeated:
        assert valuation_of_plus(source, exponent, q) >= 1
        assert factorint(q + 1) == expected_successors[q]
        assert any(p in (3, 5, 17) for p in expected_successors[q])

    extra_output = 1
    for q in forced_repeated:
        extra_output *= q
    if source == 257:
        extra_output *= branch_output_floor
    for parent, parent_factors, endpoints, floor in conditional_branches[source]:
        assert isprime(parent)
        assert valuation_of_plus(source, exponent, parent) >= 1
        assert factorint(parent + 1) == parent_factors
        assert parent >= floor
        for endpoint, endpoint_factors in endpoints:
            assert isprime(endpoint)
            assert factorint(endpoint + 1) == endpoint_factors
            assert any(p in (3, 5, 17) for p in endpoint_factors)
        extra_output *= floor
    output_floor = BLOCK_OUTPUT * extra_output

    assert 3 * (minimum_d - 1) * source ** (minimum_d - 1) < exponent * output_floor
    assert exponent * output_floor < 3 * minimum_d * source**minimum_d

print("omitted-factor charge replay passed: d_257 >= 27, d_65537 >= 12")
