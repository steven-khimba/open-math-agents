from functools import cache
from math import gcd, isqrt, prod


PRIME_FACTORIZATIONS = {
    67_280_421_310_721: {2: 8, 5: 1, 47: 1, 373: 1, 2_998_279: 1},
    59_649_589_127_497_217: {2: 9, 116_503_103_764_643: 1},
    116_503_103_764_643: {2: 1, 7: 1, 449: 1, 18_533_742_247: 1},
    13_562_889_751_591: {2: 1, 3: 1, 5: 1, 503: 1, 57_457: 1, 15_643: 1},
    1_238_926_361_552_897: {2: 11, 157: 1, 3_853_149_761: 1},
    206_487_726_925_483: {2: 1, 3: 2, 18_773: 1, 611_065_913: 1},
}
PATHS = {
    2: ((17, 3), (17, 3)),
    3: ((257, 3), (257, 43, 11, 3)),
    4: ((65537, 3), (65537, 3)),
    5: ((641, 3), (641, 107, 3)),
    6: ((67_280_421_310_721, 3), (67_280_421_310_721, 3)),
    7: ((59_649_589_127_497_217, 3),
        (59_649_589_127_497_217, 13_562_889_751_591, 37_967, 3)),
    8: ((1_238_926_361_552_897, 3),
        (1_238_926_361_552_897, 206_487_726_925_483, 11_621, 3)),
    9: ((2_424_833, 3), (2_424_833, 107, 3)),
    10: ((45_592_577, 3), (45_592_577, 23, 3)),
    11: ((974_849, 3), (974_849, 67, 17, 3)),
    12: ((114_689, 3), (114_689, 3823, 239, 3)),
    18: ((13_631_489, 3), (13_631_489, 16_829, 3)),
    23: ((167_772_161, 3), (167_772_161, 27_962_027, 3)),
}


@cache
def prime(p):
    if p not in PRIME_FACTORIZATIONS:
        assert p < 20_000_000_000
        return p > 1 and all(p % divisor for divisor in range(2, isqrt(p)+1))
    decomposition = PRIME_FACTORIZATIONS[p]
    assert prod(q**j for q, j in decomposition.items()) == p-1
    assert all(prime(q) for q in decomposition)
    for q in decomposition:
        assert any(
            pow(base, p-1, p) == 1
            and gcd(pow(base, (p-1)//q, p)-1, p) == 1
            for base in range(2, 101)
        )
    return True


if __name__ == "__main__":
    for height, (first, second) in PATHS.items():
        for path in (first, second):
            assert all(p != 5 and prime(p) for p in path)
            assert pow(2, 2**height, path[0]) == path[0]-1
            assert all((p+1) % child == 0 for p, child in zip(path, path[1:]))
        assert first[-1] == second[-1] == 3
        if first == second:
            assert (first[-2]+1) % 9 == 0
        else:
            assert first[-2] != second[-2]
    print("q5 inherited Fermat seed excludes heights", sorted(PATHS))
