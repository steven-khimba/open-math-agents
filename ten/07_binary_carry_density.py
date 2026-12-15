#!/usr/bin/env python3
"""Exact checks for the binary-carry density lemmas used in experiment 7.

This is not a primality search.  It exhausts all low-bit offset patterns whose
successive marked positions have odd gaps and which contain the mandatory
root-final marks at positions 0 and 1.
"""

from __future__ import annotations

import argparse


def marked_positions(value: int, bits: int) -> list[int]:
    return [i for i in range(bits) if (value >> i) & 1]


def is_root_offset(value: int, bits: int) -> bool:
    marks = marked_positions(value, bits)
    return (
        len(marks) >= 2
        and marks[:2] == [0, 1]
        and all((b - a) % 2 == 1 for a, b in zip(marks, marks[1:]))
    )


def root_offsets(bits: int):
    """Yield every admissible nonzero residue modulo 2**bits exactly once."""

    def extend(value: int, last: int):
        yield value
        for nxt in range(last + 1, bits):
            if (nxt - last) % 2 == 1:
                yield from extend(value | (1 << nxt), nxt)

    yield from extend(3, 1)


def exhaustive_two_factor_check(bits: int) -> tuple[int, int, int, int]:
    modulus = 1 << bits
    best: tuple[int, int, int] | None = None
    tested = 0
    solutions = 0
    for left in root_offsets(bits):
        tested += 1
        right = pow(left, -1, modulus)
        if not is_root_offset(right, bits):
            continue
        solutions += 1
        score = left.bit_count() + right.bit_count()
        candidate = (score, left, right)
        if best is None or candidate < best:
            best = candidate
    assert best is not None
    score, left, right = best
    # The proved lemma says much more than the numerical minimum: every
    # solution has all bits 0,...,bits-2 set in both factors.
    mandatory = (1 << (bits - 1)) - 1
    assert (left & mandatory) == mandatory
    assert (right & mandatory) == mandatory
    assert score == 2 * (bits - 1)
    return tested, solutions, left, right


def inverse_block_check(denominator: int, bits: int, sign: int) -> tuple[int, int]:
    modulus = 1 << bits
    residue = (sign * pow(denominator, -1, modulus)) % modulus
    order = 1
    value = 2 % denominator
    while value != 1:
        value = (2 * value) % denominator
        order += 1
    block = (1 << order) - 1
    block //= denominator
    expected_weight = block.bit_count() if sign == -1 else (2**order - 1 - block).bit_count()
    # At most the exceptional lowest block is lost in the positive case.
    complete_blocks = bits // order
    lower = max(0, complete_blocks - (1 if sign == 1 else 0)) * expected_weight
    assert residue.bit_count() >= lower
    return residue.bit_count(), lower


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-bits", type=int, default=24)
    args = parser.parse_args()

    print("two-factor dyadic positive residue, exhaustive admissible offsets")
    for bits in range(4, args.max_bits + 1, 2):
        tested, solutions, left, right = exhaustive_two_factor_check(bits)
        print(
            f"N={bits:2d} tested={tested:7d} solutions={solutions:3d} "
            f"minimum={left.bit_count() + right.bit_count():3d} "
            f"witness=({left:#x},{right:#x})"
        )

    print("constant-mark counterexample when the mandatory bit at position 1 is removed")
    for bits in (8, 16, 32, 64):
        factor = 1 + (1 << (bits - 1))
        assert factor * factor % (1 << bits) == 1
        print(f"N={bits:2d} factors=2 marks-per-factor={factor.bit_count()}")

    print("fixed odd denominator periodic-density checks at N=128")
    for denominator in (3, 5, 9, 13, 17, 25):
        plus = inverse_block_check(denominator, 128, 1)
        minus = inverse_block_check(denominator, 128, -1)
        print(f"D={denominator:2d} plus={plus[0]:3d}>={plus[1]:3d} minus={minus[0]:3d}>={minus[1]:3d}")


if __name__ == "__main__":
    main()
