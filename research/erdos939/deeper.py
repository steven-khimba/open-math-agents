from fermat_lift import *
from itertools import product
def deep(row,r):
    q,p,k,s,t,*e=row
    bases=(2,q,p)
    assert r in bases and k==0 and L%(r-1)==0
    V=[e]
    M=L
    for j in range(1,4):
        U=[]
        mods=[r**(j+1)]+aux(r**j)
        for v in V:
            T=[tuple(x+M*i for x,i in zip(v,d)) for d in product(range(r),repeat=3)]
            for m in mods:
                T=[z for z in T if (pow(2,z[0],m)+s*pow(q,z[1],m)+t*pow(p,z[2],m))%m==0]
                if not T:break
            U+=T
        print(row,r,j,len(U))
        if not U:return True
        V=U;M*=r
    return False
if __name__=='__main__':
    for line in open('fermat_correct.log'):
        if line.startswith('Counter'):break
        row=list(map(int,line.split()))
        q,p=row[:2]
        if p>10000:continue
        if (q,p) in [(7,13),(17,71)]:assert deep(row,13 if q==7 else 17)
        else:print('pending',row)
