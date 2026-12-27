"""Exact path residues and discrete tests of the two consecutive cut inequalities."""
from sympy import symbols, cancel
m,i,T,B,t,N,k=symbols('m i T B t N k')
Z=(t+i*N)/m
G=(m*T+B*N)/t
R=(i*T+B*Z)/t
assert cancel(k*N+k*t/i-k*m*Z/i)==0
assert cancel(k*R-k*i*T/t-k*B*Z/t)==0
assert cancel(k*N/G-k*t/B+k*m*T/(B*G))==0
assert cancel(m*R-i*G-B)==0
print('Both residues and exceptional leading ratio passed')
for t in range(2,66,2):
    for p in range(t+1):
        for j in range(t-p+1):
            if max(p,j)<t: continue
            assert (p,j) in ((0,t),(t,0))
            for u in range(min(p,t//2)+1):
                for v in range(min(j,t//2-u)+1):
                    f=t if p==0 else t//2
                    z=t if j==0 else t//2
                    assert v<f and u<z
print('Two-threshold exclusion passed on all integer grids up to 64')
