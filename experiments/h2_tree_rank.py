"""Check the full transfer tree identity and both rank systems exactly."""
from itertools import product
from fractions import Fraction
from math import gcd, lcm, prod
from sympy import Matrix, factorint


def check(n):
    X = {int(p): int(p**e) for p, e in factorint(n).items()}
    a = X[2].bit_length()-1
    assert prod(x+1 for x in X.values()) == 2*n
    odd = sorted(set(X)-{2})
    t = {p: ((X[p]+1) & -(X[p]+1)).bit_length()-1 for p in odd}
    edges = {(p, int(q)): int(q**e) for p in X
             for q, e in factorint(X[p]+1).items() if q != 2}
    count = 0
    for parents in product(*[[p for p, q in edges if q == v] for v in odd]):
        selected = set(zip(parents, odd))
        sub = {p: {p} for p in X}
        for _ in odd:
            for p, q in selected:
                sub[p].update(sub[q])
        if len(sub[2]) != len(X):
            continue
        count += 1
        extra = {e: w for e, w in edges.items() if e not in selected}
        L = prod(extra.values())
        parent = dict(zip(odd, parents))
        den = prod(w for (p, q), w in extra.items() if q not in sub[p])
        num = prod(w for (p, q), w in extra.items() if p not in sub[parent[q]])
        ratios = []
        B = [sum(t[q] for q in sub[p]) for p in odd]
        costs = dict(zip(odd,B))
        width = sum(len(sub[p]) == 1 for p in odd)
        h = (2*den*(4*width*num+2)).bit_length()-1
        path = {}
        for v in sorted(odd,key=costs.get):
            k = costs[v]
            low = {p for p in odd if costs[p]<k}
            high = set(X)-low
            F = prod(w for (p,q),w in edges.items() if p in low and q in high)
            assert den%F == 0
            s = sum(t[p] for p in low)
            tail = sum(Fraction(1,X[p]+1) for p in high)
            assert 1 <= (max(1,Fraction(2**s*F,2))+1)*tail
            assert tail*2**k <= 4*width*num+2
            outside = low-sub[v]
            assert t[v] <= h+sum(t[p] for p in outside)
            path[v] = 1+sum(path[p] for p in outside)
            assert t[v] <= h*path[v]
        seq = []
        for _ in odd:
            seq.append(1+sum(seq[-width:]))
        assert a+1 <= h*sum(path.values()) <= h*(seq[-1]*2-1)
        assert sum(path.values()) <= sum(seq[-width:])
        terms = []
        for mask in product((0, 1), repeat=len(odd)):
            cut = [sub[p] for p, b in zip(odd, mask) if b]
            below = set().union(*cut)
            if len(below) != sum(map(len, cut)):
                continue
            weight = prod(w for (p, q), w in extra.items() if p in below)
            divisor = prod(w for (p, q), w in extra.items() if q in below and not mask[odd.index(q)])
            # Stopping removes all outgoing factors and restores incoming factors of strict descendants.
            ratios.append(Fraction(divisor, weight))
            coeff = (-1)**len(cut) * den * divisor
            assert coeff % weight == 0
            coeff //= weight
            assert abs(coeff) <= den*num
            coeff *= 2
            if not below:
                coeff -= den
            if len(below) == len(odd):
                coeff -= 2*den
            if coeff:
                power = a+1-sum(b*s for b, s in zip(mask, B))
                terms.append((power, mask, tuple(int(p in below) for p in odd), coeff))
        assert lcm(*(r.denominator for r in ratios)) == den
        assert lcm(*(r.numerator for r in ratios)) == num
        children = {p: [q for q in odd if parent[q] == p] for p in X}

        def raw(p):
            outgoing = prod(w for (u, v), w in extra.items() if u == p)
            incoming = prod(w for (u, v), w in extra.items() if v in children[p])
            return Fraction(outgoing, incoming)

        def norm(p):
            return int(p != 2) + raw(p)*prod(norm(q) for q in children[p])

        constant = (-1)**len(children[2])*raw(2)
        exact = den*(2*norm(2)-1-2*abs(constant)+2*abs(constant-1))
        assert exact == sum(abs(c) for _, _, _, c in terms)
        assert gcd(*(c for _, _, _, c in terms)) == 1
        terms.sort()
        h = sum(abs(c) for _, _, _, c in terms).bit_length()-1
        rows = [[], []]
        total = 0
        for i, term in enumerate(terms):
            total += term[-1] << term[0]
            if i+1 == len(terms) or terms[i+1][0]-term[0] > h:
                assert total == 0
            else:
                for j in (1, 2):
                    rows[j-1].append([x-y for x, y in zip(terms[i+1][j], term[j])])
        assert all(Matrix(r).rank() == len(odd) for r in rows)
        print(n, 'extra', L, 'den', den, 'num', num, 'terms', len(terms), 'h', h)
    assert count
    return count


if __name__ == '__main__':
    print('trees', sum(check(n) for n in (6, 60, 90, 87360, 146361946186458562560000)))
