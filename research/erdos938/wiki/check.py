"""Cross-check the wiki-based two-slot test against direct enumeration."""
from math import isqrt
from csv import reader
from pathlib import Path
from bisect import bisect_right,bisect_left
root=Path(__file__).resolve().parents[1]
def clean(a,b,c):
    t=1
    while t**3<c:
        d=t**3
        u=isqrt((c-1)//d)
        if u*u*d>a and (u*u*d!=b or (u-1)**2*d>a):
            return False
        t+=1
    return True
def direct(N):
    pf={0}
    for t in range(1,N+1):
        if t**3>N:break
        pf.update(u*u*t**3 for u in range(1,isqrt(N//t**3)+1))
    return sorted(pf)
if __name__=='__main__':
    seq=direct(120)
    count=0
    for c in range(2,121):
        for a in range(c-1):
            mids=seq[bisect_right(seq,a):bisect_left(seq,c)]
            for b in range(a+1,c):
                assert clean(a,b,c)==all(m==b for m in mids)
                count+=1
    print(count,'interval tests through 120 passed')
    rows=[tuple(map(int,r)) for r in reader((root/'triples.csv').open())]
    for a,b,c,d in rows:
        assert clean(a,b,c) and c<=(isqrt(a)+2)**2 and b-a==c-b==d
    print(len(rows),'recorded triples passed')
    D=23
    for X in (10**4,10**5,10**6):
        seq=direct((2*X)**2)
        count=near=0
        for u in range(isqrt(X**2//D**3),isqrt((2*X)**2//D**3)+1):
            q=u*u*D**3
            x=isqrt(q)+1
            if not X<=x<2*X: continue
            # x-sqrt(q) < X^(-1/16), compare by exact repeated squaring
            a,b=x,1
            for _ in range(4):
                a,b=a*a+q*b*b,2*a*b
            if X*a-1>=0 and (X*a-1)**2>=X*X*b*b*q:continue
            near+=1
            j=bisect_left(seq,q)
            if seq[j-2:j+1]==[(x-2)**2,(x-1)**2,q]:
                count+=1
                assert abs((x-2)**2+q-2*(x-1)**2)==abs(2-(x*x-q))
        print('X',X,'thin targets',near,'consecutive triples',count)
