#!/usr/bin/env python3
"""Replay the exact depth-12 bounded-local-boundary simple component."""

from fractions import Fraction
from subprocess import run


REPEATED_SINK = 3
PRIMES = (
    5,
    1279,
    2619391,
    83820511,
    686657626111,
    5625099273101311,
    197915585861414938539827658751,
    395831171722829877079655317501,
    14603592642335239762731115440738911425657655263231,
    7477039432875642758518331105658322649936719494774271,
    250887811211744319396995761838297002591361458590477631619071,
    501775622423488638793991523676594005182722917180955263238141,
)
COSTS = (8, 11, 5, 13, 13, 45, 1, 65, 9, 25, 1)


def gp_primality(values: tuple[int, ...]) -> None:
    vector = ",".join(str(value) for value in values)
    program = f"v=[{vector}]; print(vector(#v,i,isprime(v[i])))\n"
    result = run(
        ["gp", "-fq"],
        input=program,
        text=True,
        capture_output=True,
        check=True,
    )
    expected = "[" + ", ".join("1" for _ in values) + "]"
    assert result.stdout.strip() == expected, result.stdout


def main() -> None:
    if not __debug__:
        raise RuntimeError("verification requires assertions; do not use python -O")
    gp_primality((REPEATED_SINK,) + PRIMES)

    terminal = PRIMES[0]
    assert terminal + 1 == 2 * REPEATED_SINK
    for child, parent, cost in zip(PRIMES, PRIMES[1:], COSTS):
        assert parent + 1 == (1 << cost) * child

    total_cost = 1 + sum(COSTS)
    assert total_cost == 197

    abundance = Fraction(1, 1)
    for prime in PRIMES:
        abundance *= Fraction(prime + 1, prime)
    root = PRIMES[-1]
    assert abundance == Fraction((1 << total_cost) * REPEATED_SINK, root)

    # The root is a simple factor of a binary seed.  Since root = 5 (mod 8),
    # Euler's criterion supplies the minus sign at a=(root-1)/2.  The second
    # test proves that the seed valuation is exactly one.
    binary_exponent = (root - 1) // 2
    assert root % 8 == 5
    assert pow(2, binary_exponent, root) == root - 1
    assert pow(2, binary_exponent, root * root) != root * root - 1

    print(
        "bounded-local-boundary depth-12 component: PASS "
        f"(root_bits={root.bit_length()}, cost={total_cost}, "
        "local_K=2, seed_valuation=1)"
    )


if __name__ == "__main__":
    main()
