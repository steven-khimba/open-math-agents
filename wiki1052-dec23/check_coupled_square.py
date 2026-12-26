"""Finite checks for CoupledSquare. These do not prove asymptotic bounds."""
from itertools import product,combinations_with_replacement
from math import prod
from sympy import factorint, n_order, primerange
def val(n,p):
    assert n
    k=0
    while n%p==0:
        k+=1
        n//=p
    return k
# Prime supports and the ternary sign restriction
count=0
for b in primerange(3,110):
    F=(3**b+1)//4
    Q=factorint(F)
    assert all(pow(3,b,q)==q-1 and (q-1)%(2*b)==0 and q%3==1 for q in Q)
    if b%8==7: assert F%8==3
    if b%8==3:
        assert F%8==7
        assert val(3**b+5,2)>=2+min(val(q+1,2) for q in Q)
    count+=1
print('Ternary prime groups',count)
# If two b survive a given precision, their difference is a multiple of 2^(k-2)
for k in range(5,18):
    sol=[b for b in range(3,20001,8) if pow(3,b,1<<k)==(1<<k)-5]
    assert all((y-x)%(1<<(k-2))==0 for x,y in zip(sol,sol[1:]))
print('Partner precisions through 17 bits')
# Check gap control for bounded digits and a final cutoff
count=0
for B in range(1,6):
    for xs in combinations_with_replacement(range(1,14),4):
        A=max(x-B*sum(xs[:i]) for i,x in enumerate(xs))
        sums={0}
        for x in xs:
            sums={u+i*x for u in sums for i in range(B+1)}
        seq=sorted(sums)
        assert seq[-1]==B*sum(xs)
        assert max(y-x for x,y in zip(seq,seq[1:]))<=A
        count+=1
print('Bounded-digit gap checks',count)
# Synthetic order groups with deliberately colliding records
total=collisions=0
for d in primerange(11,350):
    for s in (2,3):
        M=int(n_order(s,d))
        if M<24:continue
        rows=[]
        for h in range(1,5):
            c=2 if s==3 and h%2 else 1
            z=pow(c*s**h,-1,d)
            while z%2==0 or z%3==0:z+=d
            rows.append((c,z,h))
        # Equal residues may have different c, include an exact multiplicative relation
        c,z,h=rows[0]
        rows[1]=(1,(c*z)**2,2*h) if c==1 else rows[1]
        records={}
        for digits in product(range(3),repeat=4):
            key=tuple(prod(row[i]**j for row,j in zip(rows,digits)) for i in (0,1))
            H=sum(row[2]*j for row,j in zip(rows,digits))
            assert H<M and key[0]*key[1]*pow(s,H,d)%d==1
            if key in records:
                assert records[key]==H
                collisions+=1
            records[key]=H
            total+=1
print('Digit records and collisions',total,collisions)
