"""Audit the local halving estimate on synthetic divisibility triples."""
from math import gcd


def audit(M):
    hits = 0
    for d in range(1,M+1,2):
        for f in range(1,M+1,2):
            if gcd(d,f)>1:
                continue
            for g in range(1,M+1,2):
                if gcd(f,g)>1:
                    continue
                for u in range(1,16):
                    Y = (f<<u)-g
                    if Y<=4*M*M:
                        continue
                    for t in range(1,36):
                        X = (d<<t)-f
                        if X<=Y or X%Y:
                            continue
                        assert t>u
                        assert ((d*g<<(t-u))-f*f)%Y == 0
                        assert 2**(2*u) <= 2*M*M*2**t
                        hits += 1
    return hits


if __name__ == '__main__':
    print('strict divisor triples',sum(audit(M) for M in (1,3,7,15,31)))
