from moments import mul,power
from torus import families
p=23
def elimination(rows,n):
    k=0
    for j in range(n):
        i=next((i for i in range(k,len(rows)) if rows[i][j]),None)
        if i is None:continue
        rows[k],rows[i]=rows[i],rows[k]
        inv=pow(rows[k][j],-1,p)
        rows[k]=[x*inv%p for x in rows[k]]
        for i in range(len(rows)):
            if i==k:continue
            u=rows[i][j]
            if u:rows[i]=[(x-u*y)%p for x,y in zip(rows[i],rows[k])]
        k+=1
    return k
def at(F,j):return F[j] if 0<=j<len(F) else 0
def check(h):
    inds=list(range(23))+list(range(70,92))
    V=power(h,13)
    # D^23 over the integers
    A=[1]
    for _ in range(23):
        a=[0]*(len(A)+4)
        for i,x in enumerate(A):
            for j,y in enumerate(h):a[i+j]+=x*y
        A=a
    M=[[at(V,i-j) for j in range(40)]+[((int(i==0)-A[i])//23)%p] for i in inds]
    assert elimination(M,40)==40
    if any(row[-1] for row in M[40:]):return
    B=[r[-1] for r in M[:40]]
    T=[(x+y*13)%p for x,y in zip(power(h,22),mul(B,power(h,12))+[0])]
    J=[[at(V,i-j) for j in range(40)]+[at(T,i-j) for j in range(4)] for i in inds]
    return elimination(J,44)
if __name__=='__main__':
    for groups in families():
        if any(n!=23 for b,n in groups):continue
        h=[1]
        for b,n in groups:h=mul(h,b)
        r=check(h)
        if r:print(h,r)
