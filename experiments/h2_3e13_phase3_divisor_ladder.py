"""Exclude small divisor ladders in the 3^13, v2(a)=3 phase.

Write a = 8u with u odd.  If an odd prime d divides u and a prime q
divides 2^(8d)+1, then q also divides 2^a+1.  The table below gives an
exact forced-successor collision for every prime d <= 239 except d=53.
The d=53 root is closed by the existing exact adaptive abundance search.
"""

from collections import Counter
from math import gcd, prod
from pathlib import Path
from runpy import run_path
import sys


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "experiments"))

from h2_3e11_13_probe import phase_witness  # noqa: E402
from h2_fixed_repeated_scan import chase  # noqa: E402


PRIME_ROOTS = {
    3: 97,
    5: 4278255361,
    7: 5153,
    11: 229153,
    13: 78919881726271091143763623681,
    17: 383521,
    19: 27361,
    23: 43717618369,
    29: 8353,
    31: 8929,
    37: 80513,
    41: 12239719573537,
    43: 4129,
    47: 3308801,
    53: 1697,
    59: 25342605037666235678081,
    61: 1035817877926014488587133818491976759389034764353,
    67: 4289,
    71: 14254355329,
    73: 32871186029052837857,
    79: 286297736737,
    83: 3508428556083287152033,
    89: 290497,
    97: 782209,
    101: 203617,
    103: 19777,
    107: 1489441,
    109: 17547835073985096343806660481,
    113: 3617,
    127: 131101681409,
    131: 1211489,
    137: 457024161409,
    139: 934309676929,
    149: 255373980342366346612993,
    151: 53058511043237064262021661839681,
    157: 2024020769633129857,
    163: 551211233,
    167: 109857033950628973150800380121227622775122904993,
    173: 166081,
    179: 6925153,
    181: 314001128134468111824455232504871308929,
    191: 6113,
    193: 37057,
    197: 16655723119873239323195041,
    199: 1835550529,
    211: 94529,
    223: 784961,
    227: 50849,
    229: 43969,
    233: 7457,
    239: 7649,
}


def small_primes(limit):
    return tuple(
        n
        for n in range(3, limit + 1, 2)
        if all(n % d for d in range(2, int(n**0.5) + 1))
    )


def certify_collision(divisor, root, result, certified_prime):
    """Check only the prime paths needed for the displayed collision."""
    assert certified_prime(root)
    assert pow(2, 8 * divisor, root) == root - 1
    collision = result["collision"]
    assert collision != 3 and certified_prime(collision)
    assert result["demand"] == len(result["paths"]) > result["capacity"]

    for path, multiplicity in Counter(map(tuple, result["paths"])).items():
        label, *nodes = path
        assert label in {"A", "K"}
        if label == "A":
            if not nodes:
                assert root == collision
                continue
            assert nodes[0] == root
            parent = nodes.pop(0)
        else:
            parent = 3**13
        for node in nodes:
            assert certified_prime(node) and (parent + 1) % node == 0
            parent = node
        assert (parent + 1) % collision**multiplicity == 0


def verify():
    assert tuple(PRIME_ROOTS) == small_primes(239)
    v11 = run_path(str(ROOT / "research/erdos1052/erdos1052-three-v11-seed.py"))
    base_prime_check = v11["certified_prime"]
    odd_factors = (3, 5, 7, 13, 17, 97, 193, 241, 673, 65537, 22253377)
    assert all(base_prime_check(p) for p in odd_factors)
    odd_part = 3 * prod(odd_factors)
    chain_primes = set()
    for q, twos, witness in v11["THIRTEEN_CHAIN"]:
        assert q - 1 == (1 << twos) * odd_part
        assert pow(witness, q - 1, q) == 1
        assert all(
            gcd(pow(witness, (q - 1) // p, q) - 1, q) == 1
            for p in (2, *odd_factors)
        )
        chain_primes.add(q)

    def certified_prime(q):
        return q in chain_primes or base_prime_check(q)

    collisions = Counter()
    for divisor, root in PRIME_ROOTS.items():
        if divisor == 53:
            continue
        result = phase_witness(
            13, None, root, timeout=30, seed_exponent=8 * divisor
        )
        # Prefer the shorter, already certified path at d=151.  The generic
        # traversal finds a different valid collision through a much larger
        # intermediate whose primality certificate is unnecessary here.
        if divisor == 151:
            result = {
                "status": "EXCLUDED",
                "collision": 7,
                "demand": 2,
                "capacity": 1,
                "paths": [
                    ("A", root, 609912029),
                    ("K", 398581, 617, 103, 13),
                ],
            }
        assert result["status"] == "EXCLUDED", (divisor, result)
        certify_collision(divisor, root, result, certified_prime)
        collisions[result["collision"]] += 1

    # The small root at d=53 has no immediate collision.  Its full forced
    # closure is nevertheless excluded by an over-inclusive exact forest
    # search: it imposes neither the remaining binary seed factors nor the
    # congruence a = 8u, so exhaustion is sufficient for the actual branch.
    core = run_path(str(ROOT / "research/erdos1052/erdos1052-small-sole-core.py"))
    assert certified_prime(PRIME_ROOTS[53])
    assert pow(2, 8 * 53, PRIME_ROOTS[53]) == PRIME_ROOTS[53] - 1
    closure = core["forced_closure"](3, 13, seed=257 * PRIME_ROOTS[53])
    assert closure == (
        {5, 7, 11, 13, 17, 19, 43, 71, 103, 257, 283, 617, 1697, 398581},
        4,
        26,
    )
    assert core["exclude_large_a"](
        3, 13, closure, minimum=8 * 53, max_horizon=10**20
    ) == (46283, 27263866555416961)

    # The bottom case u=1 is already over capacity.  If 257 divides u, LTE
    # gives v_257(2^(8u)+1) >= 2, impossible for the simple seed prime 257.
    assert chase(3, 13, 8, 30) == ("EXCLUDED", "valuation at 2 exceeds 9")
    assert pow(2, 8 * 257, 257**2) == 257**2 - 1

    print(f"Certified {len(PRIME_ROOTS)} prime-divisor progressions through 239.")
    print(f"Direct collision recipients: {dict(sorted(collisions.items()))}.")
    print("d=53: exact adaptive closure used 46,283 states.")
    print(
        "Any surviving a=8u has u>1, least prime divisor at least 241, "
        "and 257 does not divide u."
    )


if __name__ == "__main__":
    verify()
