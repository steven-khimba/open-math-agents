"""Finite residue and primitive root checks for LongStem.md. Python 3 standard library."""
from array import array
from functools import cache
from math import gcd, isqrt, prod

P = 1260
H = 18
N = 12_600_000

def sieve(n):
    f = array('I', range(n + 1))
    for p in range(2, isqrt(n) + 1):
        if f[p] == p:
            for j in range(p*p, n+1, p):
                if f[j] == j:
                    f[j] = p
    return f

def factors(x):
    while x > 1:
        p = spf[x]
        yield p
        x //= p

def forced(n):
    """Prime power factorisation of the lcm of p-1 for 2 primitive mod p."""
    powers = {}
    count = 0
    for p in range(3, n+1, 2):
        if spf[p] != p:
            continue
        fs = set(factors(p-1))
        if all(pow(2,(p-1)//q,p) != 1 for q in fs):
            count += 1
            for q in fs:
                power = q
                while (p-1) % (power*q) == 0:
                    power *= q
                powers[q] = max(powers.get(q,1),power)
    print('Through',n,'primitive root primes',count,'odd factors',len(powers)-1,flush=True)
    return powers

def profiles(shift, first):
    # At local scale e a term has 2^(H-e) units. The shift is g at
    # the initial window and K at the second, both reduced modulo P.
    def allowed(y):
        return all(y % p not in (0,p-1) for p in base)

    @cache
    def tails(last, y):
        out = [()]
        for e in range(last+1, H+1, 2):
            z = (y << (e-last)) - 1
            if allowed(z):
                out.extend((e,)+rest for rest in tails(e,z))
        return out

    def weight(path):
        return sum(1 << (H-e) for e in path)

    if first:
        rows = [(0,())]
        total = 1 << H
    else:
        # The old path was last seen at -1, with residue 1. K is missing.
        rows = [(weight(path),(path,)) for path in tails(-1,1) if not path or path[0] > 0]
        total = 2 << H

    for e in range(int(first),H+1,2):
        y = (1 << ((shift+e) % P)) - 1
        if not allowed(y):
            if not first and e == 0:
                return []
            continue
        choices = [((1 << (H-e))+weight(rest),(e,)+rest) for rest in tails(e,y)]
        if first or e > 0:
            choices.append((0,()))
        updated = []
        for a,paths in rows:
            for b,path in choices:
                used = a+b
                new = paths + ((path,) if path else ())
                # Each path already present can add <1 beyond H. Further
                # starts from e+2 onwards add <=(2/3)*2^(H-e) in total.
                if used < total <= used + len(new) + 2 + 2*(1 << (H-e))//3:
                    updated.append((used,new))
        rows = updated
    # The unseen starts above H add at most 4/3 units, with the
    # positive normalisation error below 1/3 of one unit.
    return [paths for used,paths in rows if total <= used + len(paths) + 2]

def eliminate(bound, limit, terms):
    period = prod(forced(bound).values())
    assert period % P == 0
    witnesses = [p for p in range(3,limit+1,2)
                 if spf[p] == p and pow(2,period%(p-1),p) == 1]
    by_gcd = by_row = 0
    for t in range(1,terms+1):
        j = P*t+1
        if gcd(j,period) > 1:
            by_gcd += 1
            continue
        # If K=j-2, the leaf at K must also have prime index.
        length = 10 if gcd(j-2,period) > 1 else 8
        for p in witnesses:
            z = pow(2,j,p)-2
            if any(((z << h)+1) % p == 0 for h in range(length)):
                by_row += 1
                break
        else:
            raise AssertionError(('unresolved index',j))
    print('Excluded t=1..',terms,'by gcd',by_gcd,'by row',by_row,flush=True)
    return P*(terms+1)-2  # last scale guaranteed before the next possible K

if __name__ == '__main__':
    spf = sieve(N)
    base = [p for p in range(3,2000,2) if spf[p]==p and pow(2,P,p)==1]
    print('Base screen primes',base,flush=True)
    initial = [g for g in range(0,P,4) if profiles(g,True)]
    print('Initial residues',initial,flush=True)
    assert initial == [0]
    second = {k:v for k in range(1,P,2) if (v:=profiles(k,False))}
    print('Second residues and profile counts', {k:len(v) for k,v in second.items()},flush=True)
    assert set(second) == {1,P-1}
    for paths in second[1]:
        assert paths[1][:10] == tuple(range(10))
    for paths in second[P-1]:
        assert paths[1][:2] == (0,1)
        assert paths[2][:8] == tuple(range(2,10))
    assert eliminate(1259,20_000,285) >= 360_000
    assert eliminate(360_000,1_000_000,10_000) >= N
    powers = forced(N)
    assert len(powers)-1 == 77926
    print('All checks passed')
