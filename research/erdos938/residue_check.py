"""Cross-check both searches and compute the lifting ranks over the prime field."""
import sympy as s
from sympy.polys.matrices import DomainMatrix
from residue_covers import count
from pathlib import Path
from quadratic import residuals,w,z

def rk(rows):return DomainMatrix.from_list(rows,s.GF(23)).rank()
def parse(t):return tuple(int(t[i:i+2]) for i in range(0,len(t),2))
def record(n,d,F,D):py.append((n,d,tuple(F),tuple(D)))
py=[]
for n in range(3,13):
    for d in range(4,4*n//3+1,2):count(n,d,record)
cpp=[(int(n),int(d),parse(F),parse(D)) for n,d,F,D in
     (line.split() for line in Path('residue_direct.log').read_text().splitlines())]
assert sorted(py)==sorted(cpp) and len(py)==len(set(py))==52
print('Both searches give the same 52 coefficient pairs')
X=s.Symbol('X')
def poly(a):return s.Poly.from_list(list(a[::-1]),X,domain=s.ZZ)
passed=0
for n,d,f,g in sorted(cpp):
    F,D=poly(f),poly(g)
    W=F**2*D**3
    I=[*range(1,n),*range(3*n+1,4*n+1)]
    # Numerical columns via exact perturbations by 23
    cols=[]
    for A,B,p,q in [(F,D,2,3),(D,F,3,2)]:
        for j in range(1,A.degree()+1):
            delta=(A+s.Poly(23*X**j,X))**p*B**q-W
            cols.append([int(delta.nth(i))//23 for i in I])
    cols.append([(int(i==4*n)-int(W.nth(i)))//23 for i in I])
    rank=rk(cols[:-1]); aug=rk(cols)
    assert rank==len(cols)-1
    if rank!=aug:
        assert (n,d)==(9,8)
        print('inconsistent lifting ranks',n,d,rank,aug)
        continue
    passed+=1
    if n%2 and d!=4:
        assert n==9 and d in (6,12)
        assert all(not (int(A.nth(i))%23) for A in [F,D] for i in range(A.degree()+1) if i%3)
assert passed==50
print('50 consistent linear systems. Odd n with d>4 requires n=9 and both factors in X^3.')
# Independent finite check of the centre equations for odd n through 11.
for n in [3,5,7,9,11]:
    F,G=residuals(n)
    assert list(s.groebner([G,w*G.diff(w),G.diff(z)],w,z,domain=s.QQ))==[1]
    out=s.resultant(F,G,z)
    assert out!=0 and not [u for u in s.ground_roots(out,w) if u>0 and s.sqrt(u).is_rational]
    central=s.ground_roots(G.subs(w,0),z)
    assert central==({1:1} if n%4==3 else {})
    print('degree',n,'derivative ideal is the unit ideal, centred shifts',central)
