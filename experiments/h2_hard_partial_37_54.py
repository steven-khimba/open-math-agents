"""Partial-factor collision certificates for the 41 hard H2 pairs, e=37..54.

Run mode downloads candidate factors from the FactorDB API. The saved
certificate is self-contained. Verify mode performs no network access and
checks every product and primality claim locally with PARI/GP.
"""

from __future__ import annotations

import json
import subprocess
import sys
from collections import defaultdict, deque

from h2_hard_partial import (
    CERTIFICATE_VERSION,
    TRIAL_BOUND,
    atomic_write_json,
    over_capacity,
    pari_partial_factor,
)


PAIRS = [
    (151, 37), (223, 37), (619, 37), (743, 37), (823, 37), (1213, 37),
    (797, 40), (1223, 40),
    (277, 41), (313, 41), (617, 41), (619, 41), (1213, 41), (1231, 41),
    (61, 43), (433, 43), (617, 43), (631, 43), (643, 43), (743, 43),
    (751, 43), (1039, 43),
    (271, 46),
    (601, 47), (607, 47), (631, 47), (1201, 47), (1213, 47), (1231, 47),
    (73, 48), (167, 48), (397, 48), (503, 48), (743, 48), (751, 48),
    (1103, 48),
    (313, 53), (571, 53), (643, 53), (761, 53), (1213, 53),
]


def fetch_factordb(n):
    result = subprocess.run(
        ["curl", "-fsS", "--max-time", "30", f"https://factordb.com/api?query={n}"],
        capture_output=True,
        text=True,
        timeout=35,
    )
    if result.returncode != 0:
        raise RuntimeError(f"FactorDB request failed: {result.stderr.strip()[:160]}")
    data = json.loads(result.stdout)
    if not data.get("factors"):
        raise RuntimeError("FactorDB response contains no factors")
    return data


def classify_initial_rows(candidate_factors):
    rows = []
    for factor_text, exponent in candidate_factors:
        factor = int(factor_text)
        strict = pari_partial_factor(factor)
        is_prime = strict == [{"factor": str(factor), "exponent": 1, "is_prime": True}]
        rows.append({"factor": str(factor), "exponent": int(exponent), "is_prime": is_prime})
    return rows


def build_certificate(z, e, source):
    initial = z ** e + 1
    initial_rows = classify_initial_rows(source["factors"])
    product = 1
    for row in initial_rows:
        product *= int(row["factor"]) ** row["exponent"]
    if product != initial:
        raise ValueError(f"candidate initial factorization is wrong for ({z},{e})")

    demand = defaultdict(int)
    work, queued = deque(), set()
    for row in initial_rows:
        p = int(row["factor"])
        if p != 2 and row["is_prime"]:
            demand[p] += row["exponent"]
            if p != z and p not in queued:
                work.append(p)
                queued.add(p)
    processed, steps = set(), []
    bad = over_capacity(demand, z, e)
    while work and not bad:
        payer = work.popleft()
        if payer in processed:
            continue
        processed.add(payer)
        rows = pari_partial_factor(payer + 1)
        steps.append({"payer": str(payer), "n": str(payer + 1), "factors": rows})
        for row in rows:
            q = int(row["factor"])
            if q == 2 or not row["is_prime"]:
                continue
            demand[q] += row["exponent"]
            if q != z and q not in processed and q not in queued:
                work.append(q)
                queued.add(q)
        bad = over_capacity(demand, z, e)

    return {
        "certificate_version": CERTIFICATE_VERSION,
        "z": z,
        "e": e,
        "source": {
            "name": "FactorDB candidate factorization",
            "record_id": source.get("id"),
            "database_status": source.get("status"),
            "accessed": "2026-12-10",
        },
        "trial_bound": TRIAL_BOUND,
        "initial_factors": initial_rows,
        "steps": steps,
        "bad": {str(p): count for p, count in sorted(bad.items())},
        "status": "EXCLUDED" if bad else "UNRESOLVED",
    }


def strict_prime_status(factor, bound):
    rows = pari_partial_factor(factor, bound)
    return rows == [{"factor": str(factor), "exponent": 1, "is_prime": True}]


def verify_certificate(record):
    z, e, bound = int(record["z"]), int(record["e"]), int(record["trial_bound"])
    demand = defaultdict(int)
    reachable = set()
    product = 1
    for row in record["initial_factors"]:
        p, exponent = int(row["factor"]), int(row["exponent"])
        is_prime = strict_prime_status(p, bound)
        if is_prime != bool(row["is_prime"]):
            raise ValueError(f"initial primality flag mismatch for {p}")
        product *= p ** exponent
        if p != 2 and is_prime:
            demand[p] += exponent
            if p != z:
                reachable.add(p)
    if product != z ** e + 1:
        raise ValueError("initial factor product mismatch")

    processed = set()
    for step in record["steps"]:
        payer = int(step["payer"])
        if payer not in reachable or payer in processed or int(step["n"]) != payer + 1:
            raise ValueError(f"invalid successor step at payer {payer}")
        processed.add(payer)
        product = 1
        for row in step["factors"]:
            q, exponent = int(row["factor"]), int(row["exponent"])
            is_prime = strict_prime_status(q, bound)
            if is_prime != bool(row["is_prime"]):
                raise ValueError(f"successor primality flag mismatch for {q}")
            product *= q ** exponent
            if q != 2 and is_prime:
                demand[q] += exponent
                if q != z:
                    reachable.add(q)
        if product != payer + 1:
            raise ValueError(f"successor factor product mismatch for {payer}")
    bad = over_capacity(demand, z, e)
    stored_bad = {int(p): int(count) for p, count in record["bad"].items()}
    if bad != stored_bad:
        raise ValueError("bad-demand witness mismatch")
    expected = "EXCLUDED" if bad else "UNRESOLVED"
    if record["status"] != expected:
        raise ValueError(f"status {record['status']} != {expected}")
    return expected


def run(path):
    records = []
    for z, e in PAIRS:
        source = fetch_factordb(z ** e + 1)
        record = build_certificate(z, e, source)
        records.append(record)
        print(f"({z},{e}): {record['status']} {record['bad']}", flush=True)
        atomic_write_json(path, records)


def verify(path):
    with open(path) as handle:
        records = json.load(handle)
    actual = [(int(record["z"]), int(record["e"])) for record in records]
    if actual != PAIRS:
        raise ValueError("hard-pair coverage or order mismatch")
    counts = defaultdict(int)
    for record in records:
        counts[verify_certificate(record)] += 1
    print(f"VERIFY OK: {dict(counts)}")


if __name__ == "__main__":
    if sys.argv[1] == "run":
        run(sys.argv[2])
    elif sys.argv[1] == "verify":
        verify(sys.argv[2])
    else:
        raise SystemExit("usage: h2_hard_partial_37_54.py run|verify OUTFILE")
