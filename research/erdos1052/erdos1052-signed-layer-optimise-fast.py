#!/usr/bin/env python3
"""Replay signed plus-Pratt lower bounds. Requires Python 3 and PARI/GP."""

import argparse
import ast
import concurrent.futures
import json
import os
import shutil
import signal
import subprocess
import sys
from collections import Counter
from fractions import Fraction
from functools import lru_cache, partial
from math import gcd, isqrt, prod


# Candidate divisors distilled from Cunningham Table 2LM. The quotient and
# every listed divisor are proved prime by GP before any hint is accepted.
HINTS = {(223, 1): (5, 11597, 6530333, 6912010464887165201),
 (223, -1): (95768689, 52016435676012089),
 (227, 1): (5449, 83132849, 694512857, 5661492593),
 (227, -1): (5, 4565795412500725128240734773),
 (229, 1): (602633653, 33074236421, 44185520789894155033573),
 (229, -1): (5, 2749, 5523481, 84948746297, 6211454306149),
 (233, 1): (5, 3108221),
 (233, -1): (30757, 15576974348063186977, 25336594975374725568037),
 (239, 1): (5, 77852679293),
 (241, 1): (5, 2640397, 15594629, 76119208744309),
 (251, 1): (5021, 45063180240128066017730357),
 (251, -1): (5, 1912621, 57762875981, 1972386557777, 38508212572597),
 (257, 1): (5, 28564009, 360197837),
 (257, -1): (22988734297,),
 (263, 1): (5, 119929, 731141, 99972364781),
 (263, -1): (43195464658778477, 80181854738775471107692957),
 (269, 1): (8609, 122575221550682354302309961053),
 (269, -1): (5, 2153, 3229, 5381, 4273873, 1633401082697, 3918695179304214327885157),
 (271, 1): (5, 97561),
 (271, -1): (10474693, 104167755499168696693743867494211841),
 (277, 1): (232681, 98002601, 1093620377, 4343215646437, 365883785511434081),
 (277, -1): (5, 1109, 987879984327104437),
 (281, 1): (5, 3373, 3827221, 58381440973934522510444290213069),
 (281, -1): (91568909,),
 (283, -1): (5,),
 (293, 1): (5861, 12893, 60488093, 644467520107517023949),
 (293, -1): (5, 22396921, 12377633813, 796088615657, 498039116406053),
 (307, 1): (1229, 7369, 254197, 201846361, 302756422009117, 17803984478124349),
 (307, -1): (5, 93329, 1021697),
 (311, 1): (5, 8892992859964273, 2502960808606492609801),
 (311, -1): (6221, 21149),
 (313, 1): (5, 1933526201, 307168226569, 338431049916629),
 (313, -1): (42569, 681089, 6386453, 5959358935984527488648293),
 (317, 1): (344759057, 4105902567209832582077, 346021592050857587799867500257),
 (317, -1): (5, 637996501286702584141, 768239607105037206095941),
 (331, 1): (432655397, 51861618869, 1780051652040095043377),
 (331, -1): (5, 589181),
 (337, 1): (5, 5393, 32353, 2549069, 1567788427285810782881),
 (337, -1): (683437, 30499849),
 (347, 1): (2777, 182234206875674913613, 4299277884477512812338461),
 (347, -1): (5, 5575597, 60988721, 5237357057, 34195523753509, 115441598321213977591105829),
 (349, 1): (196342372356257, 11632293942370469),
 (349, -1): (5, 8377, 763613, 27547678215997, 157661163902833, 114835914561123841),
 (353, 1): (5, 541028249071570661, 363408425861746508790313639089881017),
 (359, 1): (5, 49093427230218193, 28769571965458458648037),
 (359, -1): (585889, 5199757, 195352923041, 627341255004753577),
 (367, 1): (5, 92525303484856757),
 (373, 1): (10856405213,),
 (373, -1): (5, 1493, 6996402304983061),
 (379, -1): (5, 4549, 10219357, 273417303839929),
 (383, 1): (5, 4597, 2109242532781, 42937449997563729850241, 8393898953873011112551573),
 (383, -1): (13789, 111650629, 16061334643074106562902609963477),
 (389, 1): (7461759101,),
 (389, -1): (5, 17117, 51349, 2852149, 135764017104229),
 (397, 1): (14293, 25409, 6312301),
 (397, -1): (5, 11117, 70290725429, 296904314911204768361866863639017),
 (401, 1): (5, 3209, 3222399621281, 92360729436871230193379118006301),
 (401, -1): (424258268183989, 241464003466457649643192743843386611194754374657421)}


def is_small_prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def signed_halves(m):
    t = 2 ** ((m + 1) // 2)
    return 2**m + 1 + t, 2**m + 1 - t



def minimise_ratio(plus, minus, factors, closure, dyadic_cap, forbidden):
    """Minimum height multiplier among relaxed canonical simple ledgers."""
    seed_plus = Counter(dict(factors(plus)))
    seed_minus = Counter(dict(factors(minus)))
    primes = tuple(sorted(closure, reverse=True))
    children = {
        p: tuple((q, e) for q, e in factors(p + 1) if q != 2)
        for p in primes
    }
    costs = {p: ((p + 1) & -(p + 1)).bit_length() - 1 for p in primes}
    budget_factor = plus*minus
    budget_numerator = 2*(budget_factor-1)
    best = None if forbidden else max(plus, minus)
    best_ratio = None if forbidden else (plus, minus)
    best_simple = None if forbidden else ((), ())
    visited = 0

    def stop(numerator, denominator, p, a, b):
        if a >= b:
            return numerator * p**(a-b), denominator
        return numerator, denominator * p**(b-a)

    def visit(i, numerator, denominator, cost, abundance_num, abundance_den, simple_plus, simple_minus):
        nonlocal best, best_ratio, best_simple, visited
        visited += 1
        if ((best is not None and max(numerator, denominator) >= best) or cost > dyadic_cap
                or abundance_num * budget_factor >= abundance_den * budget_numerator
                or any(seed_plus[q] + seed_minus[q] > 1 for q in forbidden)):
            return
        while i < len(primes):
            p = primes[i]
            a, b = seed_plus[p], seed_minus[p]
            i += 1
            if a+b == 0:
                continue
            forbid_stop = p in forbidden and (p != 5 or a+b > 1)
            if a+b == 1 and p != 5:
                target = seed_plus if a else seed_minus
                for q, e in children[p]:
                    target[q] += e
                visit(
                    i, numerator, denominator, cost+costs[p],
                    abundance_num * (p+1), abundance_den * p,
                    simple_plus+(p,) if a else simple_plus,
                    simple_minus+(p,) if b else simple_minus,
                )
                for q, e in children[p]:
                    target[q] -= e
            if forbid_stop:
                return
            numerator, denominator = stop(numerator, denominator, p, a, b)
            if best is not None and max(numerator, denominator) >= best:
                return
        best_ratio = (numerator, denominator)
        best = max(numerator, denominator)
        best_simple = (simple_plus, simple_minus)

    visit(0, 1, 1, 0, 1, 1, (), ())
    if best_ratio is not None:
        validate_ledger(plus, minus, factors, best_ratio, best_simple, dyadic_cap, forbidden)
    return best_ratio, best_simple, visited


def validate_ledger(plus, minus, factors, ratio, simple, dyadic_cap, forbidden):
    """Check a minimising certificate independently using exact cut products."""
    sources = []
    cost_total = 0
    product_abundance = Fraction(1)
    for root, vertices in zip((plus, minus), simple):
        incoming = Counter(dict(factors(root)))
        for p in vertices:
            incoming.update(dict(factors(p + 1)))
        allowance = sum(((p + 1) & -(p + 1)).bit_length() - 1 for p in vertices)
        cost_total += allowance
        abundance = prod(Fraction(p + 1, p) for p in vertices)
        product_abundance *= abundance
        cut_output = Fraction(root, 2**allowance) * abundance
        assert cut_output.denominator == 1
        sources.append((int(cut_output), incoming))
    assert 5 not in simple[0] and 5 not in simple[1]
    assert set(simple[0]).isdisjoint(simple[1])
    for side, vertices in enumerate(simple):
        for p in vertices:
            assert sources[side][1][p] == 1 and sources[1 - side][1][p] == 0
    assert Fraction(sources[0][0], sources[1][0]) == Fraction(*ratio)
    for p in forbidden:
        incoming = sources[0][1][p] + sources[1][1][p]
        if p == 5:
            assert incoming == 1
        else:
            assert incoming == 0 or (incoming == 1 and p in simple[0] + simple[1])
    assert cost_total <= dyadic_cap
    raw_seed = plus * minus
    assert product_abundance < Fraction(2*(raw_seed-1), raw_seed)

def examine(m, gp_path, receiver_conditions, only_forbidden):
    plus, minus = signed_halves(m)
    assert gcd(plus, minus) == 1 and plus * minus == 2 ** (2 * m) + 1
    hints = {value: HINTS[m, sign] for sign, value in ((1, plus), (-1, minus))
             if (m, sign) in HINTS}

    with subprocess.Popen(
        [gp_path, "-fq"], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
        stderr=subprocess.PIPE, text=True, bufsize=1
    ) as gp:
        def command(statement):
            gp.stdin.write(statement + "\n")
            gp.stdin.flush()
            answer = gp.stdout.readline().strip()
            if not answer:
                raise RuntimeError(gp.stderr.read())
            return ast.literal_eval(answer)

        assert command("default(factor_proven,1);print(default(factor_proven));") == 1

        @lru_cache(maxsize=None)
        def factors(n):
            if n in hints:
                quotient, remainder = divmod(n, prod(hints[n]))
                assert remainder == 0 and quotient > 1
                candidates = (*hints[n], quotient)
                tests = ",".join(f"isprime({q})" for q in candidates)
                assert all(command(f"print([{tests}]);"))
                found = tuple(sorted(Counter(candidates).items()))
            else:
                found = tuple(
                    tuple(row) for row in command(
                        f"F=factor({n});print(vector(matsize(F)[1],i,[F[i,1],F[i,2]]));"
                    )
                )
            assert prod(q**e for q, e in found) == n
            return found

        @lru_cache(maxsize=None)
        def prime_weight(q):
            result = weight(q + 1)
            result[q] += 1
            return result

        def weight(n):
            result = Counter()
            for q, e in factors(n):
                if q != 2:
                    for p, count in prime_weight(q).items():
                        result[p] += e * count
            return result

        difference = weight(plus)
        difference.subtract(weight(minus))
        # Counter.subtract retains all prime keys of both closures, including zero.
        if receiver_conditions or only_forbidden:
            variants = [(3,), (5,), (3, 5), (3, 5, 7)]
            if not only_forbidden:
                variants.insert(0, ())
            minima = []
            for forbidden in variants:
                ratio, _, visited = minimise_ratio(plus, minus, factors, difference, m, forbidden)
                minima.append([list(forbidden), list(map(str, ratio)) if ratio else None, visited])
            result_fields = {"conditional_minima_dominant": minima}
        else:
            unrestricted = minimise_ratio(plus, minus, factors, difference, 2*m+1, ())
            optimum_cost = sum(((p+1) & -(p+1)).bit_length()-1
                               for side in unrestricted[1] for p in side)
            dominant = unrestricted if optimum_cost <= m else minimise_ratio(
                plus, minus, factors, difference, m, ()
            )
            result_fields = {
                "minimum_height_ratio": list(map(str, unrestricted[0])),
                "minimum_height_simple": unrestricted[1],
                "minimum_height_search_nodes": unrestricted[2],
                "minimum_height_ratio_dominant": list(map(str, dominant[0])),
                "minimum_height_simple_dominant": dominant[1],
                "minimum_height_search_nodes_dominant": dominant[2],
            }
        gp.stdin.write("\\q\n")
        gp.stdin.flush()

    witness = max(difference, key=lambda p: abs(difference[p]))
    if abs(difference[witness]) > 1:
        verdict = "Pratt multiplicity"
    elif difference[5]:
        verdict = "initial simple 5 conflict"
    else:
        verdict = "survives signed Pratt"

    positive_bands = {}
    negative_bands = {}
    for q, discrepancy in difference.items():
        allowance = int(q != 5)
        for group, excess in (
            (positive_bands, discrepancy - allowance),
            (negative_bands, -discrepancy - allowance),
        ):
            if excess > 0:
                band = q.bit_length()
                group[band] = group.get(band, 1) * q**excess

    return {
        "m": m,
        "verdict": verdict,
        "witness": witness,
        "witness_difference": difference[witness],
        "delta3": difference[3],
        "delta5": difference[5],
        "terminal_deltas": {q: k for q, k in difference.items() if k and (q + 1) & q == 0},
        "bound_positive": str(max(positive_bands.values(), default=1)),
        "bound_negative": str(max(negative_bands.values(), default=1)),
        **result_fields,
    }


def scan_one(m, gp_path, timeout, receiver_conditions, only_forbidden):
    arguments = [sys.executable, __file__, "--worker", str(m), "--gp", gp_path]
    if receiver_conditions:
        arguments.append("--receiver-conditions")
    if only_forbidden:
        arguments.append("--only-forbidden")
    with subprocess.Popen(
        arguments,
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, start_new_session=True,
    ) as worker:
        try:
            stdout, stderr = worker.communicate(timeout=timeout)
        except subprocess.TimeoutExpired:
            os.killpg(worker.pid, signal.SIGKILL)
            worker.communicate()
            return {"m": m, "verdict": "timeout"}
        if worker.returncode:
            raise RuntimeError(f"m={m}: {stderr.strip()}")
        return json.loads(stdout)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--floor", type=int, default=3)
    parser.add_argument("--ceiling", type=int, default=229)
    parser.add_argument("--timeout", type=float, default=15)
    parser.add_argument("--workers", type=int, default=3)
    parser.add_argument("--gp", default=shutil.which("gp"))
    parser.add_argument("--worker", type=int, help=argparse.SUPPRESS)
    parser.add_argument("--receiver-conditions", action="store_true",
                        help="include dominant ledgers that forbid selected repeated recipients")
    parser.add_argument("--only-forbidden", action="store_true",
                        help="run only the four restricted dominant ledgers")
    options = parser.parse_args()
    if not options.gp:
        parser.error("PARI/GP is required")
    if options.worker is not None:
        print(json.dumps(examine(options.worker, options.gp, options.receiver_conditions, options.only_forbidden)))
        return
    indices = [
        m for m in range(max(3, options.floor), options.ceiling + 1)
        if is_small_prime(m)
    ]
    method = partial(scan_one, gp_path=options.gp, timeout=options.timeout,
                     receiver_conditions=options.receiver_conditions,
                     only_forbidden=options.only_forbidden)
    with concurrent.futures.ThreadPoolExecutor(max_workers=options.workers) as executor:
        for record in executor.map(method, indices):
            print(json.dumps(record), flush=True)


if __name__ == "__main__":
    main()
