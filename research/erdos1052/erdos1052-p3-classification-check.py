"""Exact residue certificate for the p=3 simple-third-row return."""

from math import isqrt, lcm, lcm


MODULI = {
    5: (4, 4),
    17: (8, 16),
    41: (20, 8),
    193: (96, 16),
    257: (16, 256),
    12_289: (6_144, 512),
    65_537: (32, 65_536),
}
STAGE_ONE = (17, 41, 193, 257, 12_289)


def is_prime(n: int) -> bool:
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def prime_divisors(n: int) -> set[int]:
    result = set()
    d = 2
    while d * d <= n:
        if n % d == 0:
            result.add(d)
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        result.add(n)
    return result


def exact_order(a: int, p: int, order: int) -> bool:
    return ((p - 1) % order == 0 and pow(a, order, p) == 1
            and all(pow(a, order // ell, p) != 1 for ell in prime_divisors(order)))


def in_two_subgroup(y: int, modulus: int) -> bool:
    """Membership in <2> inside the cyclic group modulo `modulus`."""
    order_two = MODULI[modulus][0]
    y %= modulus
    return y != 0 and pow(y, order_two, modulus) == 1


def target(t: int, e: int, v: int, modulus: int) -> int:
    """3^(e-v) + (2^t+5)/3^v modulo a prime other than 3."""
    order_three = MODULI[modulus][1]
    quotient = ((pow(2, t, modulus) + 5)
                * pow(pow(3, v, modulus), -1, modulus)) % modulus
    return (pow(3, (e - v) % order_three, modulus) + quotient) % modulus


def exact_two_valuation_class(t: int) -> tuple[int, int]:
    """The unique e class modulo 2^(t-1) with v2(3^e+5)=t."""
    period = 1 << (t - 1)
    modulus = 1 << (t + 1)
    values = []
    for e in range(1, period, 2):
        residue = (pow(3, e, modulus) + 5) % modulus
        if residue and residue % (1 << t) == 0:
            values.append(e)
    assert len(values) == 1
    return values[0], period


def verify_orders() -> None:
    for modulus, (order_two, order_three) in MODULI.items():
        assert is_prime(modulus)
        assert exact_order(2, modulus, order_two)
        assert exact_order(3, modulus, order_three)


def verify_small_t() -> None:
    """Directly cover t=4,6,8,10, before the stable e residues apply."""
    for t in (4, 6, 8, 10):
        e0, period = exact_two_valuation_class(t)
        numerator = (1 << t) + 5
        v = 0
        while numerator % 3 == 0:
            v += 1
            numerator //= 3
        survivors = []
        for e in range(e0, 65_536, period):
            if all(in_two_subgroup(target(t, e, v, modulus), modulus)
                   for modulus in MODULI):
                survivors.append(e)
        assert not survivors, (t, survivors)


def verify_all_large_t() -> None:
    # ord_4096(3)=1024 and 3^267=-5 mod 4096. Thus t>=12 fixes
    # e=267 mod 512 (in fact mod 1024). The weaker modulus is enough
    # for the first five prime moduli.
    assert pow(3, 1 << 10, 1 << 12) == 1
    assert pow(3, 1 << 9, 1 << 12) != 1
    assert (pow(3, 267, 1 << 12) + 5) % (1 << 12) == 0

    # Likewise t>=18 fixes e modulo 65536. This is used only after the
    # first pass, whose least surviving t representative is 182.
    assert pow(3, 1 << 16, 1 << 18) == 1
    assert pow(3, 1 << 15, 1 << 18) != 1
    assert (pow(3, 15_627, 1 << 18) + 5) % (1 << 18) == 0

    # The lcm of the orders of 2 in STAGE_ONE is 30720; their orders
    # of 3 all divide 512. If t != 2 mod 6 then v3(2^t+5)=1. If
    # t = 2 mod 6 it is at least two, and allowing every residue of
    # every v>=2 is a safe relaxation.
    assert lcm(*(MODULI[p][0] for p in STAGE_ONE)) == 30_720
    assert lcm(*(MODULI[p][1] for p in STAGE_ONE)) == 512
    assert 30_720 % MODULI[65_537][0] == 0
    assert lcm(*(MODULI[p][0] for p in STAGE_ONE)) == 30_720
    assert lcm(*(MODULI[p][1] for p in STAGE_ONE)) == 512
    assert 30_720 % MODULI[65_537][0] == 0
    for t in (0, 2, 4):
        assert ((pow(2, t, 9) + 5) % 9 == 0) == (t == 2)
    survivors: list[tuple[int, int]] = []
    for t in range(0, 30_720, 2):
        v_representatives = (1,) if t % 6 != 2 else range(2, 514)
        for v in v_representatives:
            if all(in_two_subgroup(target(t, 267, v, modulus), modulus)
                   for modulus in STAGE_ONE):
                survivors.append((t, v % 512))

    assert len(survivors) == 9_600
    assert min(t for t, _ in survivors) == 182

    # For L=65537, ord_L(2)=32 and ord_L(3)=65536. Since 32 divides
    # 30720, the stored t class suffices. Expand each v class modulo
    # 512 through every class modulo 65536. We deliberately include
    # v=1 when the stored residue is one; this only enlarges the set.
    final_survivors = []
    for t, v512 in survivors:
        start = 512 if v512 == 0 else v512
        for v in range(start, 65_537, 512):
            if in_two_subgroup(target(t, 15_627, v, 65_537), 65_537):
                final_survivors.append((t, v))
    assert not final_survivors

    print(f"First pass survivors: {len(survivors):,}; least t representative 182.")
    print("The modulus 65537 excludes every lifted survivor.")
    print("Certified: the p=3 simple-third-row case has no positive 3-return (v>0).")


if __name__ == "__main__":
    verify_orders()
    verify_small_t()
    verify_all_large_t()
