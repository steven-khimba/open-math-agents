"""New divisor-progression exclusions for the open 3^11 and 3^13 phases.

The earlier probe file ``h2_3e11_13_probe.py`` excluded every binary exponent
``1 <= a <= 256`` and every phase in ``T`` except ``{1, 3}`` for ``e = 11``
and every phase in ``T`` except ``{3}`` for ``e = 13``.  The phases
``t = 0, 1, 3`` for ``e = 11`` and ``t = 0`` for ``e = 13`` are therefore
still open as infinite classes, and no divisor-progression ledger existed for
them.  Phase ``t = 1`` for ``e = 13`` is already excluded by the phase
witness, so it is not repeated here; phase ``t = 3`` for ``e = 13`` has an
extensive existing divisor ladder and is deliberately left untouched.

For a fixed phase ``t`` and an odd prime ``d``, any prime ``q`` with

    q | 2^(2^t * d) + 1

is a compulsory simple binary seed root whenever ``d | u`` in ``a = 2^t u``
with ``u`` odd, because ``u/d`` is odd and so ``2^a = -1 (mod q)``.  If the
exact forced-successor closure of ``q`` together with the fixed ``3^e + 1``
core demands some simple prime twice (or demands too many copies of 3), the
whole progression ``a = 2^t d m`` with ``m`` odd is excluded.

The bounded search below only discovers roots ``q = 2^(t+1) d k + 1``.  It is
not trusted: every root's primality, the modular relation, every successor
edge and the whole collision are re-checked by the existing independent
verifier ``h2_fermat_partial_collisions.verify`` before a record is kept.

Usage:
    python3 -B experiments/h2_3e11_3e13_new_progressions.py
    python3 -B experiments/h2_fermat_partial_collisions.py \
        experiments/reports/h2_3e11_3e13_new_progressions.json
"""

import json
from pathlib import Path
import sys

from sympy import isprime, primerange

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "experiments"))

from h2_fermat_partial_collisions import verify, witness  # noqa: E402
from h2_fixed_repeated_scan import factors  # noqa: E402


LEDGER = ROOT / "experiments/reports/h2_3e11_3e13_new_progressions.json"

# Genuinely open (repeated exponent, dyadic phase) pairs.  Every phase here
# is outside the phase-witness table T, or one of the two phases left open by
# it for e = 11; neither has an existing divisor-progression ledger.
TARGETS = ((11, 0), (11, 1), (11, 3), (13, 0))
D_MAX = 1000
K_LIMIT = 3000
ROOTS_TRIED = 6
TIMEOUT = 1.0

# The phase witness excludes these pairs already; the assertion below makes
# sure this ledger never silently duplicates that earlier work.
EXCLUDED_PHASES = {(11, t) for t in (4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 15,
                                     16, 17, 18, 19, 21, 23, 25, 26, 27, 28,
                                     29, 30, 31, 32, 36, 37, 38, 39, 40, 42,
                                     43, 48, 52, 55, 58, 61, 62, 63, 64)}
EXCLUDED_PHASES |= {(13, t) for t in (1, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13,
                                      15, 16, 17, 18, 19, 21, 23, 25, 26,
                                      27, 28, 29, 30, 31, 32, 36, 37, 38,
                                      39, 40, 42, 43, 48, 52, 55, 58, 61,
                                      62, 63, 64)}


def discovered_roots(divisor, phase):
    """Yield confirmed prime divisors q of 2^(2^phase * divisor) + 1."""
    exponent = (1 << phase) * divisor
    found = 0
    for k in range(1, K_LIMIT + 1):
        root = (2 * exponent) * k + 1
        if not isprime(root) or pow(2, exponent, root) != root - 1:
            continue
        yield root
        found += 1
        if found == ROOTS_TRIED:
            return


def build_and_verify():
    records = []
    for exponent, phase in TARGETS:
        assert (exponent, phase) not in EXCLUDED_PHASES
        for divisor in primerange(3, D_MAX + 1):
            for root in discovered_roots(divisor, phase):
                assert factors(root, TIMEOUT) == {root: 1}
                record = witness(exponent, phase, [root], TIMEOUT,
                                 odd_divisor=divisor)
                if record is None:
                    continue
                try:
                    verify(record)
                except (AssertionError, ValueError):
                    continue
                records.append(record)
                break

    keys = {(r["e"], r["phase"], r["odd_divisor"]) for r in records}
    assert len(keys) == len(records)
    assert all((r["e"], r["phase"]) in TARGETS for r in records)
    return records


def main():
    records = build_and_verify()
    LEDGER.write_text(json.dumps(records, indent=1) + "\n")

    counts = {}
    for exponent, phase in TARGETS:
        counts[f"e={exponent},t={phase}"] = sum(
            r["e"] == exponent and r["phase"] == phase for r in records
        )
    print(f"Verified and wrote {len(records)} new progression certificates.")
    print("Counts by phase:", counts)
    print(f"Ledger: {LEDGER.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
