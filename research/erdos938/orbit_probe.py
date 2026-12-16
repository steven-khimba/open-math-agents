"""Finite field test using the normal form z^4+a z^2+1."""
from sympy import primerange
def run(p):
    h=p//2
    nr=next(i for i in range(2,p) if pow(i,h,p)==p-1)
    def add(x,y):return (x%p+y%p)%p+p*((x//p+y//p)%p)
    def mul(x,y):
        a,b=x%p,x//p
        c,d=y%p,y//p
        return (a*c+b*d*nr)%p+p*((a*d+b*c)%p)
    def inv(x):
        a,b=x%p,x//p
        return mul(a+p*(-b%p),pow(a*a-b*b*nr,-1,p))
    def plus(A,B):
        return [add(x,y) for x,y in zip(A+[0]*max(0,len(B)-len(A)),B+[0]*max(0,len(A)-len(B)))]
    def scale(A,x):return [mul(x,a) for a in A]
    def times(A,B):
        R=[0]*(len(A)+len(B)-1)
        for i,a in enumerate(A):
            if a:
                for j,b in enumerate(B):R[i+j]=add(R[i+j],mul(a,b))
        return R
    def times_s_minus(A,B):return plus([0]+A,scale(B,p-1))
    v=[[2],[0,1]]
    w=[[0],[1]]
    for j in range(2,h+1):
        for seq in v,w:seq.append(times_s_minus(seq[-1],seq[-2]))
    # constant term of (y + a + 1/y)^h
    from math import comb
    P=[0]*(h+1)
    for i in range(h//2+1):P[h-2*i]=comb(h,2*i)*comb(2*i,i)%p
    def val(a):
        u=0
        for c in P[::-1]:u=add(mul(a,u),c)
        return u
    roots=[a for a in range(p*p) if not val(a)]
    assert len(roots)==h
    bad=[]
    for a in roots:
        L=[1]
        for j in range(h):L=times(L,[1,a,1])
        assert not L[h]
        T=U=[]
        for j in range(1,h+1):
            b=mul(L[h+j],pow(2*j,-1,p))
            T=plus(T,scale(w[j],b))
            U=plus(U,scale(v[j],b))
        M=times([p-4,0,1],T)
        M=scale(M,inv(M[-1]))
        N=len(M)-1
        def rem(A):
            A=A[:]
            while len(A)>N:
                c=A.pop()
                if c:
                    off=len(A)-N
                    for i,b in enumerate(M[:-1]):A[i+off]=add(A[i+off],mul(mul(p-1,c),b))
            return A+[0]*(N-len(A))
        r=rem([1]);basis={}
        for i in range(1,N+1):
            r=rem(times(r,U))
            b=r[:]
            for j in range(N):
                if not b[j]:continue
                if j not in basis:
                    basis[j]=scale(b,inv(b[j]))
                    break
                b=plus(b,scale(basis[j],mul(p-1,b[j])))
            else:
                bad.append((a,i,N))
                break
    print(p,len(roots),len(bad),bad[:10],flush=True)
if __name__=='__main__':
    for p in primerange(5,74):run(p)
