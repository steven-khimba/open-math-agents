#!/usr/bin/env python3
"""Replay the primitive-order saturation prune on three certified states."""

from contextlib import redirect_stdout
from fractions import Fraction
from hashlib import sha256
from io import StringIO
from math import prod
from pathlib import Path
from runpy import run_path


DIRECTORY = Path(__file__).resolve().parent
CERTIFICATES = (
    (
        "second", "erdos1052-a55-simple5-cached-timeout2-successor-exclusion.py",
        "b39ab6aa92fb2a714b425b1be57164a5897b63b6749b403bc89b7271710ff327",
        331, 48,
    ),
    (
        "third", "erdos1052-a55-simple5-cached-timeout3-successor-exclusion.py",
        "58d9e012f58c90117ab13946c067cd3db6d1233ac9a722543e14c97216e32f60",
        11, 116,
    ),
    (
        "fourth", "erdos1052-a55-simple5-cached-timeout4-successor-exclusion.py",
        "a25675266a73d6983d6738308ff188304e609852e5f5a7d25c5dd3e064ac1056",
        11, 116,
    ),
)


def load_and_replay(name, filename, expected_hash, base, exponent):
    path = DIRECTORY / filename
    assert sha256(path.read_bytes()).hexdigest() == expected_hash
    namespace = run_path(str(path))

    # Reuse the independently audited exact-state certificate for the exact
    # residual, budget and singleton next-row interval.  Suppress its report;
    # this replay prints one combined result below.
    with redirect_stdout(StringIO()):
        namespace["main"]()

    support = tuple(prime for prime, _ in namespace["SUPPORT_FACTORS"])
    prefix = tuple(namespace["PREFIX"])
    residual = Fraction(
        namespace["RESIDUAL_NUMERATOR"], namespace["RESIDUAL_DENOMINATOR"]
    )
    raw_numerator = 2 ** (namespace["BINARY_EXPONENT"] + 1) * prod(prefix)
    budget = namespace["BINARY_EXPONENT"] + 1 \
        - sum(map(namespace["DYADIC_COST"], prefix))
    assert len(set(support)) == budget == 18
    assert set(support).isdisjoint(prefix)
    assert raw_numerator % residual.numerator == 0
    assert namespace["FORCED_ROW"] == base**exponent
    assert namespace["DYADIC_COST"](base**exponent) == 1
    assert base in support

    available = set(prefix) | (set(support) - {base})
    congruent = sorted(
        prime for prime in available if (prime - 1) % (2 * exponent) == 0
    )
    compatible = tuple(
        prime for prime in congruent
        if pow(base, 2 * exponent, prime) == 1
    )
    assert not compatible
    return name, base, exponent, congruent


def main():
    results = tuple(load_and_replay(*entry) for entry in CERTIFICATES)
    assert results == (
        ("second", 331, 48, [183_361]),
        ("third", 11, 116, []),
        ("fourth", 11, 116, []),
    )
    print("primitive-order saturation prune: PASS")


if __name__ == "__main__":
    main()
