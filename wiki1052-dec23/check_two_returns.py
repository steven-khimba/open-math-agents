from itertools import product
from math import prod
from fractions import Fraction
from sympy import factorint, isprime
counts=dict(trees=0,branches=0,pure=0,shared=0,split=0)
for n in (6,60,90,87360,146361946186458562560000):
    Q={int(q):int(q**e) for q,e in factorint(n).items()}
    assert prod(x+1 for x in Q.values())==2*n
    a=Q[2].bit_length()-1
    t={q:((x+1)&-(x+1)).bit_length()-1 for q,x in Q.items()}
    edge={(q,int(r)):int(r**e) for q,x in Q.items() for r,e in factorint(x+1).items()}
    odd=sorted(set(Q)-{2})
    for choices in product(*[[p for p in Q if (p,q) in edge] for q in odd]):
        parent=dict(zip(odd,choices))
        branches={}
        for q in odd:
            path=[q]
            while parent[path[-1]]!=2 and parent[path[-1]] not in path:
                path.append(parent[path[-1]])
            if parent[path[-1]]!=2: break
            branches.setdefault(path[-1],[]).append(q)
        else:
            counts['trees']+=1
            W=V=1
            for root,vs in branches.items():
                counts['branches']+=1
                w=prod(Q[q]//edge[parent[q],q] for q in vs)
                selected=sorted(vs,key=t.get,reverse=True)[:2]
                T=sum(t[q] for q in selected)
                v=prod((Q[q]+1)//(2**(t[q] if q in selected else 0)*prod(
                    edge[q,r] for r in vs if parent[r]==q)) for q in vs)
                assert Fraction(2**T*v,w*edge[2,root])==prod(Fraction(Q[q]+1,Q[q]) for q in vs)
                W*=w
                V*=v
                counts['split']+=w>1
                counts['shared']+=len(selected)==2
                if w*v==1:
                    counts['pure']+=1
                    assert len(vs)<=2
                    if len(vs)==1: assert Q[root]==3
                    else:
                        s=t[next(q for q in vs if q!=root)]
                        assert isprime(s) and t[root]<=2
                        assert Q[root]==2**t[root]*(2**s-1)-1
            F=a+1-sum(sum(sorted((t[q] for q in vs),reverse=True)[:2]) for vs in branches.values())
            assert V*((2**a+1)//prod(edge[2,r] for r in branches))==2**F*W
print(counts)
assert min(counts.values())>0
