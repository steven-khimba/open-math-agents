from collections import Counter
from functools import lru_cache
from itertools import combinations
from math import prod

EXAMPLES = [
    (1, {3: 1}),
    (2, {3: 1, 5: 1}),
    (1, {3: 2, 5: 1}),
    (6, {3: 1, 5: 1, 7: 1, 13: 1}),
    (18, {3: 1, 5: 4, 7: 1, 11: 1, 13: 1, 19: 1, 37: 1, 79: 1, 109: 1, 157: 1, 313: 1}),
]

@lru_cache(maxsize=None)
def factor(value):
    assert value >= 1
    result = {}
    q = 2
    while q*q <= value:
        while value % q == 0:
            value //= q
            result[q] = result.get(q, 0) + 1
        q += 1
    if value > 1:
        result[value] = 1
    return result

@lru_cache(maxsize=None)
def weight_prime(p):
    if p == 2:
        return Counter()
    result = weight_factored(factor(p+1))
    result[p] += 1
    return result

def weight_factored(factorization):
    result = Counter()
    for p, exponent in factorization.items():
        for q, amount in weight_prime(p).items():
            result[q] += exponent * amount
    return result

def reach_simple(seed, simple):
    found = set()
    pending = list(seed)
    while pending:
        p = pending.pop()
        if p in simple and p not in found:
            found.add(p)
            pending.extend(factor(p+1))
    return found

def order_mod(p, q):
    value = p % q
    index = 1
    while value != 1:
        value = value*p%q
        index += 1
        assert index < q
    return index

for a, exponents in EXAMPLES:
    full_rows = [2**a] + [p**e for p, e in exponents.items()]
    N = prod(full_rows)
    assert prod(x+1 for x in full_rows) == 2*N
    simple = {p for p, e in exponents.items() if e == 1}
    repeated = set(exponents) - simple
    seed = factor(2**a+1)
    F = reach_simple(seed, simple)
    G = simple - F
    incoming = Counter(seed)
    for p in F:
        incoming.update(factor(p+1))
    binary = {p: incoming[p] for p in repeated}
    outstanding = {p: exponents[p] - binary[p] for p in repeated}
    assert all(v >= 0 for v in outstanding.values())
    D = prod(p**e for p,e in binary.items())
    E = prod(p**e for p,e in outstanding.items())
    U = Counter()
    for p in repeated:
        U.update(factor(p**exponents[p]+1))
    e_weight = weight_factored(outstanding)
    u_weight = weight_factored(U)
    assert u_weight == e_weight + Counter(G)
    assert weight_factored(seed) == weight_factored(binary) + Counter(F)
    odd_repeat = weight_factored({p:1 for p in repeated if exponents[p] % 2})
    odd_repeated = set(p for p in repeated if exponents[p] % 2)
    peeled_output = U.copy()
    peeled_outstanding = outstanding.copy()
    for p in odd_repeated:
        peeled_output.subtract(factor(p + 1))
        if peeled_outstanding[p] == 0:
            peeled_output[p] += 1
        else:
            peeled_outstanding[p] -= 1
    assert min(peeled_output.values(), default=0) >= 0
    assert weight_factored(peeled_output) == weight_factored(peeled_outstanding) + Counter(G | odd_repeated)
    for size in range(len(F)+1):
        for subset in combinations(F,size):
            if any(weight_prime(p)[q] for p in subset for q in subset if p != q):
                continue
            restricted_budget = prod(
                r**exponent for r, exponent in outstanding.items()
                if any(weight_prime(r)[q] for q in subset)
            )
            overlap = prod(q**u_weight[q] for q in subset)
            assert overlap <= restricted_budget <= E
            assert all(odd_repeat[p] <= u_weight[p] for p in subset)

    for p in repeated:
        direct_output = factor(p**exponents[p] + 1)
        descendants = reach_simple(direct_output, G)
        output = Counter(direct_output)
        for q in descendants:
            output.update(factor(q + 1))
        transfer = {r: output[r] for r in repeated}
        assert weight_factored(direct_output) == weight_factored(transfer) + Counter(descendants)

    simple_excess = {
        group: sum(1 - sum(e for q,e in factor(p+1).items() if q != 2) for p in group)
        for group in (frozenset(F), frozenset(G))
    }
    assert sum(e for p,e in U.items() if p != 2) - sum(outstanding.values()) == simple_excess[frozenset(G)]
    assert sum(e for p,e in seed.items() if p != 2) - sum(binary.values()) == simple_excess[frozenset(F)]
    mandatory_layers = 0
    for p in repeated:
        e = exponents[p]
        odd_part = e // (e & -e)
        divisor_count = sum(odd_part % d == 0 for d in range(1, odd_part + 1))
        mersenne = set(factor(p+1)) == {2}
        mandatory_layers += max(1, divisor_count - (e % 2 == 1 and mersenne))
    residual_terminals = [p for p in G if set(factor(p+1)) == {2}]
    assert mandatory_layers <= sum(outstanding.values()) + len(residual_terminals)

    residual_cost = sum(factor(p**exponents[p]+1).get(2,0) for p in repeated | G)
    repeated_cost = sum(factor(p**exponents[p]+1).get(2,0) for p in repeated)
    assert residual_cost == (D-1).bit_length()
    roots = []
    maximum = max(repeated, default=1)
    for p in repeated:
        e = exponents[p]
        phase = e & -e
        m = e//phase
        for d in range(1,m+1):
            order = 2*phase*d
            if m%d or order <= maximum:
                continue
            q = next(q for q in factor(p**e+1) if q > maximum and order_mod(p,q)==order)
            roots.append((q,order))
    assert len({q for q,order in roots}) == len(roots)
    used = set()
    charged = 0
    empty_cost = 0
    empty_floor = 1
    for q,order in roots:
        tree = reach_simple([q], G)
        assert q in tree and not used & tree
        used |= tree
        if any(set(factor(p+1)) & repeated for p in tree):
            charged += 1
        else:
            cost = sum(factor(p+1).get(2,0) for p in tree)
            assert 2**cost > q > order
            empty_cost += cost
            empty_floor *= order+1
    assert charged <= sum(outstanding.values())
    assert empty_cost <= residual_cost-repeated_cost
    assert empty_floor <= 2**empty_cost
    least = sorted(order+1 for q,order in roots)[:max(0,len(roots)-sum(outstanding.values()))]
    assert prod(least) <= 2**(residual_cost-repeated_cost)
    print(N, 'a', a, 'D', D, 'E', E, 'counts', (len(F),len(G),len(roots),charged))
