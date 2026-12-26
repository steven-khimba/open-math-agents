"""Exact controls for SparseComplement.md. Run without Python -O."""
import ast
from pathlib import Path
from itertools import product
from math import prod, isqrt

known = ast.literal_eval(next(x.value for x in ast.parse(
    Path(__file__).with_name('check_height.py').read_text()).body
    if isinstance(x, ast.Assign) and x.targets[0].id == 'known'))

def check(a,D,w,B,t):
    q=B*2**t-1
    assert (w*2**a+D+w)%q==0
    if B==1:
        assert t <= (w*2**a+D+w).bit_count() <= 2*w.bit_count()+D.bit_count()
    k,j=divmod(a,t)
    vals=[w*2**j+(D+w)*B**k,w+(D+w)*2**(t-j)*B**(k+1)]
    assert all(v>=q and v%q==0 for v in vals)
    assert min(vals) <= (D+2*w)*B**(k+1)*2**(t//2)
    terms=[(a,w),(0,w)]+[(i,1) for i in range(D.bit_length()) if D>>i&1]
    residues=sorted(i%t for i,c in terms)
    gap,start=max((y-x,y%t) for x,y in zip(residues,residues[1:]+[residues[0]+t]))
    b=(-start)%t
    K=(a+b)//t
    assert gap*len(terms)>=t and K<=k+1
    v=0
    for i,c in terms:
        h,r=divmod(i+b,t)
        assert h<=K and r<=t-gap
        v+=c*2**r*B**(K-h)
    assert v%q==0 and q<=v<=(2*w+D.bit_count())*2**(t-gap)*B**K
    return b!=0

rows=0
for e in known:
    a=e[2]
    Y=2**a+1
    X={p:p**i for p,i in e.items() if p!=2}
    n=2**a*prod(X.values())
    assert Y*prod(x+1 for x in X.values())==2*n
    S={p for p in X if Y%p==0}
    T=sorted(X.keys()-S)
    t={p:((x+1)&-(x+1)).bit_length()-1 for p,x in X.items()}
    h={p:(x+1)>>t[p] for p,x in X.items()}
    B={q:(q+1)>>t[q] for q in T}
    C=sum(t[p] for p in S)
    N=sum(B[q]>1 for q in T)
    W=n//(2**a*Y*prod(T))
    choices=[[p for p in X if h[p]%q==0] for q in T]
    assert all(choices)
    for parents in product(*choices):
        f=dict(zip(T,parents))
        u={p:h[p]//prod(q for q in T if f[q]==p) for p in X}
        WS,WT=(prod(u[p] for p in group) for group in (S,T))
        assert W==WS*WT and n==2**a*Y*W*prod(T)
        assert WT**19*(162*prod(T)*2**N)**20 >= (9**N*2**sum(t[q] for q in T))**20
        for r in S:
            rows+=1
            D=Y
            while D%r==0:
                D//=r
            w=X[r]//(Y//D)
            assert W%w==0 and D*X[r]==Y*w
            M0=sum(B[q]==1 and f[q]!=r for q in T)
            assert 2**(20*C) <= 4**(20*(N+M0+4))*WS**19
            assert prod(q for q in T if f[q]!=r)<=2*D*W**2*prod(B.values())
            for q in T:
                if f[q]==r:
                    check(a,D,w,B[q],t[q])
print(len(known),'known examples,',rows,'distinguished seed rows passed')

count=rotated=mersenne=0
for t,B in product(range(1,14),range(1,22)):
    q=B*2**t-1
    if q<3 or any(q%i==0 for i in range(2,isqrt(q)+1)):
        continue
    for a,w in product(range(1,33),range(1,16,2)):
        D=(-w*(2**a+1))%q
        if D%2==0:
            D+=q
        for d in range(D,min(2**a,2*q+D+1),2*q):
            rotated+=check(a,d,w,B,t)
            count+=1
            mersenne+=B==1
print(count,'synthetic multiples,',rotated,'nonzero rotations,',mersenne,'Mersenne cases passed')
