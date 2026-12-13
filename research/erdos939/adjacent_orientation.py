from adjacent_local import *
from gaussian_rows import equations, prime_data, product
def choices(row):
    H,a,b,c,t,(U,V,F,G),D=row
    A,B,C=[{p for p in H if n%p==0} for n in (a,b,c)]
    for bits in product([0,1],repeat=len(A)):
        x={p:int(U%p==0 or F%p==0) for p in H}
        x.update(zip(sorted(A),bits))
        if any(equations(A,B,C,t,x)):continue
        h,k=1,0
        for p in sorted(A):
            m,n,_=prime_data(p)
            if x[p]:n=-n
            h,k=h*m-k*n,h*n+k*m
        assert h*h+k*k==a
        yield h,k
def oriented(row,q,z):
    h,k=z
    j=prime_data(q)[2]
    U,V,F,G=row[-2]
    sq={x*x%q for x in range(q)}
    for u,w in images(row,q):
        r=[u*U,w*V,(u+w)*F,(u-w)*G]+[(u+i*w)*(h+i*k) for i in [j,-j]]
        if len({x%q in sq for x in r if x%q})==1:yield u,w
if __name__=='__main__':
    for i,row in enumerate(readrows('adjacent_local.log')):
        for z in choices(row):
            print(i,z,next((q for q in range(5,500,4) if prime(q) and q not in row[0] and not list(oriented(row,q,z))),None))
