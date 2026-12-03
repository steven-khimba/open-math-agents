"""Verify explicit inherited obstructions for prime divisors of odd a."""

from functools import cache
from math import gcd, isqrt, prod

RECORDS = {7: ('prime-full', 43),
 13: ('prime-full', 2731),
 19: ('prime-full', 174763),
 31: ('prime-full', 715827883),
 37: ('negative-child', 25781083, 920753),
 43: ('prime-full', 2932031007403),
 61: ('prime-full', 768614336404564651),
 67: ('negative-child', 7327657, 281833, 41),
 73: ('negative-child', 1753, 877, 439, 11),
 79: ('prime-full', 201487636602438195784363),
 97: ('negative', 971),
 103: ('negative', 415141630193),
 109: ('squared', 104124649, 97, 7),
 127: ('prime-full', 56713727820156410577229101238628035243),
 139: ('negative-child', 4506937, 17),
 151: ('negative-child', 18717738334417, 2351),
 157: ('negative-child', 15073, 7537, 3769, 29),
 163: ('negative-child', 11281292593, 11),
 181: ('negative', 1811),
 193: ('negative', 6563),
 199: ('prime-full',
       267823007376498379256993682056860433753700498963798805883563),
 211: ('negative', 4643),
 223: ('negative', 219256122131),
 229: ('negative', 18754643),
 241: ('negative', 2411),
 271: ('negative-child', 1627, 11),
 277: ('negative-child', 25792643401363, 113),
 283: ('negative-child', 1699, 17),
 307: ('negative', 1249678499),
 313: ('prime-full',
       5562466239377370006237035693149875298444543026970449921737087520370363869220418099018130434731),
 331: ('negative', 5297),
 337: ('negative', 21569),
 349: ('negative', 131282633),
 367: ('negative-child', 2203, 29),
 373: ('negative-child', 60427, 15107),
 379: ('negative-child', 15012732261073, 47),
 397: ('negative', 13499),
 409: ('negative', 176596029450915408652219208387),
 421: ('negative', 4211),
 433: ('negative-child', 2837017, 71),
 439: ('negative-child', 3740281, 20551, 367, 23),
 457: ('negative-child',
       6885357560205319573060633896800918448254904729193,
       1451),
 463: ('core', 2356759188941953, 1178379594470977, 157),
 487: ('negative', 227020551154913939039124941009),
 499: ('negative', 163673),
 523: ('negative-child', 36667531, 11),
 541: ('negative', 86561),
 547: ('negative-child', 1533926272849, 150517, 17),
 571: ('negative', 9137),
 577: ('negative', 75011),
 601: ('negative', 9293424294571360217),
 607: ('negative', 115331)}

POCKLINGTON = {11281292593: {2: 4, 3: 1, 163: 1, 1441883: 1},
 45957593887: {2: 1, 3: 1, 127: 1, 4903: 1},
 53870029021: {2: 2, 3: 3, 5: 1, 99759313: 1},
 1533926272849: {2: 4, 3: 1, 547: 1, 58421933: 1},
 2932031007403: {2: 1, 3: 1, 7: 2, 43: 1, 127: 1, 337: 1},
 15012732261073: {2: 4, 3: 1, 7: 1, 13: 1, 379: 1, 9068551: 1},
 18717738334417: {2: 4, 3: 2, 11: 1, 19: 1, 23: 1, 131: 1},
 25644337388947: {2: 1, 3: 2, 31: 1, 45957593887: 1},
 25792643401363: {2: 1, 3: 2, 67: 1, 277: 1, 4703: 1},
 1178379594470977: {2: 6, 3: 1, 61: 1, 463: 1, 2939: 1},
 2356759188941953: {2: 7, 3: 1, 61: 1, 463: 1, 2939: 1},
 768614336404564651: {2: 1,
                      3: 1,
                      5: 2,
                      7: 1,
                      11: 1,
                      13: 1,
                      31: 1,
                      41: 1,
                      61: 1},
 6224050496636423881: {2: 3, 3: 1, 5: 1, 11: 1, 13: 1, 6733: 1, 53870029021: 1},
 86937537337017568769809: {2: 4, 3: 2, 97: 1, 6224050496636423881: 1},
 201487636602438195784363: {2: 1,
                            3: 1,
                            7: 1,
                            79: 1,
                            2731: 1,
                            8191: 1,
                            121369: 1},
 8159927869564849092796028544559: {2: 1,
                                   3: 1,
                                   13: 1,
                                   1203329: 1,
                                   86937537337017568769809: 1},
 56713727820156410577229101238628035243: {2: 1,
                                          3: 2,
                                          7: 2,
                                          19: 1,
                                          43: 1,
                                          73: 1,
                                          127: 1,
                                          337: 1,
                                          5419: 1,
                                          92737: 1},
 6885357560205319573060633896800918448254904729193: {2: 3,
                                                     3: 2,
                                                     457: 1,
                                                     25644337388947: 1,
                                                     8159927869564849092796028544559: 1},
 267823007376498379256993682056860433753700498963798805883563: {2: 1,
                                                                3: 2,
                                                                7: 1,
                                                                19: 1,
                                                                23: 1,
                                                                67: 1,
                                                                73: 1,
                                                                89: 1,
                                                                199: 1,
                                                                683: 1,
                                                                5347: 1,
                                                                20857: 1,
                                                                153649: 1,
                                                                599479: 1},
 5562466239377370006237035693149875298444543026970449921737087520370363869220418099018130434731: {2: 1,
                                                                                                  3: 1,
                                                                                                  5: 1,
                                                                                                  7: 1,
                                                                                                  13: 2,
                                                                                                  17: 1,
                                                                                                  53: 1,
                                                                                                  79: 1,
                                                                                                  157: 1,
                                                                                                  241: 1,
                                                                                                  313: 1,
                                                                                                  1249: 1,
                                                                                                  1613: 1,
                                                                                                  2731: 1,
                                                                                                  3121: 1,
                                                                                                  8191: 1,
                                                                                                  21841: 1,
                                                                                                  121369: 1,
                                                                                                  858001: 1}}


@cache
def prime(n):
    if n < 10**9:
        return n > 1 and all(n % d for d in range(2, isqrt(n) + 1))
    factors = POCKLINGTON[n]
    divisor = prod(r**k for r, k in factors.items())
    assert (n - 1) % divisor == 0 and divisor * divisor > n
    for r in factors:
        assert prime(r)
        assert any(
            pow(base, n - 1, n) == 1
            and gcd(pow(base, (n - 1) // r, n) - 1, n) == 1
            for base in range(2, 100)
        )
    return True


assert set(RECORDS) == {ell for ell in range(7, 613, 6) if prime(ell)}
assert prime(313) and pow(5, 4, 313) == 312
assert prime(157) and (313 + 1) % 157 == 0
for ell, (kind, *path) in RECORDS.items():
    first, last = path[0], path[-1]
    assert pow(2, ell, first) == first - 1
    if kind == 'prime-full':
        assert len(path) == 1 and 3 * first == 2**ell + 1 and prime(first)
        assert (((1 << (ell - 2)) + 1) // 3) % 3 == 2
    elif kind == 'negative':
        assert len(path) == 1 and last % 6 == 5 and last % 5
    else:
        assert len(path) >= 2
        assert all(prime(p) and p not in (3, 5) for p in path[:-1])
        assert all((p + 1) % r == 0 for p, r in zip(path, path[1:]))
        if kind == 'negative-child':
            assert last % 6 == 5 and last % 5
        elif kind == 'squared':
            assert prime(last) and last != 5 and (path[-2] + 1) % last**2 == 0
        else:
            assert kind == 'core' and last == 157
assert prime(613)
print(len(RECORDS), 'prime indices excluded; next possible index 613')
