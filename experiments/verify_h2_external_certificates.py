"""Independently replay Hargrave v6 P4--P8 structural certificates.

Usage:
    python3 -B experiments/verify_h2_external_certificates.py /path/to/erdos1052-v6.zip

The verifier reads certificate JSON lines directly from the archive and
checks primality, divisibility paths, collisions, repeated-prime overflow,
and the exact closed-configuration identity.  It does not import the
archive's verifier.
"""

import json
import sys
import zipfile
from collections import Counter

from sympy import isprime


CERTIFICATES = (
    "proofs/p4/cert_p4_fermat.jsonl",
    "proofs/p4/cert_p4_finite.jsonl",
    "proofs/p4/cert_p4_scan.jsonl",
    "proofs/p5to8/cert_p5_finite.jsonl",
    "proofs/p5to8/cert_p5_scan.jsonl",
    "proofs/p5to8/cert_p6_fermat.jsonl",
    "proofs/p5to8/cert_p6_scan.jsonl",
    "proofs/p5to8/cert_p7_finite.jsonl",
    "proofs/p5to8/cert_p7_scan.jsonl",
    "proofs/p5to8/cert_p8_fermat.jsonl",
    "proofs/p5to8/cert_p8_scan.jsonl",
)


def path_last(z, e, a, path):
    if path[0] == "K":
        value = z**e + 1
    elif path[0] == "A" and a:
        value = 2**a + 1
    else:
        return None

    for prime in path[1:]:
        if prime in (2, z) or not isprime(prime) or value % prime:
            return None
        value = prime + 1
    return value


def check_certificate(cert):
    z, e, a = cert["z"], cert["e"], cert["a"]

    if cert["status"] == "DEAD" and cert["kind"] == "collision":
        repeated = cert["r"]
        first, second = cert["paths"]
        first_value = path_last(z, e, a, first)
        second_value = path_last(z, e, a, second)
        if not isprime(repeated) or repeated in (2, z):
            return False
        if first_value is None or second_value is None:
            return False
        if first == second:
            return first_value % repeated**2 == 0
        return first_value % repeated == 0 and second_value % repeated == 0

    if cert["status"] == "DEAD" and cert["kind"] == "z-overflow":
        sources = cert["sources"]
        paths = [tuple(source["path"]) for source in sources]
        if len(set(paths)) != len(paths):
            return False
        if sum(source["vz"] for source in sources) <= e:
            return False
        for source in sources:
            value = path_last(z, e, a, source["path"])
            if value is None or value % z ** source["vz"]:
                return False
        return True

    left = z**e + 1
    if a:
        left *= 2**a + 1
    right = 2 ** cert["u"] * z ** cert["v"]
    for prime in cert["C"]:
        if prime in (2, z) or not isprime(prime):
            return False
        left *= prime + 1
        right *= prime
    if left != right:
        return False
    if cert["status"] == "DEAD":
        return a is None and (
            cert["v"] == e
            or 2 ** cert["u"] >= 2 * z ** (e - cert["v"])
        )
    return cert["status"] == "CLOSED"


def main():
    if len(sys.argv) != 2:
        raise SystemExit(f"usage: {sys.argv[0]} erdos1052-v6.zip")

    counts = Counter()
    failures = []
    with zipfile.ZipFile(sys.argv[1]) as archive:
        for name in CERTIFICATES:
            with archive.open(name) as certificate_file:
                for line_number, raw_line in enumerate(certificate_file, 1):
                    cert = json.loads(raw_line)
                    counts[(name.rsplit("/", 1)[-1], cert["status"])] += 1
                    if not check_certificate(cert):
                        failures.append((name, line_number))

    for (name, status), count in sorted(counts.items()):
        print(f"{name:28} {status:7} {count}")
    total = sum(counts.values())
    print(f"checked {total} certificate lines, {len(failures)} failed")
    if failures:
        for name, line_number in failures[:20]:
            print(f"FAILED {name}:{line_number}")
        raise SystemExit(1)


if __name__ == "__main__":
    main()
