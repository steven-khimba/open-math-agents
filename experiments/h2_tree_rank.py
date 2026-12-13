"""Check the full transfer tree identity and both rank systems exactly."""
from itertools import product
from math import prod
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
        B = [sum(t[q] for q in sub[p]) for p in odd]
        terms = []
        for mask in product((0, 1), repeat=len(odd)):
            cut = [sub[p] for p, b in zip(odd, mask) if b]
            below = set().union(*cut)
            if len(below) != sum(map(len, cut)):
                continue
            weight = prod(w for (p, q), w in extra.items() if p in below)
            divisor = prod(w for (p, q), w in extra.items() if q in below and not mask[odd.index(q)])
            # Stopping removes all outgoing factors and restores incoming factors of strict descendants.
            coeff = (-1)**len(cut) * L * divisor
            assert coeff % weight == 0
            coeff //= weight
            assert abs(coeff) <= L**2
            coeff *= 2
            if not below:
                coeff -= L
            if len(below) == len(odd):
                coeff -= 2*L
            if coeff:
                power = a+1-sum(b*s for b, s in zip(mask, B))
                terms.append((power, mask, tuple(int(p in below) for p in odd), coeff))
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
        print(n, 'extra', L, 'terms', len(terms), 'h', h)
    assert count
    return count


if __name__ == '__main__':
    print('trees', sum(check(n) for n in (6, 60, 90, 87360, 146361946186458562560000)))
