from gaussian_controls import brute,prime,recover,combinations,prod
import twists as T
def cases():
    primes=[q for q in range(5,230,8) if prime(q)]
    for H in combinations(primes,5):
        for S,Z,C in recover(H):
            for t in (2,3,4):
                A,B=(S,Z) if t%2 else (Z,S)
                if brute(A,B,C,t):
                    yield H,A,B,C,t
def diag(A,B,C,t):
    return ((1 if t%2 else 4)*prod(C)**2,-prod(A)**2,prod(B)**2)
if __name__=='__main__':
    rows=list(cases())
    assert len(set(r[0] for r in rows))==70
    T.rank={}
    print(len(rows))
    for H,A,B,C,t in rows:
        T.primes=list(H)
        D=diag(A,B,C,t)
        ds=T.curves(D)
        T.rank_bounds(ds)
        print(H,D,t,[T.rank[x] for x in ds],flush=True)
