"""Finite controls for square spacing, odd factors and whole path expansion."""
from collections import Counter
from math import prod
from sympy import factorint, primerange
stats=Counter()
for p in (2,3,5,7,11,13,17,19):
    for x in range(1,270):
        if x%p==0:continue
        for y in range(x+1,275):
            if (y*y-x*x)%p:continue
            M=p
            while (y*y-x*x)%(M*p)==0:M*=p
            D=M//2 if p==2 else M
            assert (y-x)%D==0 or (y+x)%D==0
            assert x+y>=D
            stats['square pairs']+=1
            if (y-x)%M and (y+x)%M:stats['binary loss']+=1
for w in range(9,240,2):
    for l in primerange(3,35):
        F=(w**l+1)//(w+1)
        assert 2*F>w**(l-1) and 2*w**(l-2)>l
        for r in factorint(w+1):
            z=F
            while z%r==0:z//=r
            assert F//z<=l
            stats['lift checks']+=1
for n in (6,60,90,87360,146361946186458562560000):
    Q={int(q):int(q**e) for q,e in factorint(n).items()}
    assert prod(x+1 for x in Q.values())==2*n
    edge={q:{int(r):int(r**e) for r,e in factorint(X+1).items()} for q,X in Q.items()}
    for p in Q:
        def walk(vs):
            q=vs[-1]
            if p in edge[q]:
                M=edge[q][p]
                A,E=(Q[q]+1)//M,1
                assert Q[q]+E==M*A
                for x,y in reversed(list(zip(vs,vs[1:]))):
                    o=(Q[x]+1)//edge[x][y]
                    A,E=A*o,E*o+1
                    assert Q[x]+E==M*A and 1<=E<2*A
                stats['whole paths']+=1
                if any(v<Q[v] for v in vs):stats['repeated']+=1
                if p!=2:stats['odd starts']+=1
            for r,P in edge[q].items():
                if r!=2 and r!=p and r not in vs and P==Q[r]:walk(vs+[r])
        for r,P in edge[p].items():
            if r!=2 and P==Q[r]:walk([r])
for p,e,q,f in [(2,3,3,2),(2,9,3,3),(5,3,3,2)]:
    Q=q**f
    assert (p**e+1)%Q==0 and (p**e+1)%(Q*q)!=0
    assert (Q+1)%p==0
    u=Q+1
    while u%p==0:u//=p
    assert q<=8*u
    stats["synthetic repeated loops"]+=1
print(dict(stats))
assert min(stats.values())>0
