"""Finite exact checks of the two-factor proof and the general lifting argument."""
from itertools import product
from math import prod
from sympy import Poly, symbols, isprime, n_order, Matrix

X = symbols('X')
def poly(v):
    h,i,j=v
    def part(h,i,j):
        return 2**max(h,0)*X**max(i,0)*(2*X-1)**max(j,0)*(2*X-2)**max(-j,0)
    return Poly(part(h,i,j)-part(-h,-i,-j),X,domain='ZZ')

def vectors(d,s,t):
    # Search by cube shells, retaining a single representative of each sign.
    for L in range(1,80):
        for i,j in product(range(-L,L+1), repeat=2):
            h=(-s*i-t*j+L)%d-L
            while h<=L:
                v=(h,i,j)
                if max(map(abs,v))==L and v>(0,0,0):
                    yield v,L
                h+=d
def check_two():
    count=bad=0
    for s in range(2,12):
        for t in range(s+1,19):
            r=2*(2**s-1)*(2**t-1)-1
            if not isprime(r): continue
            d=int(n_order(2,r))
            if d%2 or d>300000: continue
            stream=vectors(d,s,t)
            u,l=next(stream)
            v,b=next((v,b) for v,b in stream if Matrix([u,v]).rank()==2)
            assert (l*b)**3<=27*d*d
            A,B=map(poly,(u,v))
            G=A.gcd(B).primitive()[1]
            bad+=int(G.degree()>0)
            assert G.eval(2**s)%r and A.eval(2**s)%r==B.eval(2**s)%r==0
            assert A.exquo(G).resultant(B.exquo(G))%r==0
            assert r.bit_length()-1<=16*l*b and (s+t)**3<77**3*(d//2)**2
            count+=1
    assert count
    print('two-child prime cases', count, 'nonconstant gcd',bad)
    # Force each exceptional circle case with two independent equations.
    for k,H in [(2,2*X**2-1),(3,None),(4,None)]:
        A=poly((1,1,1)) if k==4 else poly((2,2,2)) if k==2 else poly((4,4,4))
        B=poly((0,k,-k))
        G=A.gcd(B).primitive()[1]
        assert G.degree()>0
        if H is not None: assert G.rem(Poly(H,X)).is_zero
        print('synthetic order dividing',k,'gcd',G.as_expr())

def lift_test():
    # M triangular. Solve a_i log Z_i + log Z_(i+1) = -h_i log 2
    # backwards in the group of principal units, using exact modular powering.
    count=loss=0
    for p,v in [(3,4),(5,3),(7,3),(11,2)]:
        P=p**v
        d=int(n_order(2,P))
        for k in range(1,5):
            for diag in product((1,2,p),repeat=k):
                delta=prod(diag)
                j=diag.count(p)
                if 2*j>=v: continue
                t=[d//p + i + 2 for i in range(k)]
                h=[(-(a*t[i]+(t[i+1] if i+1<k else 0))+d//2)%d-d//2 for i,a in enumerate(diag)]
                b=[0]*k
                for i in reversed(range(k)):
                    b[i]=(-delta*h[i]-(b[i+1] if i+1<k else 0))//diag[i]
                assert all(diag[i]*b[i]+(b[i+1] if i+1<k else 0)==-delta*h[i] for i in range(k))
                # Lift corrections by finite principal-unit logarithms base 1+p.
                mod=p**(v+j+1)
                order=mod//p
                g=1+p
                log2d=next(e for e in range(0,order,p**(v-1)) if pow(g,e,mod)==pow(2,d,mod))
                corr=[0]*k
                for i in reversed(range(k)):
                    rhs=-(h[i]+diag[i]*t[i]+(t[i+1] if i+1<k else 0))//d*log2d
                    if i+1<k: rhs-=corr[i+1]
                    if diag[i]==p:
                        assert rhs%p==0
                        corr[i]=rhs//p
                    else: corr[i]=rhs*pow(diag[i],-1,order)%order
                Z=[pow(2,t[i],mod)*pow(g,corr[i],mod)%mod for i in range(k)]
                for i,z in enumerate(Z):
                    assert (z-2**t[i])%p**(v-j)==0
                    loss+=int((z-2**t[i])%P!=0)
                    assert pow(z,diag[i],mod)*(Z[i+1] if i+1<k else 1)%mod==pow(2,-h[i],mod)
                    assert pow(z,delta,mod)==pow(2,b[i],mod)
                count+=1
    assert loss
    print('principal-unit lifts',count,'coordinates losing precision',loss)

if __name__=='__main__':
    check_two()
    lift_test()
