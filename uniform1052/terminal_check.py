"""Check all virtual odd-multiple sublayers in the five examples."""
from fractions import Fraction
from math import prod
from replay import factor

def test(n):
    f=factor(n)
    assert prod(p**e+1 for p,e in f.items())==2*n
    used={}
    count=0
    for q,e in f.items():
        if q==2 or e==1: continue
        for t in range(1,e+1):
            if e%t or (e//t)%2==0: continue
            root=q**t
            assert (q**e+1)%(root+1)==0
            c,D=0,1
            pending=[root]
            rows=[]
            leaves=[]
            while pending:
                x=pending.pop()
                assert x not in rows
                rows.append(x)
                a=factor(x+1)
                c+=a.pop(2)
                children=[]
                for p,j in a.items():
                    if f[p]>1:
                        D*=p**j
                    else:
                        assert j==1 and used.setdefault(p,q)==q and p<x
                        children.append(p)
                pending.extend(children)
                if x!=root and not children: leaves.append(x)
            A=prod(Fraction(x+1,x) for x in rows)
            assert root*A==2**c*D and 1<A<2
            assert len(rows)<=c<=f[2]+1
            if leaves:
                L=min(leaves)
                assert L==min(rows)
                assert (A-1)*L<=2*c
                u=factor(L+1)[2]
                assert D%((L+1)//2**u)==0
            else:
                assert len(rows)==1 and 2**c*D==root+1
            print(n,q,e,t,c,D,leaves)
            count+=1
    return count

if __name__=='__main__':
    if not __debug__: raise RuntimeError('Assertions required')
    print('n q e t cost output leaves')
    print('cases',sum(test(n) for n in [6,60,90,87360,146361946186458562560000]))
