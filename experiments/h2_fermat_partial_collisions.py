"""Find and independently replay partial successor collisions at Fermat phases.

Only factors used by a witness need to be prime. A large unfactored
cofactor can be left alone without weakening a witnessed collision.
"""
import argparse
from collections import Counter, defaultdict, deque
from functools import lru_cache
import json
from pathlib import Path
import re

from sympy import factorint, isprime

from h2_fixed_repeated_scan import FactorisationIncomplete, factors


def catalogue(html, maximum):
    stages = defaultdict(set)
    for row in re.findall(r"<tr[^>]*>(.*?)</tr>", html, re.I | re.S):
        cells = re.findall(r"<td[^>]*>(.*?)</td>", row, re.I | re.S)
        fields = [re.sub(r"<[^>]+>", "", cell).strip() for cell in cells[:3]]
        if len(fields) == 3 and all(value.isdecimal() for value in fields):
            stage, coefficient, shift = map(int, fields)
            if stage <= maximum:
                stages[stage].add(coefficient * 2**shift + 1)
    return stages


@lru_cache(maxsize=16384)
def partial(value, timeout):
    if value.bit_length() <= 100:
        try:
            return tuple(factors(value, timeout).items())
        except FactorisationIncomplete:
            pass
    return tuple(
        (int(p), int(k)) for p, k in factorint(value, limit=500).items()
        if p != 2 and isprime(p)
    )


def witness(e, phase, seeds, timeout, *, odd_divisor=1):
    demand = Counter(seeds)
    pending = deque([3, *seeds])
    seen = set(pending)
    edges = []
    while pending:
        source = pending.popleft()
        value = 3**e + 1 if source == 3 else source + 1
        for p, k in partial(value, timeout):
            if p == 2:
                continue
            edges.append([source, p, k])
            demand[p] += k
            if demand[p] > (e if p == 3 else 1):
                return {"e": e, "phase": phase, "seeds": seeds,
                        "odd_divisor": odd_divisor, "edges": edges, "collision": p}
            if p not in seen:
                seen.add(p)
                pending.append(p)
    return None


def verify(record):
    e, t = record["e"], record["phase"]
    odd_divisor = record.get("odd_divisor", 1)
    seeds = record["seeds"]
    assert e >= 2 and t >= 0 and seeds and len(seeds) == len(set(seeds))
    assert odd_divisor > 0 and odd_divisor % 2 == 1
    for p in seeds:
        assert p > 3 and factors(p, 30) == {p: 1}
        assert pow(2, odd_divisor << t, p) == p - 1
    demand = Counter(seeds)
    seen = set()
    for source, target, weight in record["edges"]:
        assert source == 3 or demand[source] > 0
        assert target >= 3 and weight > 0
        assert factors(target, 30) == {target: 1}
        assert (source, target) not in seen
        value = 3**e + 1 if source == 3 else source + 1
        assert value % target**weight == 0
        seen.add((source, target))
        demand[target] += weight
    target = record["collision"]
    assert demand[target] > (e if target == 3 else 1)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--scan", type=int, help="largest Fermat index to scan")
    parser.add_argument("--catalogue", type=Path, help="Fermat Search HTML input")
    parser.add_argument("--exponent", type=int, default=19)
    parser.add_argument("--timeout", type=float, default=0.5)
    parser.add_argument("ledger", type=Path)
    args = parser.parse_args()
    if args.scan is None:
        records = json.loads(args.ledger.read_text())
        assert len({(row["e"], row["phase"], row.get("odd_divisor", 1))
                    for row in records}) == len(records)
        for record in records:
            verify(record)
        print(f"Verified {len(records)} index certificates")
        return
    if args.scan < 5 or args.exponent < 2 or args.timeout <= 0 or args.catalogue is None:
        parser.error("require catalogue, scan >= 5, exponent >= 2 and positive timeout")
    stages = catalogue(args.catalogue.read_text(encoding="latin1"), args.scan)
    assert 641 in stages[5] and 6700417 in stages[5]
    records = []
    for t, primes in sorted(stages.items()):
        candidates = sorted(primes)
        kept = []
        for p in candidates:
            try:
                if factors(p, 2) == {p: 1} and pow(2, 1 << t, p) == p - 1:
                    kept.append(p)
            except FactorisationIncomplete:
                continue
        groups = [[p] for p in kept]
        if len(kept) > 1:
            groups.append(kept)
        record = None
        for seeds in groups:
            candidate = witness(args.exponent, t, seeds, args.timeout)
            if candidate is None:
                continue
            try:
                verify(candidate)
            except FactorisationIncomplete:
                continue
            record = candidate
            break
        if record:
            records.append(record)
            print(f"t={t} EXCLUDED via {record['collision']}", flush=True)
        else:
            print(f"t={t} unresolved with {len(kept)} certified roots", flush=True)
    args.ledger.write_text(json.dumps(records, indent=1) + "\n")
    print(f"Verified {len(records)} of {len(stages)} catalogue indices")


if __name__ == "__main__":
    main()
