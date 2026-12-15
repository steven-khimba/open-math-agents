#!/usr/bin/env python3
"""Finite exact audit of public Erdős 1052 board claim #1290793.

For odd x and an integer s, test whether every odd prime divisor p of

    x ** (2 ** s) + 1

has odd multiplicative order for -2 modulo p.  The public claim says that
for s >= 1 this hypothesis forces x == +/-1 (mod 16), apart from the
redundantly listed x = 1 case.

This program is only a finite counterexample search.  It is not a proof.
SymPy supplies candidate factorisations.  Every returned factor above
64 bits is then certified prime by PARI/GP ``isprime``; below that threshold
SymPy's primality test is deterministic.  The product of the certified
factors is checked against the original integer.

Only the parity of the order is needed.  For a certified odd prime p, write
``p - 1 = 2^t * u`` with u odd.  The order of -2 modulo p is odd exactly
when ``(-2)^u == 1 (mod p)``.  This exact modular-power test avoids a second
factorisation of p - 1.
"""

from __future__ import annotations

import argparse
import shutil
import subprocess
from dataclasses import dataclass
from math import prod

from sympy import factorint


@dataclass(frozen=True)
class AuditRange:
    s: int
    exclusive_x_limit: int


DEFAULT_RANGES = (
    AuditRange(1, 20_000),
    AuditRange(2, 5_000),
    AuditRange(3, 1_500),
    AuditRange(4, 300),
)

DETERMINISTIC_SYMPY_BITS = 64
PRIME_CANDIDATES: set[int] = set()


def parse_ranges(value: str) -> tuple[AuditRange, ...]:
    ranges: list[AuditRange] = []
    for item in value.split(","):
        s_text, limit_text = item.split(":", maxsplit=1)
        s = int(s_text)
        limit = int(limit_text)
        if s < 0 or limit <= 1:
            raise argparse.ArgumentTypeError("ranges require s >= 0 and limit > 1")
        ranges.append(AuditRange(s, limit))
    return tuple(ranges)


def odd_part(value: int) -> int:
    while value % 2 == 0:
        value //= 2
    return value


def has_odd_minus_two_order(prime: int) -> bool:
    """Test order parity at a prime without factoring prime - 1."""
    return pow((-2) % prime, odd_part(prime - 1), prime) == 1


def factor_support(x: int, s: int) -> tuple[dict[int, int], dict[int, bool]]:
    value = pow(x, 1 << s) + 1
    factors = {int(p): int(v) for p, v in factorint(value).items()}
    assert value == prod(pow(p, v) for p, v in factors.items())
    PRIME_CANDIDATES.update(factors)
    support = {
        p: has_odd_minus_two_order(p)
        for p in factors
        if p != 2
    }
    return factors, support

def certify_large_factors_with_pari(primes: set[int]) -> tuple[int, int, int]:
    """Prove primality of every factor beyond SymPy's deterministic range."""
    if not primes:
        return 0, 0, 0
    maximum_bits = max(p.bit_length() for p in primes)
    large = sorted(p for p in primes if p.bit_length() > DETERMINISTIC_SYMPY_BITS)
    if not large:
        return len(primes), maximum_bits, 0

    gp = shutil.which("gp")
    if gp is None:
        raise SystemExit(
            "PARI/GP `gp` is required to certify returned prime factors above 64 bits"
        )
    program = "".join(f'print("{p} ", isprime({p}))\n' for p in large)
    completed = subprocess.run(
        [gp, "-fq"],
        input=program,
        text=True,
        capture_output=True,
        check=True,
    )
    certified: dict[int, int] = {}
    for line in completed.stdout.splitlines():
        p_text, result_text = line.split()
        certified[int(p_text)] = int(result_text)
    missing = set(large) - certified.keys()
    composite = [p for p in large if certified.get(p) != 1]
    if missing or composite:
        raise SystemExit(
            f"factor certification failed: missing={sorted(missing)}, composite={composite}"
        )
    return len(primes), maximum_bits, len(large)


def satisfies_support_condition(x: int, s: int) -> bool:
    _, support = factor_support(x, s)
    return all(support.values())


def audit_bad_residues(
    audit_range: AuditRange,
) -> tuple[int, list[tuple[int, dict[int, int], dict[int, bool]]]]:
    tested = 0
    counterexamples: list[tuple[int, dict[int, int], dict[int, bool]]] = []
    for x in range(3, audit_range.exclusive_x_limit, 2):
        if x % 16 in (1, 15):
            continue
        tested += 1
        factors, support = factor_support(x, audit_range.s)
        if all(support.values()):
            counterexamples.append((x, factors, support))
    return tested, counterexamples


def audit_all_s1(
    exclusive_x_limit: int,
) -> tuple[int, dict[int, int], list[tuple[int, dict[int, int], dict[int, bool]]]]:
    satisfying = 0
    residue_counts: dict[int, int] = {}
    counterexamples: list[tuple[int, dict[int, int], dict[int, bool]]] = []
    for x in range(1, exclusive_x_limit, 2):
        factors, support = factor_support(x, 1)
        if not all(support.values()):
            continue
        satisfying += 1
        residue_counts[x % 16] = residue_counts.get(x % 16, 0) + 1
        if x != 1 and x % 16 not in (1, 15):
            counterexamples.append((x, factors, support))
    return satisfying, residue_counts, counterexamples


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--ranges",
        type=parse_ranges,
        default=DEFAULT_RANGES,
        metavar="S:LIMIT,...",
        help="bad-residue scans; LIMIT is exclusive (default: 1:20000,2:5000,3:1500,4:300)",
    )
    parser.add_argument(
        "--s1-all-limit",
        type=int,
        default=100_000,
        help="exclusive limit for the additional all-residue s=1 scan (default: 100000; 0 disables)",
    )
    args = parser.parse_args()

    # Concrete evidence that extending the claim to s = 0 is invalid.
    for x in (5, 21):
        factors, support = factor_support(x, 0)
        assert all(support.values())
        assert x % 16 not in (1, 15)
        print(f"s=0 counterexample: x={x}, factors={factors}, odd_order={support}")

    any_counterexample = False
    for audit_range in args.ranges:
        tested, counterexamples = audit_bad_residues(audit_range)
        any_counterexample |= bool(counterexamples)
        print(
            f"s={audit_range.s}, odd bad-residue x<{audit_range.exclusive_x_limit}: "
            f"tested={tested}, counterexamples={counterexamples}"
        )

    if args.s1_all_limit:
        satisfying, residue_counts, counterexamples = audit_all_s1(args.s1_all_limit)
        any_counterexample |= bool(counterexamples)
        print(
            f"s=1, all odd x<{args.s1_all_limit}: satisfying={satisfying}, "
            f"residue_counts={dict(sorted(residue_counts.items()))}, "
            f"counterexamples={counterexamples}"
        )

    factor_count, maximum_bits, pari_certified = certify_large_factors_with_pari(
        PRIME_CANDIDATES
    )
    print(
        f"factor certificates: distinct={factor_count}, max_bits={maximum_bits}, "
        f"PARI_isprime_above_64_bits={pari_certified}"
    )

    if any_counterexample:
        raise SystemExit("counterexample found for s >= 1")
    print("No s>=1 counterexample in these finite exact ranges; this is not a proof.")


if __name__ == "__main__":
    main()
