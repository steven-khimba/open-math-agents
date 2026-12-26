from sympy import symbols, Poly
X=symbols('X')
def val(n,p):
    k=0
    while n%p==0:
        n//=p
        k+=1
    return k
def check(f):
    for n,b in [(1,0),(2,1),(3,0),(4,3),(5,1),(6,3)]:
        assert Poly(f.subs(X,2**b*X**n),X).is_irreducible,(f,n,b)
counts=[0,0]
tests=0
for c in range(1,50,3):
    if val(4*c-1,3)!=1: continue
    for B in range(3,60,3):
        if val(c,2)!=val(B,2): continue
        for z in range(1,130):
            K,r=divmod(z*z*(z*z+4*c-1),4*B*B)
            if r or K%4!=3: continue
            assert z%3==0 and val(K,3)%2
            prod=1
            for s in [z,-z]:
                t=1+s
                d=c+(s*s+s)//2
                f=X**2-t*X+d
                prod*=f
                if counts[z%2]<8 and (t%2 or d%2):
                    check(f)
                    tests+=6
                    if t%2 and t%9!=7:
                        for m in [6,12,36]:
                            check(f+m)
                            tests+=6
            assert (prod-(X**2-X+c)**2-B*B*K).expand()==0
            counts[z%2]+=1
for B,c in [(3,1),(6,4),(12,4)]:
    for K in range(3,40,4):
        f=(X**2-X+c)**2+B*B*K
        if Poly(f,X).is_irreducible:
            check(f)
            tests+=6
assert min(counts)>0
print("Split identities by z parity (even, odd)", counts)
print("Irreducible subdivision checks",tests)
