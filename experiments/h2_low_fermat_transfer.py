"""Transfer known Fermat roots and certified successor factors to 3^11 and 3^13."""

from collections import defaultdict
from functools import lru_cache
import argparse
import json
from pathlib import Path
import h2_fermat_partial_collisions as ledger
from h2_3e19_fermat_replay import ROWS

REPORTS = Path(__file__).parent / "reports"


def discover(catalogue, timeout):
    stages = ledger.catalogue(catalogue.read_text(encoding="latin1"), 512)
    known = defaultdict(dict)
    # Two factors of q+1 found by PARI with a 128 MB stack. Their
    # divisibilities and primality are independently checked in verify.
    known[1014636747094880794614972066871046493126084253283324393917775873 + 1].update(
        {6851147870869949010117605143: 1, 10078762476934897715454516788797: 1}
    )
    for record in json.loads((REPORTS / "h2_3e19_fermat_512.json").read_text()):
        stages[record["phase"]].update(record["seeds"])
        for a, p, k in record["edges"]:
            if a != 3:
                known[a + 1][p] = k
    for t, p, _ in ROWS:
        if t >= 4:
            stages[t].add(p)
    original = ledger.partial

    @lru_cache(None)
    def extended(n, timeout):
        odd = n // (n & -n)
        factors = dict(known[n])
        factors.update(original(odd, timeout))
        remaining = odd
        for p, k in factors.items():
            assert remaining % p**k == 0
            remaining //= p**k
        if remaining > 1:
            try:
                for p, k in ledger.factors(remaining, timeout).items():
                    factors[p] = factors.get(p, 0) + k
            except ledger.FactorisationIncomplete:
                pass
        return sorted(factors.items())

    ledger.partial = extended
    results = []
    for t, roots in sorted(stages.items()):
        if t < 4:
            continue
        valid = [
            p for p in sorted(roots) if ledger.isprime(p) and pow(2, 1 << t, p) == p - 1
        ]
        for e in [11, 13]:
            for group in [[p] for p in valid] + ([valid] if len(valid) > 1 else []):
                r = ledger.witness(e, t, group, timeout)
                if r:
                    ledger.verify(r)
                    results.append(r)
                    break
            else:
                print("unresolved", e, t, flush=True)
    ledger.partial = original
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--catalogue", type=Path)
    parser.add_argument("--timeout", type=float, default=1)
    args = parser.parse_args()
    if not __debug__:
        raise RuntimeError("Assertions required")
    path = REPORTS / "h2_low_fermat_512.json"
    if args.catalogue:
        records = discover(args.catalogue, args.timeout)
        path.write_text(json.dumps(records, indent=1) + "\n")
    records = json.loads(path.read_text())
    assert len({(r["e"], r["phase"]) for r in records}) == len(records)
    for r in records:
        assert r["e"] in (11, 13) and r["odd_divisor"] == 1 and 4 <= r["phase"] <= 512
        ledger.verify(r)
    for e in [11, 13]:
        stages = {r["phase"] for r in records if r["e"] == e}
        old = {t for t, _, _ in ROWS if t >= 4}
        print(
            e,
            len(stages),
            "verified,",
            len(stages - old),
            "additional,",
            len(set(range(9, 177)) - stages - old),
            "open from 9 to 176",
        )


if __name__ == "__main__":
    main()
