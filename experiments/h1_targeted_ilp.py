"""Targeted exact ILP for H1 survivors: unique repeated odd prime z, exponent 2.

For fixed (z, a) the support of any H1 solution is contained in the closure
of (prime factors of 2^a+1) union {z} under odd prime factors of p+1
(simple successors) and of z^2+1: roots are seed primes, every other simple
prime is a successor factor of its unique payer, and forced primes descend
from z^2+1.  Columns are (z,2) [fixed] and (p,1) for p in the closure.
Valuation rows + dyadic row are exact, following experiments/ilp.py.
Infeasible => no H1 solution for this (z, a), with no box or width cap.
"""
import signal
import sys
import time

from math import gcd

from ortools.sat.python import cp_model
from sympy import isprime, primerange

import upn

_SMALL = list(primerange(3, 10000))


def _pollard_brent(n, max_r=1 << 21):
    if n % 2 == 0:
        return 2
    y, c, m = 2, 1, 128
    g, r, q = 1, 1, 1
    while g == 1 and r <= max_r:
        x = y
        for _ in range(r):
            y = (y * y + c) % n
        k = 0
        while k < r and g == 1:
            ys = y
            for _ in range(min(m, r - k)):
                y = (y * y + c) % n
                q = q * abs(x - y) % n
            g = gcd(q, n)
            k += m
        r *= 2
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(abs(x - ys), n)
            if g == n:
                return None
    return g if 1 < g < n else None


_GP_CACHE = {}


def factor_fast(n):
    """Exact factorisation via PARI/GP factor() (C Pollard/ECM), cached.
    Raises _Timeout if gp fails or times out (instance marked incomplete)."""
    if n == 1:
        return {}
    if n in _GP_CACHE:
        return dict(_GP_CACHE[n])
    import re
    import subprocess

    try:
        r = subprocess.run(
            ["gp", "-q", "-s", "1000000000"],
            input=f"print(factor({n}))\nquit\n",
            capture_output=True, text=True, timeout=120,
        )
    except Exception as exc:
        raise _Timeout(f"gp factor failed for {len(str(n))}-digit number: {exc}")
    out = {}
    txt = r.stdout.strip()
    if not txt:
        raise _Timeout(f"gp factor empty output ({len(str(n))}-digit number)")
    for row in txt.strip("[]").split(";"):
        nums = re.findall(r"-?\d+", row)
        if len(nums) == 2:
            out[int(nums[0])] = int(nums[1])
    # verify
    prod = 1
    for p, e in out.items():
        prod *= p ** e
    if prod != n:
        raise _Timeout(f"gp factor verification failed for {len(str(n))}-digit number")
    _GP_CACHE[n] = dict(out)
    return out


def dyadic_cost_fast(pe):
    p, e = pe
    v = p ** e + 1
    return (v & -v).bit_length() - 1


class _Timeout(Exception):
    pass


def _handler(signum, frame):
    raise _Timeout()


def solve_one_timed(z, a, time_limit=30.0, factor_timeout=180.0):
    """solve_one with a wall-clock cap on factorisation-heavy phases."""
    old = signal.signal(signal.SIGALRM, _handler)
    signal.setitimer(signal.ITIMER_REAL, factor_timeout)
    try:
        return solve_one(z, a, time_limit=time_limit)
    except _Timeout:
        return "TIMEOUT_FACTOR", None, -1, -1
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
        signal.signal(signal.SIGALRM, old)


def closure_for(z, a):
    start = {q for q in factor_fast(2 ** a + 1) if q != 2} | {z}
    closed = set(start)
    work = list(start)
    # successors of z^2+1 (exponent-2 component), others exponent 1
    for r in factor_fast(z * z + 1):
        if r != 2 and r not in closed:
            closed.add(r)
            work.append(r)
    seen = set()
    while work:
        p = work.pop()
        if p in seen:
            continue
        seen.add(p)
        for r in factor_fast(p + 1):
            if r != 2 and r not in closed:
                closed.add(r)
                work.append(r)
    return sorted(closed)


def solve_one(z, a, time_limit=30.0):
    closure = closure_for(z, a)
    columns = [(z, 2)] + [(p, 1) for p in closure if p != z]
    seed_fac = {p: e for p, e in factor_fast(2 ** a + 1).items() if p != 2}
    model = cp_model.CpModel()
    x = {pe: model.NewBoolVar(f"x_{pe[0]}_{pe[1]}") for pe in columns}
    model.Add(x[(z, 2)] == 1)
    # valuation rows
    coeffs = {q: {} for q in closure}
    for (p, e) in columns:
        for q, v in factor_fast(p ** e + 1).items():
            if q == 2:
                continue
            assert q in coeffs, f"closure missed {q} from {p}^{e}+1"
            coeffs[q][(p, e)] = coeffs[q].get((p, e), 0) + v
        coeffs[p][(p, e)] = coeffs[p].get((p, e), 0) - e
    for q in closure:
        model.Add(sum(c * x[pe] for pe, c in coeffs[q].items()) == -seed_fac.get(q, 0))
    model.Add(sum(dyadic_cost_fast(pe) * x[pe] for pe in columns) == a + 1)
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = time_limit
    solver.parameters.num_search_workers = 8
    status = solver.Solve(model)
    name = solver.StatusName(status)
    sol = None
    if name == "OPTIMAL" and solver.Value(x[(z, 2)]) == 1:
        sol = sorted(pe for pe in columns if solver.Value(x[pe]))
    return name, sol, len(closure), len(columns)


def main():
    amin = int(sys.argv[1]) if len(sys.argv) > 1 else 65
    amax = int(sys.argv[2]) if len(sys.argv) > 2 else 128
    zs = [3, 5, 11, 139, 181, 199, 271]
    for z in zs:
        t0 = time.time()
        results = {}
        for a in range(amin, amax + 1):
            name, sol, nc, ncols = solve_one_timed(z, a)
            results[a] = name
            if sol is not None:
                print(f"SOLUTION z={z} a={a}: {sol}", flush=True)
            elif name not in ("INFEASIBLE",):
                print(f"z={z} a={a}: {name} (closure {nc}, cols {ncols})", flush=True)
        bad = {a: s for a, s in results.items() if s != "INFEASIBLE"}
        print(f"z={z}: a in [{amin},{amax}] non-INFEASIBLE: {bad}  ({time.time()-t0:.0f}s)",
              flush=True)


if __name__ == "__main__":
    main()
