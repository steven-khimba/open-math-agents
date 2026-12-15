"""Generate or check self-contained Lucas and successor divisibility certificates."""

from pathlib import Path
from math import gcd, prod
from collections import Counter, defaultdict
import argparse
import json

REPORTS = Path(__file__).parent / "reports"
ROOTS = REPORTS / "h2_sole_high_roots.txt"
CERT = REPORTS / "h2_sole_high_lucas.json"


# Rechecked low witnesses from erdos1052-sole-core-exponent-phases.py.
BLOCKS = {
    11: {
        4: 51329,
        7: 111489577217,
        8: 15190529,
        9: 1578535964835518545627495431146947018052208210150401,
        10: 42237203863381694192672035203997697,
        3: 17,
        5: 257,
    },
    19: {8: 295667201, 9: 2191178753, 10: 3901455554561, 2: 17, 7: 257},
    41: {
        5: 31468795771145892353,
        6: 93040814849,
        8: 59393,
        10: 133121,
        1: 29,
        2: 137,
        3: 17,
        7: 257,
    },
}
PATHS = {
    11: {2: ((7321, 523), 131), 6: ((316955440822738177,), 251)},
    19: {3: ((563377,), 101), 5: ((151681,), 149), 6: ((36097, 18049), 5)},
    41: {
        4: (
            (31879515457326527173216321, 15939757728663263586608161, 17729415768919),
            5,
        ),
        9: ((218416129,), 5),
    },
}


def verify_low(proven, checked):
    # The nine-base replay forces 5 in the seed for these bases.
    # No other simple prime may be 2 modulo 3, and no row may supply 5.
    excluded = set(checked)
    for z, blocks in BLOCKS.items():
        for t, d in blocks.items():
            if d % 2 != 1 or d % 3 != 2 or pow(z, 1 << t, d) != d - 1:
                raise ValueError((z, t, d))
            excluded.add((z, t))
        for t, (chain, d) in PATHS[z].items():
            if any(p not in proven or p in (2, z) for p in chain):
                raise ValueError(chain)
            if pow(z, 1 << t, chain[0]) != chain[0] - 1:
                raise ValueError(chain)
            if any((p + 1) % q for p, q in zip(chain, chain[1:])):
                raise ValueError(chain)
            if (chain[-1] + 1) % d or d % 2 != 1 or d % 3 != 2 or gcd(d, z) != 1:
                raise ValueError(d)
            excluded.add((z, t))
    # 181 forces both 7 and 13, with 13 also supplying 7. 97 supplies 7 twice.
    if (
        not {181, 97, 13, 7} <= proven
        or (19**2 + 1) % 181
        or 182 % (7 * 13)
        or 14 % 7
        or (19**16 + 1) % 97
        or 98 % 49
    ):
        raise ValueError("base 19")
    excluded.update({(19, 1), (19, 4)})
    for z, end in [(11, 12), (19, 13), (41, 16)]:
        missing = [t for t in range(1, end) if (z, t) not in excluded]
        if missing != ([1] if z == 11 else []):
            raise ValueError((z, missing))


def generate():
    from sympy import factorint

    prime_data = {}

    def certify(p):
        if p == 2 or p in prime_data:
            return
        f = factorint(p - 1)
        for q in f:
            certify(q)
        for g in range(2, p):
            if pow(g, p - 1, p) == 1 and all(
                gcd(pow(g, (p - 1) // q, p) - 1, p) == 1 for q in f
            ):
                prime_data[p] = [p, g, sorted(f.items())]
                return
        raise ValueError(p)

    pairs = defaultdict(list)
    for row in ROOTS.read_text().splitlines():
        z, t, p = map(int, row.split())
        pairs[z, t].append(p)

    def witness(z, t, p):
        if p % 3 == 2:
            return [z, t, p, []]
        seen = {p}
        pending = [p]
        edges = []
        while pending:
            a = pending.pop()
            for q, j in sorted(factorint(a + 1).items()):
                if q == 2 or q == z:
                    continue
                edges.append([a, q, j])
                if q in seen or j >= 2:
                    return [z, t, p, edges]
                seen.add(q)
                pending.append(q)

    records = []
    for (z, t), roots in sorted(pairs.items()):
        candidates = [r for p in roots if (r := witness(z, t, p))]
        row = min(candidates, key=lambda r: (len(r[-1]), r[2]))
        certify(z)
        certify(row[2])
        for _, q, _ in row[-1]:
            certify(q)
        records.append(row)
    for p in [181, 97, 13, 7]:
        certify(p)
    for paths in PATHS.values():
        for chain, _ in paths.values():
            for p in chain:
                certify(p)
    data = [sorted(prime_data.values()), records]
    verify(data)
    CERT.write_text(json.dumps(data, separators=(",", ":")) + "\n")


def verify(data):
    primes, rows = data
    proven = {2}
    for p, g, f in primes:
        if p <= 2 or p in proven or not 1 < g < p or pow(g, p - 1, p) != 1:
            raise ValueError(p)
        if not all(
            q in proven and j > 0 and gcd(pow(g, (p - 1) // q, p) - 1, p) == 1
            for q, j in f
        ):
            raise ValueError((p, g))
        if prod(q**j for q, j in f) != p - 1:
            raise ValueError(f)
        proven.add(p)
    checked = set()
    counts = Counter()
    for z, t, p, edges in rows:
        if (
            z not in proven
            or z <= 3
            or not 9 <= t <= 60
            or p not in proven
            or p <= 3
            or pow(z, 1 << t, p) != p - 1
        ):
            raise ValueError((z, t, p))
        if (z, t) in checked:
            raise ValueError("repeated phase")
        checked.add((z, t))
        if p % 3 == 2:
            counts["residue"] += 1
            continue
        supplied = Counter({p: 1})
        used = set()
        for a, q, j in edges:
            if not (
                supplied[a]
                and q in proven
                and q not in (2, z)
                and j > 0
                and (a + 1) % q**j == 0
                and (a, q) not in used
            ):
                raise ValueError((a, q, j))
            used.add((a, q))
            supplied[q] += j
        if max(supplied.values()) <= 1:
            raise ValueError((z, t))
        counts["collision"] += 1
    verify_low(proven, checked)
    expected = {
        tuple(map(int, line.split()[:2])) for line in ROOTS.read_text().splitlines()
    }
    if checked != expected or len(checked) != 127:
        raise ValueError("missing phases")
    print(
        len(proven) - 1, "Lucas proofs,", len(checked), "distinct pairs,", dict(counts)
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--generate", action="store_true")
    if parser.parse_args().generate:
        generate()
    verify(json.loads(CERT.read_text()))
