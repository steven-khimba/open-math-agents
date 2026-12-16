"""Enumerate normalised reciprocal reductions of fixed-field covers."""
from itertools import product
from math import gcd
P=23
def trim(a):
    while a and not a[-1]: a.pop()
    return a
def gcddeg(a,b):
    a,b=a[:],b[:]
    while b:
        inv=pow(b[-1],-1,P)
        while len(a)>=len(b):
            q=a[-1]*inv%P
            for i,c in enumerate(reversed(b)):a[-i-1]=(a[-i-1]-q*c)%P
            trim(a)
        a,b=b,a
    return len(a)-1
def recips(n,s):
    if n==0:
        if s==1:yield [1]
        return
    for v in product(range(P),repeat=(n-1)//2):
        a=[1,*v]
        b=[s*i%P for i in a[::-1]]
        if n%2:yield a+b
        elif s==1:
            for j in range(P):yield a+[j]+b
        else:yield a+[0]+b
def count(n,d,visit=None):
    f=2*n-3*d//2
    hits={}
    for s in [1,-1]:
        flip=(f//2-(f%2==0 and s==-1))<d//2
        a,b,sa,sb,p,q=(f,d,s,1,2,3) if flip else (d,f,1,s,3,2)
        # A^p B^q = 1 mod z^n, determine B from A by logarithmic differentiation
        co=[[((q*(k-j)+p*j)*pow(-q*k,-1,P))%P for j in range(1,min(k,a)+1)] for k in range(1,n)]
        for A in recips(a,sa):
            B=[1]
            for k,cs in enumerate(co,1):
                v=sum(c*A[j]*B[k-j] for j,c in enumerate(cs,1))%P
                if k>b and v:break
                if 2*k>=b and k<=b and (v-sb*(B[b-k] if 2*k>b else v))%P:break
                B.append(v)
            else:
                B=B[:b+1]+[sb*B[b-j]%P for j in range(n,b+1)]
                if b==0 and sb==-1:continue
                F,D=(A,B) if flip else (B,A)
                r=gcddeg(F,D)
                if visit:visit(n,d,F,D)
                hits[r]=hits.get(r,0)+1
                if r:print('collision',n,d,F,D,r,flush=True)
    return hits
if __name__=='__main__':
    for n in range(3,13):
        for d in range(4,4*n//3+1,2):
            print(n,d,count(n,d),flush=True)
