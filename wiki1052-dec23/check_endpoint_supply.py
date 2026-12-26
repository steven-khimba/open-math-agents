from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
from math import prod
from sympy import factorint, isprime, n_order
stats=Counter()
records=defaultdict(set)
def record(h,u,steps):
    A,B=u,1
    for o in steps:
        A,B=A*o,B*o+1
    X=(A<<h)-B
    assert 0<B<=2*A and (A<<h)==X+B
    m=(4*A).bit_length()
    records[Fraction(A<<h,B+1)].add((h,u,m,X))
    stats['synthetic chains']+=1
for h,u,k in product(range(3,23),range(1,28,2),range(5)):
    for steps in product([2,4,6],repeat=k):
        record(h,u,steps)
for z,group in records.items():
    if len(group)<2:continue
    stats['non-singleton classes']+=1
    m=max(x[2] for x in group)
    hs=[x[0] for x in group]
    assert max(hs)-min(hs)<=2*m
    for u in set(x[1] for x in group):
        assert len({x[0] for x in group if x[1]==u})<=2*m+1
    stats['different h']+=max(hs)>min(hs)
for q in range(3,600,2):
    if not isprime(q):continue
    for e in range(1,21):
        X=q**e
        t=(X+1)&-(X+1)
        u=(X+1)//t
        assert t<=q+1
        if t>=2*u:
            assert e==1
            stats['prime forced']+=1
        stats['prime powers']+=1
for n in (6,60,90,87360,146361946186458562560000):
    Q={int(q):int(q**e) for q,e in factorint(n).items()}
    assert prod(x+1 for x in Q.values())==2*n
    a=Q[2].bit_length()-1
    edges={q:{int(r):int(r**e) for r,e in factorint(x+1).items()} for q,x in Q.items()}
    def walk(path):
        q=path[-1]
        h=edges[q][2].bit_length()-1
        u=(Q[q]+1)>>h
        A,B,C=u,1,1
        for x,y in reversed(list(zip(path,path[1:]))):
            I=Q[y]//edges[x][y]
            O=(Q[x]+1)//edges[x][y]
            A,B,C=A*O,B*O+C*I,C*I
        X=edges[2][path[0]]
        C*=Q[path[0]]//X
        assert A%u==0 and C*X+B==A<<h and B+C<=4*A*C
        d=int(n_order(2,path[0]))//2
        if a%path[0]:
            assert (X-1)%d==0 and ((A<<h)-(B+C))%d==0
        stats['actual paths']+=1
        for r in edges[q]:
            if r!=2 and r not in path:walk(path+[r])
    for q in edges[2]:walk([q])
assert min(stats.values())>0
print(dict(stats))
