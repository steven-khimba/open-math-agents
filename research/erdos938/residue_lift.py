from residue_covers import P, count
from math import gcd
from functools import reduce

def mul(A,B):
    C=[0]*(len(A)+len(B)-1)
    for i,a in enumerate(A):
        for j,b in enumerate(B):C[i+j]+=a*b
    return C

def test(n,d,F,D):
    # Both F,D use constant 1, W=F²D³. Coefficients through the TOP
    # are variables, including their leading coefficients.
    W=mul(mul(F,F),mul(D,mul(D,D)))
    pos=list(range(1,n))+list(range(3*n+1,4*n+1))
    assert all((W[i]-int(i==4*n))%P==0 for i in pos)
    M=mul(mul(F,D),D)
    cols=[]
    for A,r,c in [(D,len(F),2),(F,len(D),3)]:
        T=mul(M,A)
        for j in range(1,r):
            cols.append([c*T[i-j]%P if j<=i<j+len(T) else 0 for i in pos])
    rhs=[(int(i==4*n)-W[i])//P%P for i in pos]
    rows=list(map(list,zip(*cols,rhs)))
    for i in range(len(cols)):
        t=next(j for j in range(i,len(rows)) if rows[j][i])
        rows[i],rows[t]=rows[t],rows[i]
        rows[i]=[x*pow(rows[i][i],-1,P)%P for x in rows[i]]
        for j in range(len(rows)):
            if j!=i:
                rows[j]=[(x-rows[j][i]*y)%P for x,y in zip(rows[j],rows[i])]
    if any(row[-1] for row in rows[len(cols):]):return
    e=reduce(gcd,[i for i,x in enumerate(W) if x%P])
    print('lift',n,d,e,F,D)
if __name__=='__main__':
    for n in range(3,13):
        for d in range(4,4*n//3+1,2):
            print(n,d,count(n,d,test),flush=True)
