"""Check singular degree-20 quartic residual pairs modulo sqrt(23)^3."""
from itertools import product
from math import gcd
from pathlib import Path
import runpy
import subprocess
import sys

P = 23
lib = runpy.run_path(str(Path(__file__).with_name('dec16-degree16.py')))
mul, power, parse = (lib[k] for k in ('mul', 'power', 'parse_poly'))
slots = [*range(1,20), *range(61,81)]


def nullspace(rows):
    a = [[x % P for x in row] for row in rows]
    width = len(a[0])
    pivots = []
    for c in range(width):
        r = len(pivots)
        i = next((i for i in range(r,len(a)) if a[i][c]), None)
        if i is None:
            continue
        a[r],a[i] = a[i],a[r]
        inv = pow(a[r][c],-1,P)
        a[r] = [inv*x % P for x in a[r]]
        for i,row in enumerate(a):
            if i != r and row[c]:
                a[i] = [(x-row[c]*y) % P for x,y in zip(row,a[r])]
        pivots.append(c)
    result = []
    for c in sorted(set(range(width))-set(pivots)):
        vector = [0]*width
        vector[c] = 1
        for i,j in enumerate(pivots):
            vector[j] = -a[i][c] % P
        result.append(vector)
    return result


def at(poly,i):
    return poly[i] if 0 <= i < len(poly) else 0


def dot(a,b):
    return sum(x*y for x,y in zip(a,b,strict=True)) % P


def lift(f,d):
    f2,d2,d3 = power(f,2),power(d,2),power(d,3)
    w=mul(f2,d3)
    lf,ld=mul(f,d3),mul(f2,d2)
    j=[[*(2*at(lf,k-i) for i in range(1,len(f))),
        *(3*at(ld,k-i) for i in range(1,len(d)))] for k in slots]
    rhs=[int(k==80)-at(w,k) for k in slots]
    assert all(r%P==0 for r in rhs)
    rhs=[r//P for r in rhs]
    kernel,left=nullspace(j),nullspace(list(zip(*j)))
    assert all(dot(row,x)==0 for x in kernel for row in j)
    assert all(dot(col,x)==0 for x in left for col in zip(*j))
    if not kernel:
        period=lib['support_period'](f,d)
        assert gcd(2*20,period)>1
        return f'regular, imprimitive support of period {period}'
    q1,q2,q3=d3,mul(f,d2),mul(f2,d)
    survivors=[]
    for coeff in product(range(P),repeat=len(kernel)):
        x=[sum(z*v[i] for z,v in zip(coeff,kernel)) % P for i in range(len(j[0]))]
        u,v=[0]+x[:len(f)-1],[0]+x[len(f)-1:]
        u2,uv,v2=mul(q1,power(u,2)),mul(q2,mul(u,v)),mul(q3,power(v,2))
        right=[r-at(u2,k)-6*at(uv,k)-3*at(v2,k) for r,k in zip(rhs,slots)]
        if all(dot(test,right)==0 for test in left):
            survivors.append(coeff)
    assert len(kernel)==2 and not survivors
    return f'nullity {len(kernel)}, lifts surviving mod pi^3 {len(survivors)}'


def main():
    out=subprocess.check_output([sys.argv[1],'20','4'],text=True)
    tested=0
    for line in out.splitlines():
        if line.startswith('pair '):
            _,n,d,A,B=line.split()
            assert (int(n),int(d))==(20,4)
            print(lift(parse(A),parse(B)))
            tested+=1
    assert tested==int(out.splitlines()[-1].split()[-1])==4


if __name__=='__main__':
    main()
