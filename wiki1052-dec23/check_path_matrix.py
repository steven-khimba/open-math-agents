"""Small algebraic controls including cyclic payments. No primality assumptions."""
from functools import cache
from itertools import product
from math import prod
from sympy import Matrix, eye

def check(x,d,h,scale,V,g,N):
    mod=1<<N
    G=prod(a**b for a,b in zip(x,g))
    D=pow(G,-1,mod)
    n=len(x)
    zero=(0,)*n
    vals=lambda t: prod(a**b for a,b in zip(x,t))
    assert all(g[i]+sum(row[i] for row in h)<=d[i] for i in range(n))
    assert all(x[i]**d[i]>vals(h[i]) for i in range(n))
    assert all((x[i]**d[i]-scale[i]*vals(h[i])+V[i])%mod==0 for i in range(n))
    basis=list(product(*(range(b) for b in d)))
    @cache
    def reduce_word(t):
        for i,k in enumerate(t):
            if k>=d[i]:
                u=list(t)
                u[i]-=d[i]
                v=tuple(a+b for a,b in zip(u,h[i]))
                return scale[i]*reduce_word(v)-V[i]*reduce_word(tuple(u))
        return eye(len(basis)).row(basis.index(t))
    M=Matrix.vstack(*(reduce_word(tuple(a+b for a,b in zip(t,g))) for t in basis))
    w=Matrix([vals(t) for t in basis])
    assert w[0]==1 and all(z%mod==0 for z in M*w-G*w)
    det=int((eye(len(basis))-D*M).det())
    assert det%mod==0 and (det-1)%D==0
    return det==0

if __name__=='__main__':
    if not __debug__: raise RuntimeError('Assertions required')
    count=zeros=0
    for N in range(3,13):
        for x,y in product(range(5,16,2),repeat=2):
            for d,e in [(2,2),(2,3),(3,3)]:
                # Each variable supplies the other as well as a binary share.
                mod=1<<N
                V=((2*y-x**d)%mod,(4*x-y**e)%mod)
                zeros+=check((x,y),(d,e),((0,1),(1,0)),(2,4),V,(d-1,e-1),N)
                count+=1
        assert check((1+2**N,),(1,),((0,),),(2,),(1,),(1,),N)
    print('Cyclic systems',count,'vanishing determinants',zeros)
    print('Exact unit branches',10)
