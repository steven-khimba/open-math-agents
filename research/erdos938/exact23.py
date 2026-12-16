"""Independent, lower-endpoint certificate for the van Doorn D=23 example."""
from math import isqrt

def verify():
    x,y=5,1
    for _ in range(11):
        x,y=24*x+115*y,5*x+24*y
    assert y%23==0 and x*x-23*y*y==2
    low,mid,high=(x-2)**2,(x-1)**2,(x-1)**2+2*x-3
    assert high==23**3*(y//23)**2==x*x-2 and low+high==2*mid
    # Deliberately use a different rectangular split from the C++ scan.
    B=40_000_000
    A=isqrt((high-1)//(B+1)**3)
    assert (A+1)**2*(B+1)**3>=high
    print('x',x,'cutoffs',A,B,flush=True)
    for b in range(1,B+1):
        d=b*b*b
        a=isqrt(low//d)+1
        q=a*a*d
        assert (a-1)**2*d<=low<q
        assert q>=high or (q==mid and (a+1)**2*d>=high), (a,b,q)
    print('small cube factors checked',B,flush=True)
    for a in range(1,A+1):
        d=a*a
        # The floating estimate is a hint only. The integer inequalities
        # certify the exact floor and abort if the hint missed by more than one.
        z=low//d
        r=int(z**(1/3))
        if (r+1)**3<=z:r+=1
        elif r**3>z:r-=1
        assert r**3<=z<(r+1)**3
        b=max(r,B)+1
        q=d*b**3
        assert q>=high or (q==mid and d*(b+1)**3>=high), (a,b,q)
    print('remaining square coefficients checked',A)
    print('only interior value',mid)
if __name__=='__main__':
    if not __debug__:raise SystemExit('Python assertions required')
    verify()
