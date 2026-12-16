from itertools import product
p=23
def mul(a,b):
    return [sum(a[i]*b[j-i] for i in range(j+1) if i<len(a) and j-i<len(b))%23 for j in range(5)]
def seek(d):
    m=(46-3*d//2)//11
    n=d//11
    out=[]
    for co in product(range(p),repeat=n):
        b=[1,*co]
        c=mul(mul(b,b),b)
        a=[1]
        for j in range(1,5):
            a.append(([1,0,4,0,6][j]-mul(mul(a,a),c)[j])*12%p)
        if not any(a[m+1:]):out.append((a[:m+1],b))
    return out
if __name__=='__main__':
    for d in range(2,31,2):
        a=seek(d)
        print(d,len(a),a[:4])

def hermite():
    import sympy as s
    w=s.Symbol('w')
    m=w**23
    n=(1+w)**23
    low=s.rem((1+w)**92,m,w)
    h=s.Poly(low+m*s.rem((w**92-low)*s.invert(m,n,w),n,w),w,domain=s.ZZ)
    assert h.degree()==44
    assert (h-s.Poly((1+w)**92,w)).rem(s.Poly(m,w)).is_zero
    assert (h-s.Poly(w**92,w)).rem(s.Poly(n,w)).is_zero
    for i in range(1,45):
        assert h.nth(i)%p**((i+21)//22)==0
    assert [int(h.nth(i)//p**(i//22)%p) for i in [0,22,44]]==[1,4,6]
    print('Hermite coefficients checked')
if __name__=='__main__':
    hermite()
    assert all(not seek(d) for d in range(2,31,2))
