#!/usr/bin/env python3
"""Exact replay for two pure arms sharing a seed and repeated output 3."""

from math import gcd, prod

from sympy import isprime, n_order


SEED_EXPONENT = 63
ARMS = ((19, 5), (43, 11))  # (seed root, terminal)
SEED_FACTORS = {3: 3, 19: 1, 43: 1, 5419: 1, 77158673929: 1}


def minus_one_phase(p: int) -> tuple[int, int] | None:
    order = int(n_order(2, p))
    if order % 2 or pow(2, order // 2, p) != p - 1:
        return None
    return order, order // 2


def compatible(left: tuple[int, int], right: tuple[int, int]) -> bool:
    order_left, phase_left = left
    order_right, phase_right = right
    return (phase_left - phase_right) % gcd(order_left, order_right) == 0


def candidates(max_terminal_cost: int = 40, max_root_cost: int = 12):
    paths = []
    for terminal_cost in range(1, max_terminal_cost + 1):
        terminal = 3 * 2**terminal_cost - 1
        if not isprime(terminal):
            continue
        for root_cost in range(1, max_root_cost + 1):
            root = terminal * 2**root_cost - 1
            if not isprime(root):
                continue
            phase = minus_one_phase(root)
            if phase is not None:
                paths.append((root, terminal, root_cost, terminal_cost, phase))
    return paths


def main() -> None:
    roots = []
    for root, terminal in ARMS:
        assert isprime(root) and isprime(terminal)
        assert root + 1 == 4 * terminal
        assert terminal + 1 in (2 * 3, 4 * 3)
        assert pow(2, SEED_EXPONENT, root) == root - 1
        assert (pow(2, SEED_EXPONENT, root * root) + 1) % (root * root) != 0
        roots.append(root)

    assert gcd(*roots) == 1
    assert (2**SEED_EXPONENT + 1) % (roots[0] * roots[1]) == 0
    assert 2**SEED_EXPONENT + 1 == prod(
        p**e for p, e in SEED_FACTORS.items()
    )
    complementary = [5419, 77158673929]
    assert all((p + 1) % 5 == 0 for p in complementary)
    assert all(p not in roots and p != 3 for p in complementary)
    assert [minus_one_phase(p) for p in complementary] == [(42, 21), (126, 63)]

    paths = candidates()
    pairs = []
    for i, left in enumerate(paths):
        for right in paths[i + 1 :]:
            if set(left[:2]).isdisjoint(right[:2]) and compatible(left[4], right[4]):
                pairs.append((left, right))

    expected_roots = {19, 43}
    assert any({left[0], right[0]} == expected_roots for left, right in pairs)
    print(f"paths={len(paths)} compatible_disjoint_pairs={len(pairs)}")
    print(f"a={SEED_EXPONENT}: 2^a+1 supplies roots {roots} exactly once")
    print(f"seed factorisation={SEED_FACTORS}; total displayed demand at 3 is 5")
    print("all common phases a=63 mod 126 force 5419 and 77158673929")
    print("full seed closure: both complementary roots must have even exponent")
    print("arms: 19 -> 5 -> 3 and 43 -> 11 -> 3")
    print("ALL CHECKS PASS")


if __name__ == "__main__":
    main()
