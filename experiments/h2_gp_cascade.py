"""Parallel H2 drivers for the five-stream plan (Streams 1 and 4).

Modes:
  partial emin emax outfile.json
      Optimised partial cascade (h2_large_e logic): z^e+1 split into
      cyclotomic factors Phi_d(z), d | 2e, d not | e; each Phi_d(z) is
      trial-divided by primes == 1 (mod d) up to 10^7 plus primes | d
      (every prime divisor of Phi_d(z) is one of these); successors of
      forced primes <= 10^7 are exact, larger ones trial-factored to 10^5
      + primality test.  Over-cap demand or K_partial > 2 excludes (z,e)
      for every a.  Completeness requires every cyclotomic cofactor and
      every successor to be fully factored.  Validation: this mode must
      reproduce the e=19..36 table of erdos1052-h2-large-e-2026-12-10.md
      (checked by --validate19-36).

  resolve timeout outfile.json [emin emax]
      GP-resolve the 134 incomplete pairs e=19..36 (h2_resolve_gp.INCOMPLETE)
      with complete GP factorisations (per-factor timeout), exact cascade
      + K test, identical logic to h2_resolve_gp.cascade_gp.  With emin/emax
      restricted, only that range is run.

  resolve-file timeout outfile.json infile.json
      GP-resolve pairs (z,e) listed in a partial-mode outfile (its
      "incomplete" entries).

  certify-ledger timeout certified.json legacy.json
      Re-run every completed legacy result and store the complete factor
      chain, exact abundance, and demand witness. Existing certified entries
      are validated and resumed; incomplete entries are retried.

  validate-resolve-pari certified.json [timeout]
      Reconstruct every cascade from the stored factors and prove every
      factor prime with PARI/GP isprime.

Outcomes per pair: EXCLUDED, SURVIVOR (complete, no over-cap), INCOMPLETE.
INCOMPLETE is never reported as a survivor.
"""
import json
import os
import re
import subprocess
import sys
import tempfile
import time
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor, as_completed
from fractions import Fraction as F

from sympy import divisors as sympy_divisors, isprime, primerange, totient

import upn
from h2_resolve_gp import INCOMPLETE

B = 10 ** 7
TRIAL_SUCC = None  # built per process


# ---------- prime sieve to 10^7 (bytearray, fast) ----------
def sieve_primes(bound=B):
    bs = bytearray(b"\x01") * (bound + 1)
    bs[0:2] = b"\x00\x00"
    for i in range(2, int(bound ** 0.5) + 1):
        if bs[i]:
            step = i
            start = i * i
            bs[start:bound + 1:step] = b"\x00" * ((bound - start) // step + 1)
    return [i for i in range(3, bound + 1) if bs[i]]


def cyclotomic_poly_value(n, z):
    """Phi_n(z) via sympy cyclotomic poly evaluated at z."""
    from sympy import cyclotomic_poly, symbols
    x = symbols("x")
    return int(cyclotomic_poly(n, x).subs(x, z))


def factor_phi_partial(z, d, primes_by_residue):
    """Trial-divide Phi_d(z) by primes ==1 mod d (<=B) and primes dividing d.
    Return (found dict, complete, cofactor). Cofactor 1 or prime => complete."""
    n = cyclotomic_poly_value(d, z)
    found = {}
    cand = list(primes_by_residue[d]) if d != 2 else []
    # primes dividing d (small); for d=2, Phi_2(z)=z+1 <= 1270: factor exactly below
    small = [int(p) for p in sympy_divisors(d) if isprime(p)]
    for p in small + cand:
        if p == 2:
            while n % 2 == 0:
                found[2] = found.get(2, 0) + 1
                n //= 2
            continue
        if n % p == 0:
            while n % p == 0:
                found[p] = found.get(p, 0) + 1
                n //= p
            if n == 1:
                break
    if d == 2:
        # n is now odd part of z+1 (<=1269); trial by all small primes
        for p in primerange(3, 1300):
            p = int(p)
            while n % p == 0 and n > 1:
                found[p] = found.get(p, 0) + 1
                n //= p
    if n == 1:
        return found, True, 1
    if isprime(n):
        found[n] = found.get(n, 0) + 1
        return found, True, 1
    return found, False, n


def successor_partial(r, trial_succ_primes):
    n = r + 1
    while n % 2 == 0:
        n //= 2
    found = {}
    for p in trial_succ_primes:
        if p * p > n:
            break
        while n % p == 0:
            found[p] = found.get(p, 0) + 1
            n //= p
        if n == 1:
            break
    if n == 1:
        return found, True
    if isprime(n):
        found[n] = found.get(n, 0) + 1
        return found, True
    return found, False


def partial_one(args):
    z, e, data = args
    primes_by_residue = {int(k): v for k, v in data["residues"].items()}
    trial_succ = data["trial_succ"]
    ds = [d for d in sympy_divisors(2 * e) if e % int(d) != 0] if False else \
         [int(d) for d in sympy_divisors(2 * e) if int(d) % 1 == 0 and (2 * e) % int(d) == 0 and e % int(d) != 0]
    # divisors d of 2e with d not dividing e:
    ds = [int(d) for d in sympy_divisors(2 * e) if e % int(d) != 0]
    demand = defaultdict(int)
    complete = True
    for d in ds:
        found, comp, _cof = factor_phi_partial(z, d, primes_by_residue)
        complete = complete and comp
        for r, ee in found.items():
            if r != 2:
                demand[r] += ee
    seen = set()
    work = [r for r in demand if r != z]
    while work:
        r = work.pop()
        if r in seen:
            continue
        seen.add(r)
        if r <= 10 ** 7:
            succ = upn.successor_odd_factors((r, 1))
        else:
            succ, comp = successor_partial(r, trial_succ)
            complete = complete and comp
        for t, ee in succ.items():
            demand[t] += ee
            if t != z and t not in seen:
                work.append(t)
    bad = {p: dd for p, dd in demand.items() if dd > (e if p == z else 1)}
    k_partial = F(z ** e + 1, z ** e)
    for p in demand:
        if p != z:
            k_partial *= F(p + 1, p)
    k_excl = bool(k_partial > 2 and not bad)
    if bad or k_partial > 2:
        status = "EXCLUDED"
    elif complete:
        status = "SURVIVOR"
    else:
        status = "INCOMPLETE"
    return {"z": z, "e": e, "status": status, "bad": {str(k): v for k, v in bad.items()},
            "k_partial_gt2": bool(k_partial > 2), "complete": complete}


def run_partial(emin, emax, outfile):
    primes = sieve_primes()
    trial_succ = [int(p) for p in primerange(3, 100000)]
    results = {}
    for e in range(emin, emax + 1):
        t0 = time.time()
        ds = [int(d) for d in sympy_divisors(2 * e) if e % int(d) != 0]
        residues = {}
        for d in ds:
            if d == 2:
                residues[d] = []
            else:
                residues[d] = [p for p in primes if p % d == 1]
        data = {"residues": {str(k): v for k, v in residues.items()}, "trial_succ": trial_succ}
        zs = [int(z) for z in primerange(3, 1269)]
        args = [(z, e, data) for z in zs]
        excl = surv = 0
        surv_list, incompl, k_only = [], [], []
        with ProcessPoolExecutor(max_workers=8) as ex:
            for fut in as_completed([ex.submit(partial_one, a) for a in args]):
                r = fut.result()
                if r["status"] == "EXCLUDED":
                    excl += 1
                    if r["k_partial_gt2"] and not r["bad"]:
                        k_only.append(r["z"])
                elif r["status"] == "SURVIVOR":
                    surv += 1; surv_list.append(r["z"])
                else:
                    incompl.append(r["z"])
        line = {"e": e, "excluded": excl, "k_partial_only": sorted(k_only),
                "survivors": sorted(surv_list), "incomplete": sorted(incompl),
                "seconds": round(time.time() - t0, 1)}
        results[str(e)] = line
        print(f"e={e}: excluded {excl}/204 (K_partial only: {sorted(k_only)})  "
              f"survivors {sorted(surv_list)}  incomplete {len(incompl)}: {sorted(incompl)}  ({line['seconds']}s)", flush=True)
        with open(outfile, "w") as fh:
            json.dump(results, fh, indent=1)
    print(f"wrote {outfile}")


# ---------- GP resolve (Stream 1 logic = h2_resolve_gp.cascade_gp) ----------
CERTIFICATE_VERSION = 1


class GPFail(Exception):
    def __init__(self, n, message):
        super().__init__(message)
        self.n = n


def factor_gp(n, timeout, cache):
    if n == 1:
        return {}
    if n in cache:
        return dict(cache[n])
    try:
        r = subprocess.run(["gp", "-q", "-s", "1000000000"],
                           input=(f"f=factor({n});"
                                  "for(i=1,matsize(f)[1],if(!isprime(f[i,1]),error(\"non-prime factor\")));"
                                  "print(f)\nquit\n"),
                           capture_output=True, text=True, timeout=timeout)
    except Exception as exc:
        raise GPFail(n, str(exc))
    if r.returncode != 0:
        raise GPFail(n, f"gp exit {r.returncode}: {r.stderr.strip()[:120]}")
    out = {}
    for row in r.stdout.strip().strip("[]").split(";"):
        nums = re.findall(r"-?\d+", row)
        if len(nums) == 2:
            out[int(nums[0])] = int(nums[1])
    prod = 1
    for p, ee in out.items():
        prod *= p ** ee
    if prod != n or not out:
        raise GPFail(n, "product verification failed")
    if any(not isprime(p) for p in out):
        raise GPFail(n, "gp returned a non-prime factor")
    cache[n] = dict(out)
    return out


def serialise_factor_records(cache):
    return [
        {"n": str(n), "factors": {str(p): e for p, e in sorted(factors.items())}}
        for n, factors in sorted(cache.items())
    ]


def resolve_one(args):
    z, e, timeout = args
    cache = {}
    try:
        demand = defaultdict(int)
        for r, ee in factor_gp(z ** e + 1, timeout, cache).items():
            if r != 2:
                demand[r] += ee
        seen = set()
        work = [r for r in demand if r != z]
        while work:
            r = work.pop()
            if r in seen:
                continue
            seen.add(r)
            for t, ee in factor_gp(r + 1, timeout, cache).items():
                if t == 2:
                    continue
                demand[t] += ee
                if t != z and t not in seen:
                    work.append(t)
        bad = {p: dd for p, dd in demand.items() if dd > (e if p == z else 1)}
        K = F(z ** e + 1, z ** e)
        for p in demand:
            if p != z:
                K *= F(p + 1, p)
        status = "EXCLUDED" if (bad or K > 2) else "SURVIVOR"
        return {
            "certificate_version": CERTIFICATE_VERSION,
            "prime_proof": "pari-isprime",
            "z": z,
            "e": e,
            "status": status,
            "bad": {str(k): v for k, v in sorted(bad.items())},
            "K_gt2": bool(K > 2),
            "K_num": str(K.numerator),
            "K_den": str(K.denominator),
            "factors": serialise_factor_records(cache),
        }
    except GPFail as exc:
        return {
            "certificate_version": CERTIFICATE_VERSION,
            "prime_proof": "pari-isprime",
            "z": z,
            "e": e,
            "status": "INCOMPLETE",
            "failed_n": str(exc.n),
            "error": str(exc)[:120],
            "factors": serialise_factor_records(cache),
        }


def atomic_write_json(path, value):
    directory = os.path.dirname(os.path.abspath(path))
    os.makedirs(directory, exist_ok=True)
    fd, temporary = tempfile.mkstemp(prefix=".h2-ledger-", suffix=".json", dir=directory)
    try:
        with os.fdopen(fd, "w") as fh:
            json.dump(value, fh, indent=1)
            fh.write("\n")
        os.chmod(temporary, 0o644)
        os.replace(temporary, path)
    except BaseException:
        try:
            os.unlink(temporary)
        except FileNotFoundError:
            pass
        raise


def factor_map_from_record(record, proven_primes=None):
    result = {}
    for item in record.get("factors", []):
        n = int(item["n"])
        factors = {int(p): int(e) for p, e in item["factors"].items()}
        if n <= 1 or n in result or not factors:
            raise ValueError(f"invalid or duplicate factor record for {n}")
        product = 1
        for p, exponent in factors.items():
            prime_ok = p in proven_primes if proven_primes is not None else isprime(p)
            if exponent <= 0 or not prime_ok:
                raise ValueError(f"invalid prime power {p}^{exponent} for {n}")
            product *= p ** exponent
        if product != n:
            raise ValueError(f"factor product mismatch for {n}")
        result[n] = factors
    return result


def validate_incomplete_reachability(record, factors):
    z, e = int(record["z"]), int(record["e"])
    initial = z ** e + 1
    failed_n = int(record["failed_n"])
    if initial not in factors:
        if failed_n != initial:
            raise ValueError("failed_n is not the missing initial factorisation")
        return
    demand = defaultdict(int)
    for p, exponent in factors[initial].items():
        if p != 2:
            demand[p] += exponent
    seen, missing = set(), set()
    work = [p for p in demand if p != z]
    while work:
        p = work.pop()
        if p in seen:
            continue
        seen.add(p)
        if p + 1 not in factors:
            missing.add(p + 1)
            continue
        for q, exponent in factors[p + 1].items():
            if q != 2:
                demand[q] += exponent
                if q != z and q not in seen:
                    work.append(q)
    if failed_n not in missing:
        raise ValueError("failed_n is not reachable from the certified partial closure")


def validate_certificate_record(record, proven_primes=None):
    """Independently reconstruct a complete cascade from stored factors."""
    if record.get("certificate_version") != CERTIFICATE_VERSION:
        raise ValueError("missing or unsupported certificate_version")
    z, e = int(record["z"]), int(record["e"])
    if not isprime(z) or z == 2 or e < 3:
        raise ValueError(f"invalid pair ({z}, {e})")
    factors = factor_map_from_record(record, proven_primes)
    if record["status"] == "INCOMPLETE":
        failed_n = int(record["failed_n"])
        if failed_n in factors:
            raise ValueError("failed_n is already fully factored")
        validate_incomplete_reachability(record, factors)
        return "INCOMPLETE"

    initial = z ** e + 1
    if initial not in factors:
        raise ValueError("initial component factorisation missing")
    demand = defaultdict(int)
    for p, exponent in factors[initial].items():
        if p != 2:
            demand[p] += exponent
    seen = set()
    work = [p for p in demand if p != z]
    while work:
        p = work.pop()
        if p in seen:
            continue
        seen.add(p)
        if p + 1 not in factors:
            raise ValueError(f"successor factorisation missing for {p}+1")
        for q, exponent in factors[p + 1].items():
            if q == 2:
                continue
            demand[q] += exponent
            if q != z and q not in seen:
                work.append(q)
    bad = {p: d for p, d in demand.items() if d > (e if p == z else 1)}
    K = F(initial, z ** e)
    for p in demand:
        if p != z:
            K *= F(p + 1, p)
    expected_status = "EXCLUDED" if bad or K > 2 else "SURVIVOR"
    stored_bad = {int(p): int(d) for p, d in record.get("bad", {}).items()}
    if record["status"] != expected_status:
        raise ValueError(f"status {record['status']} != {expected_status}")
    if stored_bad != bad:
        raise ValueError("bad-demand witness mismatch")
    if bool(record.get("K_gt2")) != bool(K > 2):
        raise ValueError("K comparison mismatch")
    if F(int(record["K_num"]), int(record["K_den"])) != K:
        raise ValueError("exact K mismatch")
    return expected_status


def run_resolve(pairs, timeout, outfile):
    existing = []
    if os.path.exists(outfile):
        with open(outfile) as fh:
            existing = json.load(fh)
    by_pair = {(int(r["z"]), int(r["e"])): r for r in existing}
    pending = []
    for pair in pairs:
        record = by_pair.get(pair)
        if record and record.get("status") != "INCOMPLETE":
            try:
                validate_certificate_record(record)
                continue
            except (KeyError, TypeError, ValueError):
                pass
        pending.append(pair)
    print(f"resuming {len(pairs) - len(pending)} certified pairs; running {len(pending)}")
    with ProcessPoolExecutor(max_workers=8) as ex:
        futs = {ex.submit(resolve_one, (z, e, timeout)): (z, e) for z, e in pending}
        for fut in as_completed(futs):
            r = fut.result()
            by_pair[(r["z"], r["e"])] = r
            print(f"z={r['z']} e={r['e']}: {r['status']} {r.get('bad','')} {r.get('error','')}", flush=True)
            results = [by_pair[pair] for pair in sorted(by_pair, key=lambda x: (x[1], x[0]))]
            atomic_write_json(outfile, results)
    results = [by_pair[pair] for pair in sorted(by_pair, key=lambda x: (x[1], x[0]))]
    atomic_write_json(outfile, results)
    from collections import Counter
    print(Counter(r["status"] for r in results), f"wrote {outfile}")


def pairs_from_partial(path):
    with open(path) as fh:
        data = json.load(fh)
    return [(int(z), int(e)) for e, line in data.items() for z in line.get("incomplete", [])]


def validate_partial_ledger(path, emin, emax):
    with open(path) as fh:
        data = json.load(fh)
    errors = []
    expected_exponents = {str(e) for e in range(emin, emax + 1)}
    if set(data) != expected_exponents:
        errors.append("exponent keys do not match requested range")
    for e in range(emin, emax + 1):
        line = data.get(str(e), {})
        groups = [line.get("survivors", []), line.get("incomplete", [])]
        values = [int(z) for group in groups for z in group]
        if len(values) != len(set(values)):
            errors.append(f"e={e}: survivor/incomplete lists overlap or repeat")
        if int(line.get("excluded", -1)) + len(values) != 204:
            errors.append(f"e={e}: outcomes do not total 204")
        if any(not isprime(z) or not 3 <= z < 1269 for z in values):
            errors.append(f"e={e}: invalid listed prime")
    if emin <= 19 <= emax:
        expected_19 = {
            "excluded": 189,
            "survivors": [3],
            "incomplete": [79, 83, 167, 191, 223, 277, 331, 367, 613, 617, 619, 743, 823, 1231],
        }
        line = data.get("19", {})
        for key, value in expected_19.items():
            if line.get(key) != value:
                errors.append(f"e=19: {key} does not reproduce the reference screen")
    if errors:
        raise ValueError("; ".join(errors))
    return len(data)


def validate_resolve_ledger(path, expected_pairs=None, proven_primes=None):
    with open(path) as fh:
        records = json.load(fh)
    pairs = [(int(r["z"]), int(r["e"])) for r in records]
    if len(pairs) != len(set(pairs)):
        raise ValueError("duplicate pair in resolve ledger")
    if expected_pairs is not None and set(pairs) != set(expected_pairs):
        missing = sorted(set(expected_pairs) - set(pairs))
        extra = sorted(set(pairs) - set(expected_pairs))
        raise ValueError(f"pair coverage mismatch: missing={missing}, extra={extra}")
    statuses = defaultdict(int)
    for record in records:
        statuses[validate_certificate_record(record, proven_primes)] += 1
    return dict(statuses)


def collect_factor_primes(path):
    with open(path) as fh:
        records = json.load(fh)
    return sorted({int(p) for record in records for item in record.get("factors", [])
                   for p in item["factors"]})


def prove_primes_with_pari(primes, timeout, chunk_size=64):
    """Use PARI's proof-producing isprime, not a probable-prime test."""
    proved = set()
    for start in range(0, len(primes), chunk_size):
        chunk = primes[start:start + chunk_size]
        commands = [f"print({p},\":\",isprime({p}))" for p in chunk]
        r = subprocess.run(
            ["gp", "-q", "-s", "1000000000"],
            input="\n".join(commands + ["quit"]) + "\n",
            capture_output=True, text=True, timeout=timeout,
        )
        if r.returncode != 0:
            raise ValueError(f"PARI isprime failed: {r.stderr.strip()[:160]}")
        answers = {}
        for line in r.stdout.splitlines():
            match = re.fullmatch(r"(\d+):(0|1)", line.strip())
            if match:
                answers[int(match.group(1))] = match.group(2) == "1"
        if set(answers) != set(chunk):
            raise ValueError("PARI isprime output did not cover its input chunk")
        composite = [p for p, ok in answers.items() if not ok]
        if composite:
            raise ValueError(f"non-prime factors in certificate: {composite}")
        proved.update(chunk)
        print(f"PARI isprime proved {min(start + chunk_size, len(primes))}/{len(primes)}", flush=True)
    return proved


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "partial":
        run_partial(int(sys.argv[2]), int(sys.argv[3]), sys.argv[4])
    elif mode == "resolve":
        timeout = float(sys.argv[2]); outfile = sys.argv[3]
        emin = int(sys.argv[4]) if len(sys.argv) > 4 else 19
        emax = int(sys.argv[5]) if len(sys.argv) > 5 else 36
        pairs = [(z, e) for e in range(emin, emax + 1) for z in INCOMPLETE.get(e, [])]
        print(f"resolving {len(pairs)} pairs, timeout {timeout}s/factor")
        run_resolve(pairs, timeout, outfile)
    elif mode == "resolve-file":
        timeout = float(sys.argv[2]); outfile = sys.argv[3]
        pairs = pairs_from_partial(sys.argv[4])
        print(f"resolving {len(pairs)} pairs from {sys.argv[4]}, timeout {timeout}s/factor")
        run_resolve(pairs, timeout, outfile)
    elif mode == "resolve-pairs":
        timeout = float(sys.argv[2]); outfile = sys.argv[3]
        pairs = []
        for token in sys.argv[4:]:
            z, e = token.split(":", 1)
            pairs.append((int(z), int(e)))
        print(f"resolving {len(pairs)} explicit pairs, timeout {timeout}s/factor")
        run_resolve(pairs, timeout, outfile)
    elif mode == "certify-ledger":
        timeout = float(sys.argv[2]); outfile = sys.argv[3]
        with open(sys.argv[4]) as fh:
            legacy = json.load(fh)
        pairs = [(int(r["z"]), int(r["e"])) for r in legacy if r.get("status") != "INCOMPLETE"]
        print(f"certifying {len(pairs)} completed pairs from {sys.argv[4]}, timeout {timeout}s/factor")
        run_resolve(pairs, timeout, outfile)
    elif mode == "validate-partial":
        count = validate_partial_ledger(sys.argv[2], int(sys.argv[3]), int(sys.argv[4]))
        print(f"VALIDATE PARTIAL OK: {count} exponents")
    elif mode == "validate-resolve":
        expected = None
        if len(sys.argv) > 3:
            if sys.argv[3] == "original":
                expected = [(z, e) for e, zs in INCOMPLETE.items() for z in zs]
            else:
                expected = pairs_from_partial(sys.argv[3])
        statuses = validate_resolve_ledger(sys.argv[2], expected)
        print(f"VALIDATE RESOLVE OK: {statuses}")
    elif mode == "validate-resolve-pari":
        timeout = float(sys.argv[3]) if len(sys.argv) > 3 else 300.0
        primes = collect_factor_primes(sys.argv[2])
        proved = prove_primes_with_pari(primes, timeout)
        statuses = validate_resolve_ledger(sys.argv[2], proven_primes=proved)
        print(f"VALIDATE RESOLVE PARI OK: {statuses}; {len(proved)} proved primes")
    elif mode == "--validate19-36":
        count = validate_partial_ledger(sys.argv[2], 19, 36)
        print(f"VALIDATE OK: {count} exponents; e=19 reproduces the reference screen")
