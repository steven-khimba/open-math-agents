#!/usr/bin/env python3
"""Resume the a=55 searches with a factorisation-free support prune.

Before fully factoring a reduced denominator, partition it into pairwise
coprime nontrivial blocks using small-prime probes and successors of the
already accepted rows.  Each block contains a distinct prime base, so a branch
is impossible when the block count exceeds the remaining dyadic budget.

The command's address-space limit applies to Python.  The GP child is spawned
earlier with its own 256M PARI stack setting and is not covered by that limit.
"""

from argparse import ArgumentParser
from hashlib import sha256
from inspect import getsource
from math import gcd, prod
from pathlib import Path
from resource import RLIM_INFINITY, RLIMIT_AS, getrlimit, setrlimit
from runpy import run_path

from sympy import primerange


DIRECTORY = Path(__file__).resolve().parent
GENERIC_SOURCE = DIRECTORY / "erdos1052-fixed-exponent-abundance.py"
GENERIC_SHA256 = "c94138a1e66589a1702b4eba68a27902114d5a0cadbb7f2c830ca5c7c9b78bc3"
REFERENCE = run_path(str(DIRECTORY / "erdos1052-fixed-exponent-abundance.py"))
REFERENCE_ENUMERATE = REFERENCE["enumerate_unitary_perfect_numbers"]
SCOPED = run_path(str(DIRECTORY / "erdos1052-a55-pari-certified-remaining-replay.py"))
BASE_ENUMERATE = SCOPED["ENUMERATE"]
PARI = SCOPED["PARI"]
CASES = SCOPED["CASES"]
MODULE = SCOPED["MODULE"]
EAGER_SMALL_DIVISORS = MODULE["small_divisors"]

SMALL_PRIME_PROBES = tuple(primerange(3, 65_537))


class LazyDivisors:
    """Re-iterable old-order divisor sequence with bounded memory."""

    def __init__(self, factors, limit):
        self.items = tuple(sorted(factors.items()))
        self.limit = limit

    def __iter__(self):
        def generate(index, ceiling):
            if index < 0:
                yield 1
                return
            base, exponent = self.items[index]
            power = 1
            for _ in range(exponent + 1):
                if power > ceiling:
                    break
                for value in generate(index - 1, ceiling // power):
                    yield value * power
                power *= base

        yield from generate(len(self.items) - 1, self.limit)


def lazy_small_divisors(factors, limit):
    """Return a re-iterable lazy equivalent of the old divisor list."""
    return LazyDivisors(factors, limit)


def make_prunable_enumerator():
    """Compile a scoped copy with a callback before denominator factoring."""
    assert sha256(GENERIC_SOURCE.read_bytes()).hexdigest() == GENERIC_SHA256
    source = getsource(BASE_ENUMERATE)
    old_signature = (
        "    binary_exponent, fixed=(), absent=(), minima=None, "
        "ordered_fixed=False, repeated_only=False\n"
        "):"
    )
    new_signature = (
        "    binary_exponent, fixed=(), absent=(), minima=None, "
        "ordered_fixed=False, repeated_only=False, denominator_prune=None\n"
        "):"
    )
    hook_point = (
        "        if budget == 0 or any(residual.denominator % base == 0 for base in bases):\n"
        "            return\n\n"
        "        denominator_factors = certified_factors(residual.denominator)"
    )
    hooked = (
        "        if budget == 0 or any(residual.denominator % base == 0 for base in bases):\n"
        "            return\n\n"
        "        if denominator_prune is not None and denominator_prune(\n"
        "            residual.denominator, budget, (*fixed, *rows)\n"
        "        ):\n"
        "            return\n\n"
        "        denominator_factors = certified_factors(residual.denominator)"
    )
    assert source.count(old_signature) == 1
    assert source.count(hook_point) == 1
    source = source.replace(old_signature, new_signature).replace(hook_point, hooked)
    namespace = BASE_ENUMERATE.__globals__
    exec(compile(source, "<scoped-support-enumerator>", "exec"), namespace)
    return namespace["enumerate_unitary_perfect_numbers"]


ENUMERATE = make_prunable_enumerator()

# This scoped process alone uses lazy divisor generation.  The checked-in
# source enumerator keeps its pinned bytes and eager helper.
ENUMERATE.__globals__["small_divisors"] = lazy_small_divisors


def split_prime_support(blocks, probe):
    """Split blocks by the complete prime support shared with ``probe``."""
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


def denominator_support_blocks(value, accepted_rows):
    """Return certified pairwise-coprime nontrivial denominator blocks."""
    blocks = [value]
    for probe in (*SMALL_PRIME_PROBES, *(row + 1 for row in accepted_rows)):
        blocks = split_prime_support(blocks, probe)
    return tuple(blocks)


class SupportPruner:
    def __init__(self, verbose=True):
        self.calls = 0
        self.prunes = 0
        self.verbose = verbose

    def __call__(self, denominator, budget, accepted_rows):
        self.calls += 1
        blocks = denominator_support_blocks(denominator, accepted_rows)
        if len(blocks) <= budget:
            return False
        self.prunes += 1
        if self.verbose:
            print(
                f"support prune: {len(blocks)} blocks > budget {budget}; "
                f"denominator={denominator}",
                flush=True,
            )
        return True


def selftest():
    for factors, limit in (
        ({3: 4, 5: 2, 11: 1}, 10_000),
        ({3: 8, 29: 2, 227: 1, 683: 1}, 10**8),
    ):
        assert tuple(lazy_small_divisors(factors, limit)) == tuple(
            EAGER_SMALL_DIVISORS(factors, limit)
        )
        reusable = lazy_small_divisors(factors, limit)
        assert tuple(reusable) == tuple(reusable)

    # Compare the scoped lazy traversal with an independently loaded eager
    # enumerator on every fully exhausted small exponent.
    total_prunes = 0
    for exponent in (*range(1, 16), 17, 19, 21):
        eager_solutions, eager_states = REFERENCE_ENUMERATE(exponent)
        pruner = SupportPruner(verbose=False)
        lazy_solutions, lazy_states = ENUMERATE(
            exponent, denominator_prune=pruner,
        )
        assert lazy_solutions == eager_solutions
        assert lazy_states == eager_states
        total_prunes += pruner.prunes
    assert total_prunes > 0

    checkpoint = run_path(str(DIRECTORY / "erdos1052-a55-simple5-partial-checkpoint.py"))
    blocks = denominator_support_blocks(checkpoint["DENOMINATOR"], checkpoint["PREFIX"])
    assert len(blocks) >= 19
    assert len(blocks) > 18
    print(f"support-prune self-test passed; checkpoint blocks={len(blocks)}")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("case", choices=(*CASES, "selftest"))
    parser.add_argument(
        "--memory-mib", type=int, default=2048,
        help="soft address-space cap for Python only; GP has its own 256M stack",
    )
    arguments = parser.parse_args()
    try:
        if arguments.case == "selftest":
            selftest()
            return
        if arguments.memory_mib <= 0:
            raise ValueError("--memory-mib must be positive")
        soft, hard = getrlimit(RLIMIT_AS)
        requested = arguments.memory_mib * 1024**2
        capped = requested if hard == RLIM_INFINITY else min(requested, hard)
        setrlimit(RLIMIT_AS, (capped, hard))
        print(f"Python address-space soft cap={capped // 1024**2} MiB", flush=True)
        pruner = SupportPruner()
        solutions, states = ENUMERATE(
            55, **CASES[arguments.case], denominator_prune=pruner,
        )
        print(
            f"a=55, {arguments.case}: states={states}, "
            f"support_calls={pruner.calls}, support_prunes={pruner.prunes}, "
            f"solutions={solutions}",
            flush=True,
        )
    finally:
        PARI.close()


if __name__ == "__main__":
    main()
