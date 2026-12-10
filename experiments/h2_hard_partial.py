"""Independent partial-factor certificates for the 15 hard H2 pairs.

FactorDB is used only as a source of candidate initial factorizations. Every
product and every claimed prime is checked locally with PARI/GP `isprime`.
Successors are partially factored with PARI `factor(n, 10^7)`. Only factors
that `isprime` proves prime contribute demand. A demand above one at a simple
prime excludes the pair without requiring the remaining cofactors.
"""

from __future__ import annotations

import json
import os
import re
import subprocess
import sys
import tempfile
from collections import defaultdict, deque


TRIAL_BOUND = 10 ** 7
CERTIFICATE_VERSION = 1


# FactorDB API records accessed 2026-12-10. Candidate factors are independently
# checked below, so neither the database's status nor its primality labels are
# trusted by the certificate.
INITIAL_FACTORS = {
    (853, 29): (1100000000008687371, {2: 1, 7: 1, 61: 1,
        2183737621839072629078607882915263443: 1,
        5331673875479069428899340482079386545234059747: 1}),
    (661, 31): (1100000000008496028, {2: 1, 331: 1, 168573661: 1,
        9747028646459676873941730379271: 1,
        2453156716825937057443522883005081608372411671: 1}),
    (1063, 31): (1100000000010110281, {2: 3, 7: 1, 19: 1,
        4574468892151: 1, 2709655235891959755376275848683339591: 1,
        503888975856092721672988917530158746536887: 1}),
    (227, 32): (1100000000008154304, {2: 1,
        2378592268927925376374861607937: 1,
        519370683294817595326187835153905204656940353: 1}),
    (337, 32): (1100000000008292780, {2: 1,
        252179709722456219014554277905780097: 1,
        1518506627515005352840292960397533187776429953: 1}),
    (379, 32): (1100000000008348319, {2: 1, 389303617: 1,
        16670116644235121370025329527233: 1,
        2530449332985997994921433977259731994605761: 1}),
    (509, 32): (1100000000007593041, {2: 1, 7957037377: 1,
        1334528726781276518093057272001: 1,
        19402590341583623872759271222606307712855565633: 1}),
    (541, 32): (1100000000007651720, {2: 1,
        43776927476377092968298857640758800193: 1,
        33115949435430989984809352069985314573216441883137: 1}),
    (641, 32): (1100000000008457339, {2: 1,
        2168884115355594539309079138182266267777: 1,
        152121500614160256081164637411288459963155618447233: 1}),
    (787, 32): (1100000000009426433, {2: 1, 6010440769: 1,
        338383401277676685041163457: 1,
        115304449510891873749262693651100806660831206733778630977: 1}),
    (967, 32): (1100000000009185999, {2: 1, 19554881: 1,
        5483798597549086175327953631086397914817: 1,
        1593237432394202922281393396640229379391532724353: 1}),
    (1163, 32): (1100000000010803826, {2: 1, 12803137: 1, 12953921: 1,
        1883069316390425041484943937: 1,
        200880107431112175536845158135140650875964154554402878209: 1}),
    (1201, 32): (1100000000012347915, {2: 1,
        175527934042117994664658483884920430661867801034162386865636772884131428018830469370115773797139201: 1}),
    (1217, 32): (1100000000012390647, {2: 1, 2746126236673: 1,
        58946877394333949129109825249556150319873: 1,
        1656102474923786009745247049693220370379461889: 1}),
    (1231, 32): (1100000000012441596, {2: 1, 7007503873: 1,
        426261600090760782046529: 1,
        129416050161926972129851545752012378901654735366736065101394169793: 1}),
}


def atomic_write_json(path, value):
    directory = os.path.dirname(os.path.abspath(path))
    os.makedirs(directory, exist_ok=True)
    fd, temporary = tempfile.mkstemp(prefix=".h2-hard-", suffix=".json", dir=directory)
    try:
        with os.fdopen(fd, "w") as handle:
            json.dump(value, handle, indent=1)
            handle.write("\n")
        os.chmod(temporary, 0o644)
        os.replace(temporary, path)
    except BaseException:
        try:
            os.unlink(temporary)
        except FileNotFoundError:
            pass
        raise


def pari_partial_factor(n, bound=TRIAL_BOUND, timeout=60):
    program = (
        f"f=factor({n},{bound});"
        "for(i=1,matsize(f)[1],print(f[i,1],\",\",f[i,2],\",\",isprime(f[i,1])))\n"
        "quit\n"
    )
    result = subprocess.run(
        ["gp", "-q", "-s", "1000000000"],
        input=program,
        capture_output=True,
        text=True,
        timeout=timeout,
    )
    if result.returncode != 0:
        raise RuntimeError(f"PARI failed: {result.stderr.strip()[:160]}")
    rows = []
    for line in result.stdout.splitlines():
        match = re.fullmatch(r"(\d+),(\d+),(0|1)", line.strip())
        if match:
            rows.append({
                "factor": match.group(1),
                "exponent": int(match.group(2)),
                "is_prime": match.group(3) == "1",
            })
    product = 1
    for row in rows:
        product *= int(row["factor"]) ** row["exponent"]
    if not rows or product != n:
        raise RuntimeError(f"partial factor product mismatch for {n}")
    return rows


def over_capacity(demand, z, e):
    return {p: count for p, count in demand.items() if count > (e if p == z else 1)}


def build_certificate(z, e, source_id, initial_factors):
    initial = z ** e + 1
    product = 1
    for p, exponent in initial_factors.items():
        product *= p ** exponent
    if product != initial:
        raise ValueError(f"candidate initial factorization is wrong for ({z},{e})")

    # Prove the initial candidates prime locally. Partial factor with a bound
    # returns the whole number as one row and runs PARI isprime on it.
    for p in initial_factors:
        rows = pari_partial_factor(p)
        if rows != [{"factor": str(p), "exponent": 1, "is_prime": True}]:
            raise ValueError(f"candidate initial factor is not prime: {p}")

    demand = defaultdict(int)
    for p, exponent in initial_factors.items():
        if p != 2:
            demand[p] += exponent
    work = deque(sorted(p for p in demand if p != z))
    queued = set(work)
    processed = set()
    steps = []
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
            "record_id": source_id,
            "accessed": "2026-12-10",
        },
        "trial_bound": TRIAL_BOUND,
        "initial_factors": {str(p): exponent for p, exponent in initial_factors.items()},
        "steps": steps,
        "bad": {str(p): count for p, count in sorted(bad.items())},
        "status": "EXCLUDED" if bad else "UNRESOLVED",
    }


def verify_certificate(record):
    z, e = int(record["z"]), int(record["e"])
    initial_factors = {int(p): int(exponent) for p, exponent in record["initial_factors"].items()}
    product = 1
    for p, exponent in initial_factors.items():
        rows = pari_partial_factor(p, int(record["trial_bound"]))
        if rows != [{"factor": str(p), "exponent": 1, "is_prime": True}]:
            raise ValueError(f"initial factor is not prime: {p}")
        product *= p ** exponent
    if product != z ** e + 1:
        raise ValueError("initial factor product mismatch")

    demand = defaultdict(int)
    for p, exponent in initial_factors.items():
        if p != 2:
            demand[p] += exponent
    reachable = set(p for p in demand if p != z)
    processed = set()
    for step in record["steps"]:
        payer = int(step["payer"])
        if payer not in reachable or payer in processed or int(step["n"]) != payer + 1:
            raise ValueError(f"invalid successor step at payer {payer}")
        processed.add(payer)
        product = 1
        for row in step["factors"]:
            q, exponent = int(row["factor"]), int(row["exponent"])
            strict = pari_partial_factor(q, int(record["trial_bound"]))
            is_prime = strict == [{"factor": str(q), "exponent": 1, "is_prime": True}]
            if is_prime != bool(row["is_prime"]):
                raise ValueError(f"primality flag mismatch for {q}")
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
    for (z, e), (source_id, factors) in INITIAL_FACTORS.items():
        record = build_certificate(z, e, source_id, factors)
        records.append(record)
        print(f"({z},{e}): {record['status']} {record['bad']}", flush=True)
        atomic_write_json(path, records)
    return records


def verify(path):
    with open(path) as handle:
        records = json.load(handle)
    expected = set(INITIAL_FACTORS)
    actual = {(int(record["z"]), int(record["e"])) for record in records}
    if actual != expected or len(records) != len(expected):
        raise ValueError("hard-pair coverage mismatch")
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
        raise SystemExit("usage: h2_hard_partial.py run|verify OUTFILE")
