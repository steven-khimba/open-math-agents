"""Erdos 1052, test 4. Run python3 -B ten/04_reciprocity.py from research root."""
from collections import Counter
from itertools import combinations, product
from math import prod
from pathlib import Path
import sys

from sympy import primerange

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'experiments'))
from upn import KNOWN_UPNS, factorization


def v2(n):
    assert n > 0
    return (n & -n).bit_length() - 1


def chi2(p):
    return int(p % 8 in (3, 5))


def sgn(p):
    return (p >> 1) & 1


def order2(p, q):
    """The valuation of the order, including 0 for odd order."""
    y = pow(p, (q - 1) >> v2(q - 1), q)
    k = 0
    while y != 1:
        assert k < v2(q - 1)
        y = y * y % q
        k += 1
    return k


def solve_gf2(rows, n):
    """Rows as pairs (bit mask, right hand side). Return nullity or -1."""
    pivots = {}
    for mask, bit in rows:
        while mask:
            i = mask.bit_length()
            if i not in pivots:
                pivots[i] = mask, bit
                break
            u, b = pivots[i]
            mask ^= u
            bit ^= b
        else:
            if bit:
                return -1
    return n - len(pivots)


def higher_row(i, p, m, h, s):
    """Solve the 2-primary discrete-log row at odd vertex i."""
    bound = s[i]
    total = 0
    possibilities = {0}
    modulus = 1 << s[i]
    for j,k in enumerate(m[i]):
        if not k:
            continue
        if m[j][i]:
            # y_ji has additive order 2**h[j] in Z/2**s[i].
            base = 1 << (s[i]-h[j])
            step = 2*base
        else:
            base = chi2(p[i]) if j==0 else int(h[i]==s[j]) ^ (sgn(p[i]) & sgn(p[j]))
            step = 2
        total += k*base
        bound = min(bound, v2(k*step))
        if modulus <= 16:
            # Independent direct sumset against the coset calculation.
            possibilities = {(u+k*y)%modulus for u in possibilities for y in range(base,modulus,step)}
    soluble = total % (1<<bound) == 0
    if modulus <= 16:
        assert soluble == (0 in possibilities)
    if not soluble:
        assert p[i]%8==1 and m[0][i]
        assert all(m[j][i] or not (m[i][j]&1) for j in range(1,len(p)))
    return soluble


def check(p, e, m, stats):
    # Index 0 denotes the prime 2. Equal odd labels are allowed for abstract
    # graphs and denote distinct primes in the same congruence class.
    odd = range(1, len(p))
    t = [0] + [v2(p[i] + 1) if e[i] % 2 else 1 for i in odd]
    assert sum(t) == e[0] + 1
    assert all(sum(row[j] for row in m) == e[j] for j in odd)
    assert all(m[i][i] == 0 and m[i][0] == t[i] for i in range(len(p)))
    stats['all'] += 1
    h = [1 + v2(k) for k in e]
    s = [0] + [v2(p[i] - 1) for i in odd]
    if any(h[i] > s[j] for i in range(len(p)) for j in odd if m[i][j]):
        return
    stats['threshold'] += 1
    if any(int(h[0] == s[j]) != chi2(p[j]) for j in odd if m[0][j]):
        return
    stats['binary_sign'] += 1
    pairs = list(combinations(odd, 2))
    mutual_ok = all((int(h[i] == s[j]) ^ int(h[j] == s[i])) == (sgn(p[i]) & sgn(p[j]))
                    for i, j in pairs if m[i][j] and m[j][i])
    # Full matrix, with one independent variable for each directed symbol.
    x = {(i, j): 1 << k for k, (i, j) in enumerate((i,j) for i in odd for j in odd if i != j)}
    rows = [(x[i,j] ^ x[j,i], sgn(p[i]) & sgn(p[j])) for i,j in pairs]
    rows.extend((x[i,j], int(h[i] == s[j])) for i,j in x if m[i][j])
    free = sum(not (m[i][j] or m[j][i]) for i,j in pairs)
    assert solve_gf2(rows, len(x)) == (free if mutual_ok else -1)
    if not mutual_ok:
        return
    stats['mutual'] += 1
    parity_ok = True
    local_ok = True
    for i in odd:
        rows.append((sum(x[j,i] for j in odd if m[i][j] % 2), (t[i] & 1) * chi2(p[i])))
        # Independently substitute the expected symbol for every outgoing edge.
        parity = (t[i] & 1) * chi2(p[i])
        for j in odd:
            if m[i][j] % 2:
                parity ^= int(h[i] == s[j]) ^ (sgn(p[i]) & sgn(p[j]))
        parity_ok &= parity == 0
        mod = 1 << (h[i] + 2)
        value = (1 << t[i]) * prod(pow(p[j], m[i][j], mod) for j in odd)
        local = (value - pow(p[i], e[i], mod) - 1) % mod == 0
        assert local == (parity == 0)
        local_ok &= local
    assert solve_gf2(rows, len(x)) == (free if parity_ok else -1)
    if parity_ok:
        stats['matrix'] += 1
    if local_ok:
        stats['odd_dyadic'] += 1
        assert parity_ok
        higher_ok = all(higher_row(i,p,m,h,s) for i in odd)
        if higher_ok:
            stats['higher_rows'] += 1
        if (prod(pow(p[j], m[0][j], 8) for j in odd) - pow(2, e[0], 8) - 1) % 8 == 0:
            stats['dyadic_and_binary'] += 1
            nonempty = all(any(m[i][1:]) or (e[i]==1 and s[i]==1) for i in odd)
            if nonempty:
                stats['baseline_nonterminal_filter'] += 1
                stats['higher_nonterminal_filter'] += int(higher_ok)
            if higher_ok:
                stats['higher_and_binary'] += 1
                return free


def controls():
    for n in KNOWN_UPNS:
        f = factorization(n)
        p = sorted(f)
        e = [f[i] for i in p]
        out = [factorization(i ** k + 1) for i, k in zip(p, e)]
        assert all(set(row) <= set(f) for row in out)
        m = [[u.get(q, 0) for q in p] for u in out]
        nullity = check(p, e, m, Counter())
        assert nullity is not None
        for i in range(len(p)):
            for j in range(1, len(p)):
                if m[i][j]:
                    assert order2(p[i], p[j]) == 1 + v2(e[i])
        print('known', n, 'odd vertices', len(p)-1, 'QR nullity', nullity)


def enumerate_graphs():
    # 3 labelled odd vertices. Each incoming total is split among 3 sources.
    # Representatives 3,5,7,9 are taken modulo 16, sufficient for these e.
    parts = {k: [z for z in product(range(k+1), repeat=3) if sum(z)==k]
             for k in (1, 2, 3)}
    stats = Counter()
    for labels, exps in product(product((3,5,7,9), repeat=3), product((1,2,3), repeat=3)):
        t = [v2(p+1) if e % 2 else 1 for p,e in zip(labels,exps)]
        p = (2, *labels)
        e = (sum(t)-1, *exps)
        for (u,v,w), (x,y,z), (a,b,c) in product(*(parts[k] for k in exps)):
            m = ((0,u,x,a), (t[0],0,y,b), (t[1],v,0,c), (t[2],w,z,0))
            check(p, e, m, stats)
    assert stats['all'] == 4**3 * (3+6+10)**3
    print('abstract graphs, cumulative except matrix vs odd_dyadic', dict(stats))


def primes_audit():
    ps = list(map(int, primerange(2, 200)))
    stats = Counter()
    misses = {}
    for p, q in product(ps, ps[1:]):
        if p == q:
            continue
        s = v2(q-1)
        r = order2(p,q)
        x = int(pow(p,(q-1)//2,q) == q-1)
        assert x == (r == s)
        if p == 2:
            assert x == chi2(q)
        else:
            assert (x ^ int(order2(q,p)==v2(p-1))) == (sgn(p) & sgn(q))
        for e in range(1, 13):
            h = 1 + v2(e)
            exact = pow(p,e,q)==q-1
            assert not exact or r == h
            stats['all'] += 1
            if h > s:
                continue
            stats['threshold'] += 1
            if x != (h == s):
                continue
            stats['Legendre'] += 1
            if r != h:
                misses.setdefault('higher', (p,e,q,r,h))
                continue
            stats['higher'] += 1
            if not exact:
                misses.setdefault('odd_part', (p,e,q,r,h))
                continue
            stats['exact'] += 1
            if p==2:
                continue
            for f in range(1,13):
                sp = v2(p-1)
                revbit = x ^ (sgn(p) & sgn(q))
                force = revbit and sp==1+v2(f) and f % ((p-1)>>sp)==0
                reverse = pow(q,f,p)==p-1
                assert not force or reverse
                stats['reverse_trials'] += 1
                stats['forced_reverse'] += int(force)
                stats['true_reverse'] += int(reverse)
    print('ordered distinct p,q<200, q odd, e,f in 1..12', dict(stats))
    print('false positives (p,e,q,r,h)', misses)


def higher_patterns():
    # Prime extension with fixed 5,17. Test all 2-primary order prescriptions
    # both ways, plus 2 into q, for q = 9 mod 16. Here s_q = 3.
    expected = {(a,b,c,d,e) for a,b,c,d,e in product(range(3),range(5),range(4),range(4),range(3))
                if (a==2)==(c==3) and (b==4)==(d==3)}
    first = {}
    count = 0
    for q in map(int, primerange(3, 2_000_001)):
        if q%16 != 9:
            continue
        count += 1
        pattern = (order2(q,5), order2(q,17), order2(5,q), order2(17,q), order2(2,q))
        assert pattern in expected
        first.setdefault(pattern,q)
    assert set(first)==expected
    print('q=9 mod 16, up to 2,000,000. Primes',count,'allowed',len(expected),
          'observed',len(first),'last first occurrence',max(first.values()))


def artificial_family():
    # For every H>=3. A formal incidence matrix and order prescription, no
    # claim of true divisibility. Check H=3..7 as executable controls.
    for H in range(3,8):
        a = 1 << H
        k = a+1
        label = 1 + (1 << (H+2))
        p = [2]+[label]*k
        E = a//2 - 1
        # Binary targets indexed E and E+1 (zero-based odd indices).
        p[E+2] = ((1+(1<<a))*pow(label,-1,1<<(a+1))) % (1<<(a+1))
        assert p[E+2] % (1 << (H+3)) == label
        e = [a]+[E]*k
        m = [[0]*(k+1) for _ in p]
        for i in range(k):
            m[i+1][0] = 1
            for d in range(1,E+1):
                src = 0 if d==E and i in (0,1) else i+1
                m[src][(i+d)%k+1] += 1
        free = check(p,e,m,Counter())
        assert free is not None
        # y[i][j] is the log of i modulo j projected to Z/2**(H+2).
        modulus = 1 << (H+2)
        y = [[0]*(k+1) for _ in p]
        for j in range(1,k+1):
            if m[0][j]:
                y[0][j] = 2
                y[j%k+1][j] = modulus-2
            for i in range(1,k+1):
                if m[i][j]:
                    y[i][j] = modulus//2
        for i in range(k+1):
            if i:
                assert sum(u*y[j][i] for j,u in enumerate(m[i]))%modulus==0
            mod = 1 << (H+1 if i else a+1)
            assert (prod(pow(p[j], u, mod) for j,u in enumerate(m[i]))-pow(p[i],e[i],mod)-1)%mod==0
            for j in range(1,k+1):
                if i!=j:
                    r = H+2-v2(y[i][j]) if y[i][j] else 0
                    assert (r == 1+v2(e[i])) == bool(m[i][j])
                    assert r < v2(p[j]-1) and not chi2(p[j]) and not sgn(p[j])
        print('formal family H', H, 'a', a, 'k', k, 'E', E, 'QR nullity', free)


def higher_obstruction():
    """A strongly connected test graph that passes parity with no empty rows."""
    for H in range(3,8):
        a = 1 << H
        k = a+1
        label = 1 + (1 << (H+2))
        p = [2]+[label]*k
        p[4] = ((1+(1<<a))*pow(label,-1,1<<(a+1))) % (1<<(a+1))
        e = [a,2,4]+[1]*(k-2)
        m = [[0]*(k+1) for _ in p]
        for j in range(1,k+1):
            m[j][0] = 1
        m[0][1] = m[0][4] = m[1][2] = m[2][1] = m[2][3] = 1
        m[3][2] = 2
        for j in range(4,k+1):
            m[j][j+1 if j<k else 2] = 1
        for i in range(k+1):
            assert any(m[i][1:])
            mod = 1 << (H+1 if i else a+1)
            assert (prod(pow(p[j], u, mod) for j,u in enumerate(m[i]))-pow(p[i],e[i],mod)-1)%mod==0
        stats = Counter()
        assert check(p,e,m,stats) is None
        assert stats['dyadic_and_binary']==1 and stats['higher_and_binary']==0
        s = [0]+[v2(u-1) for u in p[1:]]
        h = [1+v2(u) for u in e]
        assert [i for i in range(1,k+1) if not higher_row(i,p,m,h,s)] == [1]
        print('higher obstruction H',H,'only row 1 fails, h_2',h[0],'h_q',h[2])


if __name__ == '__main__':
    controls()
    enumerate_graphs()
    primes_audit()
    higher_patterns()
    artificial_family()
    higher_obstruction()
