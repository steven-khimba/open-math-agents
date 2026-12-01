"""Exclude every prime binary transfer strictly between 5 and 25,981."""

from collections import defaultdict
from fractions import Fraction
from functools import cache
from math import gcd, isqrt, prod
from pathlib import Path
from runpy import run_path
from subprocess import run
from tempfile import TemporaryDirectory


LIMIT = 25_981
BASE_FERMAT_BITS = 34
GAP_BITS = (6, 10, 14, 18, 22, 26, 30, 34, 38, 42, 46)
SHIFTED_GAP_BITS = (10, 14, 18, 22, 26, 30, 34, 38, 42, 46, 50, 54, 58)
FOCUSED_FERMAT_WIDTHS = {13879: 38, 14009: 38, 25801: 38}
FOCUSED_FERMAT_CANDIDATES = ((11, 974849), (19, 70525124609))

# Each entry gives a witness and the full factorisation of p-1.
PRIMALITY_WITNESSES = {
    16657: (5, ((2, 4), (3, 1), (347, 1))),
    166571: (2, ((2, 1), (5, 1), (16657, 1))),
    2998279: (3, ((2, 1), (3, 2), (166571, 1))),
    67280421310721: (3, ((2, 8), (5, 1), (47, 1), (373, 1), (2998279, 1))),
    52673: (3, ((2, 6), (823, 1))),
    1896229: (2, ((2, 2), (3, 2), (52673, 1))),
    18533742247: (6, ((2, 1), (3, 3), (181, 1), (1896229, 1))),
    116503103764643: (2, ((2, 1), (7, 1), (449, 1), (18533742247, 1))),
    59649589127497217: (3, ((2, 9), (116503103764643, 1))),
    16747: (2, ((2, 1), (3, 1), (2791, 1))),
    3853149761: (6, ((2, 6), (5, 1), (719, 1), (16747, 1))),
    1238926361552897: (3, ((2, 11), (157, 1), (3853149761, 1))),
    2424833: (3, ((2, 16), (37, 1))),
}
KNOWN_ROOTS = {
    6: 67280421310721,
    7: 59649589127497217,
    8: 1238926361552897,
    9: 2424833,
}


@cache
def certify_prime(p):
    if p < 10_000:
        assert p >= 2 and all(p % d for d in range(2, isqrt(p) + 1)), p
        return
    witness, factors = PRIMALITY_WITNESSES[p]
    assert prod(q**e for q, e in factors) == p - 1
    assert pow(witness, p - 1, p) == 1
    for q, _ in factors:
        certify_prime(q)
        assert gcd(pow(witness, (p - 1) // q, p) - 1, p) == 1


def find_one_sided_gap(center, verify_gap, q, available, could_be_prime, bit_choices):
    for bits in bit_choices:
        lower = center - Fraction(1, 1 << bits)
        if lower <= 1:
            continue
        try:
            verify_gap(lower, center, available, could_be_prime, base=q, omit_three=True)
        except AssertionError:
            continue
        return bits
    raise AssertionError((q, center))


def forest_filters(pure, k):
    def allowed(p):
        return p % 3 == 1 and (k != 2 or p % 5 != 4)

    def vertices(*args):
        return ((p, children) for p, children in pure["next_vertices"](*args) if allowed(p))

    def could_be_prime(p):
        return allowed(p) and pure["could_be_prime"](p)

    return vertices, could_be_prime


def root_candidates(index, cutoff):
    a = 1 << index
    first = 1 + 4 * a * (2 if index % 2 else 1)
    return [
        p for p in range(first, cutoff + 1, 12 * a)
        if p % 18 != 17 and p % 5 and p % 7 and p % 11 and p % 13 and pow(2, a, p) == p - 1
    ]


def verify_fermat_exclusions(primes, widths, verify_gap, filters):
    # For p_3 > 3*2^bits and a >= bits+2 the root removal error is < 2^-bits.
    max_bits = max(widths.values())
    cutoff = 3 << max_bits
    assert max_bits == BASE_FERMAT_BITS
    assert min(KNOWN_ROOTS) == 6 and 1 << min(KNOWN_ROOTS) >= max_bits + 2
    for index, p in KNOWN_ROOTS.items():
        certify_prime(p)
        assert p >= LIMIT and pow(2, 1 << index, p) == p - 1 and p % 3 == 2
        assert p % 18 == 17 or p > cutoff

    # Above this index all q are too small to be direct and all p_3 exceed the cutoff.
    assert 4 * (1 << max_bits) + 1 > max(cutoff, LIMIT)
    for index in range(min(KNOWN_ROOTS), max_bits):
        a = 1 << index
        assert all(pow(2, a, q) != q - 1 for q in primes), index
        if index in KNOWN_ROOTS:
            continue
        for p in root_candidates(index, cutoff):
            for q, bits in widths.items():
                if p > 3 << bits or (p % 18 == 11 and (p + 1) % q):
                    continue
                center = Fraction(3 * q, 4 << (q.bit_length() - 1)) * Fraction(p, p + 1)
                if center > 1:
                    gap = find_one_sided_gap(center, verify_gap, q, *filters, SHIFTED_GAP_BITS)
                    assert a >= gap + 2
    print(f"Fermat targets of width at most {max_bits} checked.")


def focused_fermat_candidates(directory, widths):
    """Compile and run the exact enlarged-cutoff enumerator once."""
    source = directory / "erdos1052-prime-transfer-fermat-candidates.cpp"
    maximum = max(widths.values())
    with TemporaryDirectory(prefix="erdos1052-prime-transfer-") as temporary:
        executable = Path(temporary) / "fermat-candidates"
        run(["c++", "-O3", "-std=c++20", str(source), "-o", str(executable)], check=True)
        result = run(
            [str(executable), str(maximum), *(str(q) for q in sorted(widths))],
            check=True,
            capture_output=True,
            text=True,
        )

    candidates = defaultdict(list)
    summary = None
    for line in result.stdout.splitlines():
        fields = dict(part.split("=", 1) for part in line.split()[1:])
        if line.startswith("candidate "):
            candidates[int(fields["q"])].append((int(fields["index"]), int(fields["p"])))
        elif line.startswith("summary "):
            summary = {key: int(value) for key, value in fields.items()}
        else:
            raise AssertionError(line)
    cutoff = 3 << maximum
    assert summary == {"bits": maximum, "cutoff": cutoff, "tested": 25_748_736, "modular": 2}
    assert set(candidates) == set(widths)
    assert all(tuple(candidates[q]) == FOCUSED_FERMAT_CANDIDATES for q in widths)
    return candidates


def verify_all_fermat_exclusions(directory, primes, widths, verify_gap, filters):
    """Use the Python replay at width 34 and exact focused wider cutoffs."""
    focused = {q: bits for q, bits in widths.items() if bits > BASE_FERMAT_BITS}
    ordinary = {q: bits for q, bits in widths.items() if bits <= BASE_FERMAT_BITS}
    assert focused == FOCUSED_FERMAT_WIDTHS
    verify_fermat_exclusions(primes, ordinary, verify_gap, filters)

    maximum = max(focused.values())
    cutoff = 3 << maximum
    assert min(KNOWN_ROOTS) == 6 and max(KNOWN_ROOTS) == 9
    assert 1 << min(KNOWN_ROOTS) >= maximum + 2
    for index, p in KNOWN_ROOTS.items():
        certify_prime(p)
        assert p >= LIMIT and pow(2, 1 << index, p) == p - 1 and p % 3 == 2
        assert p % 18 == 17 or p > cutoff

    # The ordinary replay checked direct divisibility through index 33.
    # Check every additional index covered by the enlarged cutoff.
    assert 4 * (1 << maximum) + 1 > max(cutoff, LIMIT)
    for index in range(BASE_FERMAT_BITS, maximum):
        assert all(pow(2, 1 << index, q) != q - 1 for q in primes), index

    candidates = focused_fermat_candidates(directory, focused)
    for q, roots in candidates.items():
        bits = focused[q]
        for index, p in roots:
            assert 10 <= index < bits and p <= 3 << bits
            assert p % 18 != 17 and pow(2, 1 << index, p) == p - 1
            center = Fraction(3 * q, 4 << (q.bit_length() - 1)) * Fraction(p, p + 1)
            gap = find_one_sided_gap(center, verify_gap, q, *filters, SHIFTED_GAP_BITS)
            assert 1 << index >= gap + 2
    print("All power-of-two exponents a >= 64 excluded.")


def verify_remaining_exponents(primes, prime_index, binary):
    # For a = k*l, the adjusted mantissa is W/(1+2^-a) once a >= bits+2.
    assert max(prime_index[1].values()) == 38
    assert max(prime_index[2].values()) == 42
    viable = defaultdict(list)
    for q in primes:
        exponents = {1, 2, 4, 8, 16, 32}
        for k in (1, 2):
            exponents.update(k * p for p in primes if k * p <= prime_index[k][q] + 1)
            exponents.update(k * p for p in (3, 5) if k * p <= prime_index[k][q] + 1)
        for a in sorted(exponents):
            group = binary["binary_group"](a, q, set())
            if group is not None:
                viable[q].append((a, group))
    assert sum(map(len, viable.values())) == 12
    assert len(viable) == 8

    for q, groups in viable.items():
        width = q.bit_length()
        target = Fraction(1 << width, q)
        # When simple 3 already has a binary supplier, no other simple
        # component may be 2 modulo 3 and the repeated q is at least q^2.
        if all(3 in group for _, group in groups) and binary["upper_abundance"](
            width, {q: 2}, set(), {3}, lambda p: p % 3 != 1
        ) < target:
            continue
        residuals, _ = binary["residual_components"](q)
        for residual in residuals:
            occupied = {binary["prime_power_base"](w) for w in residual}
            for a, simple in groups:
                assert occupied & simple, (q, a, residual)
    print("12 surviving binary closures checked against residuals; none extend to a solution.")


def main():
    directory = Path(__file__).parent
    original = run_path(str(directory / "erdos1052-one-return-layer-gaps.py"))
    pure = run_path(str(directory / "erdos1052-pure-forest-gap.py"))
    binary = run_path(str(directory / "erdos1052-small-binary-transfer.py"))
    verify_gap = run_path(str(directory / "erdos1052-semiprime-three-intervals.py"))["verify_gap"]
    primes = tuple(p for p in original["primes_below"](LIMIT) if p > 5)
    assert len(primes) == 2854

    fermat_widths = {}
    filters = forest_filters(pure, k=0)
    for q in primes:
        center = Fraction(3 * q, 4 << (q.bit_length() - 1))
        if center > 1:
            fermat_widths[q] = find_one_sided_gap(center, verify_gap, q, *filters, GAP_BITS)
    assert len(fermat_widths) == 1656
    verify_all_fermat_exclusions(directory, primes, fermat_widths, verify_gap, filters)

    prime_index = {}
    for k in (1, 2):
        filters = forest_filters(pure, k)
        prime_index[k] = {
            q: find_one_sided_gap(original["layer_limit"](q, k), verify_gap, q, *filters, GAP_BITS)
            for q in primes
        }
    verify_remaining_exponents(primes, prime_index, binary)
    print(f"No unitary perfect number has prime binary transfer 5 < q < {LIMIT:,}.")


if __name__ == "__main__":
    main()
