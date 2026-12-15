#!/usr/bin/env python3
"""Certify support at one later reported simple-5 search denominator.

This is deliberately an arithmetic certificate conditional on the reported
denominator, budget, and first nineteen accepted rows.  It does not recreate
the depth-first search state or assert that the simple-5 phase is exhausted.
"""

from math import gcd, prod
from pathlib import Path
from runpy import run_path

from sympy import primerange


DIRECTORY = Path(__file__).resolve().parent
CHECKPOINT = run_path(str(DIRECTORY / "erdos1052-a55-simple5-partial-checkpoint.py"))

REPORTED_DENOMINATOR = int(
    "914911951970068001615751004797743600599674891601924464723619687843911265"
    "547844976292733680894901251678404460951853533292067549731973988931372363"
    "192526696881992379174830844964833384931544301975929157514994505752156892"
    "5420560507256652807494010972749448123061297"
)
REPORTED_REMAINING_BUDGET = 18
ACCEPTED_PREFIX_LENGTH = 19
SMALL_PRIME_PROBES = tuple(primerange(3, 65_537))


def split_prime_support(blocks, probe):
    """Partition every block by all prime powers it shares with ``probe``."""
    result = []
    for block in blocks:
        selected = 1
        remaining = block
        while True:
            common = gcd(remaining, probe)
            if common == 1:
                break
            selected *= common
            remaining //= common
        if selected > 1:
            result.append(selected)
        if remaining > 1:
            result.append(remaining)
    assert prod(result) == prod(blocks)
    assert all(
        gcd(left, right) == 1
        for index, left in enumerate(result)
        for right in result[index + 1:]
    )
    return result


def support_blocks(denominator, accepted_rows):
    blocks = [denominator]
    for probe in (*SMALL_PRIME_PROBES, *(row + 1 for row in accepted_rows)):
        blocks = split_prime_support(blocks, probe)
    return tuple(blocks)


def main():
    prefix = CHECKPOINT["PREFIX"][:ACCEPTED_PREFIX_LENGTH]
    prefix_factors = CHECKPOINT["PREFIX_FACTORS"][:ACCEPTED_PREFIX_LENGTH]
    CHECKPOINT["gp_certify"]()
    assert len(prefix) == len(prefix_factors) == ACCEPTED_PREFIX_LENGTH
    assert tuple(base**exponent for base, exponent in prefix_factors) == prefix
    prefix_bases = tuple(base for base, _ in prefix_factors)
    assert gcd(REPORTED_DENOMINATOR, prod(prefix_bases)) == 1

    blocks = support_blocks(REPORTED_DENOMINATOR, prefix)
    assert prod(blocks) == REPORTED_DENOMINATOR
    assert len(blocks) == 20
    assert all(block > 1 for block in blocks)
    assert all(
        gcd(left, right) == 1
        for index, left in enumerate(blocks)
        for right in blocks[index + 1:]
    )
    assert len(blocks) > REPORTED_REMAINING_BUDGET

    print(f"reported accepted rows={ACCEPTED_PREFIX_LENGTH}")
    print(f"certified support blocks={len(blocks)}")
    print(f"reported remaining budget={REPORTED_REMAINING_BUDGET}")
    print("conditional later-denominator support exclusion passed")


if __name__ == "__main__":
    main()
