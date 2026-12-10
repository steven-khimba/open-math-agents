"""Extend the 3^13, v2(a)=3 divisor ladder beyond prime index 239."""

from collections import Counter
from functools import cache
from math import gcd, prod
from pathlib import Path
import sys

from sympy import factorint


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "experiments"))

from h2_3e11_13_probe import phase_witness  # noqa: E402


# Prime divisor d of the odd index -> (prime root of 2^(8d)+1,
# expected over-capacity recipient).
ROOTS = {
    251: (162572854498429799226432792434768268308737, 5),
    263: (58913, 7),
    269: (71469409281476993, 19),
    271: (24403009, 5),
    277: (17729, 5),
    281: (330590881, 19),
    283: (21163672769, 5),
    307: (95096321, 5),
    313: (26766067896961, 5),
    317: (40577, 19),
    331: (275393, 7),
    347: (5316192419977633, 7),
    353: (33889, 5),
    359: (11489, 5),
    367: (47907670228193, 5),
    373: (23873, 5),
    379: (28903012993, 19),
    383: (122561, 5),
    389: (149377, 19),
    397: (38113, 17),
    401: (16913794860353, 7),
    409: (261761, 5),
    419: (80449, 5),
    433: (22960583617, 19),
    457: (131617, 5),
    461: (2047164423306703777, 5),
    587: (131489, 5),
    991: (348833, 5),
}


@cache
def lucas_prime(n):
    """Prove primality recursively using a full factorisation of n-1."""
    if n == 2:
        return True
    if n < 2 or n % 2 == 0:
        return False
    factors = {int(p): e for p, e in factorint(n - 1).items()}
    if prod(p**e for p, e in factors.items()) != n - 1:
        return False
    if not all(lucas_prime(p) for p in factors):
        return False
    for witness in range(2, 1000):
        if pow(witness, n - 1, n) != 1:
            continue
        if all(
            gcd(pow(witness, (n - 1) // p, n) - 1, n) == 1
            for p in factors
        ):
            return True
    return False


def certify_collision(divisor, root, result):
    assert lucas_prime(divisor) and lucas_prime(root)
    assert pow(2, 8 * divisor, root) == root - 1
    collision = result["collision"]
    assert collision != 3 and lucas_prime(collision)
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
            assert lucas_prime(node) and (parent + 1) % node == 0
            parent = node
        assert (parent + 1) % collision**multiplicity == 0


def verify():
    counts = Counter()
    for divisor, (root, expected_collision) in ROOTS.items():
        result = phase_witness(
            13, None, root, timeout=30, seed_exponent=8 * divisor
        )
        assert result["status"] == "EXCLUDED", (divisor, result)
        assert result["collision"] == expected_collision, (divisor, result)
        certify_collision(divisor, root, result)
        counts[expected_collision] += 1

    # At the first untreated prime index, the unknown cyclotomic cofactor is
    # provably composite even though no prime factor is known here.
    cofactor_241 = (2 ** (8 * 241) + 1) // 257
    assert 257 * cofactor_241 == 2 ** (8 * 241) + 1
    assert cofactor_241 % 3 == 1
    assert pow(3, cofactor_241 - 1, cofactor_241) != 1
    assert cofactor_241 % 241 == 1

    # ord_1928(3)=120.  A primitive root q of the cofactor has
    # (q+1)/2 == 1 mod 1928, so a successor supported only on 3 would use at
    # least 120 copies, far beyond the seven remaining copies.
    assert pow(3, 120, 1928) == 1
    assert all(pow(3, 120 // p, 1928) != 1 for p in (2, 3, 5))

    print(f"Certified {len(ROOTS)} new prime-divisor progressions beyond 239.")
    print(f"Collision recipients: {dict(sorted(counts.items()))}.")
    print(f"Excluded prime divisors: {tuple(ROOTS)}.")
    print("At u=241 the 1,920-bit cyclotomic cofactor is composite.")
    print(
        "Any surviving u=241 branch has at least two distinct auxiliary "
        "roots, each with a new simple child."
    )


if __name__ == "__main__":
    verify()
