"""Independent replay of an A402459 root and orbit certificate."""

import argparse
from collections import Counter
from functools import cache
import gzip
from hashlib import sha256
import json
from math import gcd, isqrt
from pathlib import Path
import subprocess


# Sorenson and Webster, arXiv:1509.00864, Theorem 1.1.
FIRST_TWELVE_PRIMES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
FIRST_TWELVE_PSEUDOPRIME = 318665857834031151167461


def require(condition, context):
    if not condition:
        raise ValueError(context)


def read_text(path):
    if path.suffix == ".gz":
        return gzip.open(path, "rt", encoding="utf-8")
    return path.open(encoding="utf-8")


def strong_prime_test(n):
    if n in FIRST_TWELVE_PRIMES:
        return True
    if n < 2 or n % 2 == 0:
        return False
    odd = n - 1
    power = 0
    while odd % 2 == 0:
        odd //= 2
        power += 1
    for base in FIRST_TWELVE_PRIMES:
        value = pow(base, odd, n)
        if value in (1, n - 1):
            continue
        for _ in range(power - 1):
            value = value * value % n
            if value == n - 1:
                break
        else:
            return False
    return True


def verify_primes(primes):
    large = []
    for p in sorted(primes):
        if p >= FIRST_TWELVE_PSEUDOPRIME:
            large.append(p)
        else:
            require(strong_prime_test(p), ("composite factor", p))
    print("deterministic Miller–Rabin primes", len(primes) - len(large), flush=True)
    print("APRCL primes to check", len(large), flush=True)
    for offset in range(0, len(large), 512):
        batch = large[offset:offset + 512]
        script = "\n".join(f'print({p}," ",isprime({p},2))' for p in batch)
        proc = subprocess.run(["gp", "-fq"], input=script + "\n", text=True,
                              capture_output=True, check=True)
        require(not proc.stderr.strip(), proc.stderr)
        require(proc.stdout.splitlines() == [f"{p} 1" for p in batch],
                ("unexpected APRCL results", offset, proc.stdout))


def ternary_width(n):
    length = 0
    while n:
        n, digit = divmod(n, 3)
        require(digit != 2, "square has ternary digit 2")
        length += 1
    return length


def read_factors(factors, coefficient, primes):
    product = 1
    divisor_character_sum = 1
    distinct = set()
    for p, e in factors:
        require(type(p) is int and type(e) is int and p > 2 and p % 2 and e > 0
                and p not in distinct, ("invalid prime-power block", p, e))
        distinct.add(p)
        product *= p ** e
        character = 1 if p % 8 in (1, 3) else -1
        divisor_character_sum *= sum(character ** j for j in range(e + 1))
    require(product == coefficient, ("incorrect factor product", coefficient, factors))
    primes.update(distinct)
    return 2 * divisor_character_sum


@cache
def orbit_excludes_one(u, v, modulus):
    start = (u, v)
    while True:
        if u == 1:
            return False
        u, v = (-u - 4 * v) % modulus, (2 * u - v) % modulus
        if (u, v) == start:
            return True


def replay(certificate, exact_width=False):
    roots = []
    primes = set()
    counts = Counter()
    with read_text(certificate) as table:
        header = json.loads(next(table))
        lower = 1
        width = None
        if exact_width:
            width = header["width"]
            require(type(width) is int and width > 0, ("invalid width", width))
            lower = isqrt(3 ** (width - 1) - 1) + 1
            bound = isqrt((3 ** width - 1) // 2)
            require((lower, bound) == (header["lower"], header["upper"]),
                    ("incorrect interval for exact width", width, header))
        else:
            bound = header["bound"]
        require(type(bound) is int and bound >= 1, ("invalid bound", bound))
        for number, line in enumerate(table, 2):
            b, c, factors, pairs = json.loads(line)
            require(type(b) is int and lower <= b <= bound and b % 3
                    and (not roots or roots[-1] < b), ("invalid root", number, b))
            roots.append(b)
            square = b * b
            digits = ternary_width(square)
            require(width is None or digits == width, ("wrong width", b, digits, width))
            require(type(c) is int and c == 2 * square + 3 ** digits,
                    ("incorrect coefficient", number, b, c))
            expected = read_factors(factors, c, primes)
            require(expected == len(pairs), ("incorrect norm count", b, expected, len(pairs)))
            seen = set()
            for u, v, modulus in pairs:
                require(type(u) is int and type(v) is int and (u, v) not in seen
                        and u * u + 2 * v * v == c, ("invalid norm pair", b, u, v))
                seen.add((u, v))
                require(type(modulus) is int and modulus > 1 and gcd(modulus, 9) == 1,
                        ("invalid orbit modulus", b, u, v, modulus))
                require(orbit_excludes_one(u % modulus, v % modulus, modulus),
                        ("orbit reaches one", b, u, v, modulus))
            counts["empty_norm" if not pairs else "excluded_orbit"] += 1
            counts["signed_norm_pairs"] += len(pairs)
    require(len(roots) == header["root_count"], ("wrong root count", header, len(roots)))
    print("certificate rows replayed", len(roots), dict(counts), flush=True)
    return header, roots, primes


def incremental_key(root, bound):
    key = 0
    while bound:
        root, digit = divmod(root, 3)
        key = key * 3 + digit
        bound //= 3
    return key


def paired_key(root, bound):
    modulus = 3
    suffix = root * root // 3
    digits = []
    while True:
        residue = root % modulus
        if modulus + min(residue, modulus - residue) > bound:
            return digits, root % 3
        suffix, digit = divmod(suffix, 3)
        digits.append(digit)
        modulus *= 3


def check_stream(header, roots, scanner_order):
    if scanner_order == "exact-width":
        ordered = roots
        expected = header["root_sha256"]
    else:
        key = {"incremental": incremental_key, "paired": paired_key}[scanner_order]
        ordered = sorted(roots, key=lambda b: key(b, header["bound"]))
        expected = header["root_output_sha256"]
    raw = "".join(f"{b}\n" for b in ordered).encode()
    digest = sha256(raw).hexdigest()
    require(digest == expected, ("root stream digest mismatch", digest))
    print("reconstructed root stream SHA-256", digest, flush=True)


def check_previous(roots, previous):
    with read_text(previous) as table:
        header = json.loads(next(table))
        previous_roots = [json.loads(line)[0] for line in table]
    require(len(previous_roots) == header["root_count"], ("short previous root list", previous))
    require(previous_roots == [b for b in roots if b <= header["bound"]],
            ("disagreement with previous bound", header["bound"]))
    print("agrees with previous bound", header["bound"], len(previous_roots), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificate", type=Path)
    parser.add_argument("--scanner-order", required=True, choices=("incremental", "paired", "exact-width"))
    parser.add_argument("--scanner", type=Path)
    parser.add_argument("--independent-roots", type=Path)
    parser.add_argument("--previous", type=Path)
    args = parser.parse_args()
    if args.previous and args.scanner_order == "exact-width":
        parser.error("--previous requires a certificate covering the roots from 1")
    header, roots, primes = replay(args.certificate, exact_width=args.scanner_order == "exact-width")
    check_stream(header, roots, args.scanner_order)
    if args.scanner:
        digest = sha256(args.scanner.read_bytes()).hexdigest()
        require(digest == header["scanner_sha256"], ("scanner digest mismatch", digest))
        print("scanner executable SHA-256", digest, flush=True)
    if args.independent_roots:
        with read_text(args.independent_roots) as root_file:
            independent = sorted(map(int, root_file))
        require(independent == roots, ("independent scan mismatch", len(independent)))
        print("agrees with independent enumeration", len(independent), flush=True)
    if args.previous:
        check_previous(roots, args.previous)
    verify_primes(primes)
    print("PASS", len(roots), "roots and", len(primes), "distinct prime factors", flush=True)


if __name__ == "__main__":
    main()
