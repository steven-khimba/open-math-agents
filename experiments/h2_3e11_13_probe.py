"""Probe the remaining low-H2 repeated parts 3^11 and 3^13.

The Fermat-phase probe reuses the certified prime divisors from the 3^19
replay.  If ``v2(a) = t``, its selected prime divisor of ``2^(2^t)+1`` is a
forced binary seed root for every odd multiple of ``2^t``.  A capacity
collision in the combined successor closure therefore excludes the whole
phase.

The finite probe applies the exact seed closure to every remaining
``1 <= a <= last_a``.  Factorisation failures are reported as incomplete.
"""

import argparse
from collections import Counter, defaultdict, deque

from h2_3e19_fermat_replay import ROWS
from h2_fixed_repeated_scan import FactorisationIncomplete, chase, factors


EXPECTED_OPEN_PHASES = {11: {1, 3}, 13: {3}}
FIRST_PASS_INCOMPLETE = {
    11: (179, 226, 227, 233, 239, 241, 242, 244, 248),
    13: (227, 233, 239, 241, 244),
}
# Small seed divisors already listed and checked by the transfer-243 Pratt
# sieve.  The 227 and 239 roots are also present in the 3^19 replay.
EXPLICIT_ROOTS = {
    179: 58745093521,
    227: 297371,
    233: 467,
    239: 340337,
    241: 2411,
}


def phase_witness(e, t, root, timeout, seed_exponent=None):
    if factors(root, timeout) != {root: 1}:
        raise AssertionError((t, root, "not prime"))
    exponent = (1 << t) if seed_exponent is None else seed_exponent
    if pow(2, exponent, root) != root - 1:
        raise AssertionError((t, root, "not a Fermat divisor"))

    label = {"phase": t} if seed_exponent is None else {"a": seed_exponent}

    demand = Counter({root: 1})
    sources = defaultdict(list)
    sources[root].append(("A",))
    seen = {3, root}
    pending = deque(((3**e + 1, ("K",)), (root + 1, ("A", root))))

    try:
        while pending:
            value, path = pending.popleft()
            for prime, multiplicity in factors(value, timeout).items():
                if prime == 2:
                    continue
                demand[prime] += multiplicity
                sources[prime].extend([path] * multiplicity)
                capacity = e if prime == 3 else 1
                if demand[prime] > capacity:
                    return {
                        "status": "EXCLUDED",
                        **label,
                        "root": root,
                        "collision": prime,
                        "demand": demand[prime],
                        "capacity": capacity,
                        "paths": sources[prime],
                    }
                if prime not in seen:
                    seen.add(prime)
                    pending.append((prime + 1, (*path, prime)))
    except FactorisationIncomplete as exc:
        return {
            "status": "INCOMPLETE",
            **label,
            "root": root,
            "cofactor": str(exc),
        }

    return {"status": "OPEN", **label, "root": root}


def probe_phases(e, timeout):
    rows = []
    for t, root, _old_collision in ROWS:
        result = phase_witness(e, t, root, timeout)
        rows.append(result)
        print(
            f"e={e} t={t} root={root} {result['status']} "
            f"collision={result.get('collision')} paths={result.get('paths')}",
            flush=True,
        )
    return rows


def probe_finite(e, phase_rows, last_a, timeout, verbose=False):
    excluded_phases = {
        row["phase"] for row in phase_rows if row["status"] == "EXCLUDED"
    }
    counts = Counter()
    unresolved = []
    for a in range(1, last_a + 1):
        phase = (a & -a).bit_length() - 1
        if phase in excluded_phases:
            counts["PHASE_EXCLUDED"] += 1
            continue
        if a in EXPLICIT_ROOTS and a in FIRST_PASS_INCOMPLETE[e]:
            result = phase_witness(
                e, None, EXPLICIT_ROOTS[a], timeout, seed_exponent=a
            )
            assert result["status"] == "EXCLUDED", result
            counts["EXPLICIT_ROOT_EXCLUDED"] += 1
            continue
        status, witness = chase(3, e, a, timeout)
        counts[status] += 1
        if status != "EXCLUDED":
            unresolved.append((a, status, witness))
        if verbose or status != "EXCLUDED":
            print(f"e={e} a={a} {status} {witness}", flush=True)
    print(f"e={e} finite counts {dict(counts)}")
    print(f"e={e} unresolved {unresolved}")
    return counts, unresolved


def retry_unresolved(e, unresolved, timeout):
    final = []
    for a, _old_status, _old_witness in unresolved:
        status, witness = chase(3, e, a, timeout)
        print(f"e={e} retry a={a} {status} {witness}", flush=True)
        if status != "EXCLUDED":
            final.append((a, status, witness))
    assert not final, (e, final)
    print(f"e={e} final unresolved {final}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--last-a", type=int, default=256)
    parser.add_argument("--timeout", type=float, default=1.0)
    parser.add_argument("--phases-only", action="store_true")
    parser.add_argument("--verbose", action="store_true")
    parser.add_argument("--retry-only", action="store_true")
    parser.add_argument("--retry-timeout", type=float, default=30.0)
    args = parser.parse_args()
    if args.last_a < 1 or args.timeout <= 0 or args.retry_timeout <= 0:
        parser.error("require last-a >= 1 and both timeouts > 0")

    assert chase(3, 2, 1, 15) == ("SOLUTION", "90")
    assert chase(5, 4, 18, 15) == (
        "SOLUTION",
        "146361946186458562560000",
    )

    if args.retry_only:
        for e, exponents in FIRST_PASS_INCOMPLETE.items():
            for a in exponents:
                if a in EXPLICIT_ROOTS:
                    result = phase_witness(
                        e,
                        None,
                        EXPLICIT_ROOTS[a],
                        args.retry_timeout,
                        seed_exponent=a,
                    )
                    assert result["status"] == "EXCLUDED", result
                    print(f"e={e} a={a} EXCLUDED {result}", flush=True)
                else:
                    status, witness = chase(3, e, a, args.retry_timeout)
                    assert status == "EXCLUDED", (e, a, status, witness)
                    print(f"e={e} a={a} {status} {witness}", flush=True)
        return

    for e in (11, 13):
        phase_rows = probe_phases(e, args.timeout)
        summary = Counter(row["status"] for row in phase_rows)
        assert not any(row["status"] == "INCOMPLETE" for row in phase_rows)
        assert {
            row["phase"] for row in phase_rows if row["status"] == "OPEN"
        } == EXPECTED_OPEN_PHASES[e]
        print(f"e={e} phase counts {dict(summary)}")
        if not args.phases_only:
            _counts, unresolved = probe_finite(
                e, phase_rows, args.last_a, args.timeout, args.verbose
            )
            retry_unresolved(e, unresolved, args.retry_timeout)


if __name__ == "__main__":
    main()
