"""Screen one repeated odd prime power with no width or component bound.

A simple odd prime in a solution must receive a factor from the binary
component, the repeated component, or a strictly larger simple prime.
Following suppliers upwards in finite support proves that the entire
simple support is forced by the first two components and their successors.
"""
import argparse
from collections import Counter
from functools import lru_cache
from math import prod
import re
import subprocess

from sympy import cyclotomic_poly, divisors, factorint


class FactorisationIncomplete(Exception):
    pass


@lru_cache(maxsize=16384)
def factors(n, timeout):
    if n < 10**12:
        return {int(p): int(k) for p, k in factorint(n).items()}
    # PARI's isprime proves primality before any factor takes part in a witness.
    code = (
        f"v=factor({n}); "
        'if(vecprod(vector(matsize(v)[1],i,isprime(v[i,1])))==1,print(v)); quit\n'
    )
    command = ["gp", "-q"]
    if n.bit_length() >= 512:
        # PARI's default stack is too small for some large primality proofs.
        command.extend(("-s", "64M"))
    try:
        result = subprocess.run(
            command, input=code, capture_output=True, check=True,
            text=True, timeout=timeout,
        )
    except (subprocess.TimeoutExpired, subprocess.CalledProcessError) as exc:
        raise FactorisationIncomplete(n) from exc
    entries = re.findall(r"(\d+)\s*,\s*(\d+)", result.stdout)
    out = {int(p): int(k) for p, k in entries}
    if not out or prod(p**k for p, k in out.items()) != n:
        raise FactorisationIncomplete(n)
    return out


def chase(z, e, a, timeout):
    demand = Counter()
    seen = {z}
    seed_parts = [
        int(cyclotomic_poly(d, 2))
        for d in divisors(2 * a)
        if a % d
    ]
    assert prod(seed_parts) == 2**a + 1
    work = [z**e + 1, *seed_parts]
    while work:
        value = work.pop()
        try:
            row = factors(value, timeout)
        except FactorisationIncomplete as exc:
            return "INCOMPLETE", str(exc)
        for q, k in row.items():
            demand[q] += k
            capacity = a + 1 if q == 2 else e if q == z else 1
            if demand[q] > capacity:
                return "EXCLUDED", f"valuation at {q} exceeds {capacity}"
            if q != 2 and q not in seen:
                seen.add(q)
                work.append(q + 1)
    if demand[z] != e or demand[2] != a + 1:
        return "EXCLUDED", f"v_{z}={demand[z]}, v_2={demand[2]}"
    odd_simple = seen - {z}
    n = 2**a * z**e * prod(odd_simple)
    assert (2**a + 1) * (z**e + 1) * prod(p + 1 for p in odd_simple) == 2 * n
    return "SOLUTION", str(n)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("z", type=int)
    parser.add_argument("e", type=int)
    parser.add_argument("first_a", type=int)
    parser.add_argument("last_a", type=int)
    parser.add_argument("--timeout", type=float, default=5)
    args = parser.parse_args()
    z, e = args.z, args.e
    if z < 3 or factors(z, args.timeout) != {z: 1} or e < 2:
        parser.error("require an odd prime z and e >= 2")
    if not 1 <= args.first_a <= args.last_a or args.timeout <= 0:
        parser.error("require a positive ascending range and timeout")
    assert chase(3, 2, 1, args.timeout) == ("SOLUTION", "90")
    assert chase(5, 4, 18, args.timeout) == ("SOLUTION", "146361946186458562560000")
    counts = Counter()
    for a in range(args.first_a, args.last_a + 1):
        status, witness = chase(z, e, a, args.timeout)
        counts[status] += 1
        print(f"a={a} {status} {witness}", flush=True)
    print(dict(counts))


if __name__ == "__main__":
    main()
