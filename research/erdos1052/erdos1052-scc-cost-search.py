#!/usr/bin/env python3
import argparse
from collections import Counter
from functools import lru_cache
from math import gcd, isqrt, prod
from sympy import factorint, isprime, primerange

@lru_cache(maxsize=16384)
def factors(value):
    out = {int(p): int(e) for p,e in factorint(value).items()}
    assert prod(p**e for p,e in out.items()) == value
    assert all(p < 2**64 and isprime(p) for p in out)
    return out

def cost(x):
    return ((x + 1) & (-x - 1)).bit_length() - 1

def prime_powers(lo, hi, forced_bases):
    assert forced_bases is not None or hi < 2**64
    bases = forced_bases if forced_bases is not None else primerange(3, hi + 1)
    for p in bases:
        p = int(p)
        q = p
        exponent = 1
        while q <= hi:
            if q >= lo:
                yield q, p, exponent
            q *= p
            exponent += 1


def walk(r, s, k, previous, used, intake, stats):
    stats['states'] += 1
    if r == s:
        if k == 0 and not (intake.keys() - used):
            yield ()
        return
    if k <= 0 or r < s:
        return
    required = dict(factors(s))
    if required.keys() & used:
        return
    for p in intake.keys() - used:
        required[p] = max(required.get(p, 0), intake[p], 2)
    if len(required) > k:
        return
    gap = r - s
    lo = max(previous + 1, (s + gap - 1) // gap, 3)
    hi = k*r // gap - 1
    # Mandatory rows contribute at most the abundance of their minimum powers.
    # The remaining optional rows still obey the ceiling from the least row.
    forced_values = [p**e for p,e in required.items()]
    num = r * prod(forced_values)
    den = s * prod(x+1 for x in forced_values)
    if num > den:
        hi = min(hi, (k-len(required))*num // (num-den) - 1)
    if lo > hi:
        return
    if k <= 2:
        if s % gap == 0:
            x = s // gap
            if x >= lo and cost(x) == k:
                fx = factors(x)
                if len(fx) == 1:
                    p, e = next(iter(fx.items()))
                    if not (required.keys() - {p}) and e >= required.get(p, 0) and p not in used:
                        yield ((x,p,e),)
        if k == 1:
            return
        value = r*s
        divisors = [1]
        for p,e in (factors(r) | factors(s)).items():
            divisors = [a*p**b for a in divisors for b in range(e+1)
                        if a*p**b <= isqrt(value)]
        for a in divisors:
            b = value // a
            x, xm = divmod(a+s, gap)
            y, ym = divmod(b+s, gap)
            if xm or ym or x < lo or y <= x or cost(x) != 1 or cost(y) != 1:
                continue
            fx, fy = factors(x), factors(y)
            if len(fx) != 1 or len(fy) != 1:
                continue
            p,e = next(iter(fx.items()))
            q,f = next(iter(fy.items()))
            if (not (required.keys() - {p,q}) and e >= required.get(p, 0)
                    and f >= required.get(q, 0) and p not in used and q not in used and p != q):
                yield ((x,p,e),(y,q,f))
        return
    stats['largest interval'] = max(stats['largest interval'], hi - lo + 1)
    forced_bases = required if len(required) == k else None
    for x,p,e in prime_powers(lo, hi, forced_bases):
        c = cost(x)
        if p in used or c > k or e < required.get(p, 0):
            continue
        # All other required primes need a different row.
        if len(required) - (p in required) > k-c:
            continue
        num, den = r*x, s*(x+1)
        d = gcd(num, den)
        for rest in walk(num//d,den//d,k-c,x,used | {p},intake,stats):
            yield ((x,p,e),) + rest


def compressed_graph(rows, incoming, outgoing):
    values = {p:x for x,p,e in rows}
    repeated = {p for x,p,e in rows if e > 1}
    if not repeated or factors(incoming).keys() - repeated:
        return None
    if factors(outgoing).keys() & values.keys():
        return None
    payments = {p:factors(x+1) for x,p,_ in rows}
    parent = {}
    for u, transfers in payments.items():
        for v in (transfers.keys() & values.keys()) - repeated:
            assert v in values and v not in parent
            parent[v] = u
    # The cut cannot begin on a simple row. Every simple row must
    # have a unique in-cut parent to reach an in-cut repeated origin.
    if any(v not in parent for v in values.keys() - repeated):
        return None
    graph = {p:set() for p in repeated}
    for p in values:
        origin = p
        while origin not in repeated:
            ancestor = parent[origin]
            assert values[ancestor] > values[origin]
            origin = ancestor
        graph[origin].update(payments[p].keys() & repeated)
    root = min(repeated)
    def reaches_all(adj):
        reached = {root}
        todo = [root]
        while todo:
            for v in adj[todo.pop()] - reached:
                reached.add(v)
                todo.append(v)
        return reached == repeated
    if not reaches_all(graph):
        return None
    reverse = {p: {q for q in graph if p in graph[q]} for p in graph}
    return graph if reaches_all(reverse) else None


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--cost', type=int, default=6)
    parser.add_argument('--gap', type=int, help='maximum 2^C-I, inclusive')
    parser.add_argument('--input-max', type=int,
                        help='scan all SCCs with input no greater than this value')
    parser.add_argument('--from-cost', type=int, default=1)
    args = parser.parse_args()
    cap = args.input_max.bit_length() if args.input_max is not None else args.cost
    for k in range(args.from_cost, cap + 1):
        stats = Counter()
        power = 2**k
        max_input = args.input_max if args.input_max is not None else power - 1
        for incoming in range((power//2 + 1) | 1, max_input + 1, 2):
            if args.gap is not None and power - incoming > args.gap:
                continue
            first = (incoming//power + 1) | 1
            for outgoing in range(first, (2*incoming - 1)//power + 1, 2):
                if gcd(incoming, outgoing) != 1:
                    continue
                if args.input_max is None and outgoing != 1:
                    continue
                for rows in walk(power*outgoing,incoming,k,0,frozenset(),factors(incoming),stats):
                    stats['candidate row sets'] += 1
                    graph = compressed_graph(rows, incoming, outgoing)
                    if graph is not None:
                        stats['valid SCCs'] += 1
                        print(k,incoming,outgoing,rows,graph,flush=True)
        print(k,dict(stats),flush=True)

if __name__ == '__main__':
    main()
