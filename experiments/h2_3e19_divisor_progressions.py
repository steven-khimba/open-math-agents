"""Find 3^19 exclusions for an odd divisor of the binary exponent."""
import argparse
import json
from pathlib import Path

from sympy import primerange

from h2_fermat_partial_collisions import verify, witness
from h2_fixed_repeated_scan import FactorisationIncomplete, factors


# A previously recorded seed prime used solely as a discovery hint.
KNOWN_ROOTS = {(0, 199): 267823007376498379256993682056860433753700498963798805883563}


def candidate_roots(t, divisor, primes, maximum):
    a = divisor << t
    roots = {17} if t == 2 else set()
    if (t, divisor) in KNOWN_ROOTS:
        roots.add(KNOWN_ROOTS[t, divisor])
    for r in range(2 * a + 1, maximum + 1, 2 * a):
        if r in primes and pow(2, a, r) == r - 1:
            roots.add(r)
    if a <= 800:
        try:
            roots.update(p for p in factors(2**a + 1, 1) if p > 3)
        except FactorisationIncomplete:
            pass
    return sorted(roots)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--max-divisor", type=int, default=199)
    parser.add_argument("--max-root", type=int, default=2_000_000)
    args = parser.parse_args()
    primes = set(primerange(2, args.max_root + 1))
    records = []
    for t in (0, 2):
        divisors = list(primerange(3, args.max_divisor + 1))
        if t == 0 and args.max_divisor >= 9:
            divisors.append(9)
        for divisor in sorted(divisors):
            roots = candidate_roots(t, divisor, primes, args.max_root)
            if not roots:
                continue
            record = witness(19, t, roots, 0.3, odd_divisor=divisor)
            if record:
                verify(record)
                records.append(record)
                print(f"t={t} divisor={divisor} EXCLUDED via {record['collision']}",
                      flush=True)
    args.output.write_text(json.dumps(records, indent=1) + "\n")
    print(f"Verified {len(records)} odd-divisor progressions")


if __name__ == "__main__":
    main()
