from sympy import factorint, n_order
from math import log, prod
from collections import Counter
counts=Counter()
for n in (6,60,90,87360,146361946186458562560000):
    Q={int(q):int(q**f) for q,f in factorint(n).items()}
    assert prod(x+1 for x in Q.values())==2*n
    edges={q:{int(r):int(r**v) for r,v in factorint(x+1).items()} for q,x in Q.items()}
    for p in Q:
        def walk(path):
            q=path[-1]
            for r in edges[q]:
                if r==p:
                    nodes=path[1:]
                    A=B=C=1
                    h=int(factorint(edges[q][p])[p])
                    A=(Q[q]+1)//p**h
                    for a,b in reversed(list(zip(nodes,nodes[1:]))):
                        I=Q[b]//edges[a][b]
                        O=(Q[a]+1)//edges[a][b]
                        A,B,C=O*A,O*B+I*C,I*C
                    X=edges[p][nodes[0]]
                    C*=Q[nodes[0]]//X
                    assert C*X==A*p**h-B and B<=2*A*C
                    counts['paths']+=1
                    counts['multiple vertices']+=len(nodes)>1
                    counts['extra copies']+=C>1
                    counts['repeated powers']+=any(Q[z]!=z for z in nodes)
                    counts['binary start']+=p==2
                    d=int(n_order(p,X))//2
                    assert pow(p,d,X)==X-1
                    k=(2*d+h)//(2*h)
                    rem=d-k*h
                    z=p**rem*B**k+A**k if rem>=0 else B**k+p**(-rem)*A**k
                    assert z%X==0
                    H=h*log(p)
                    V=log(4*A*C)
                    if H>4*V:
                        assert H**2<=14*d*log(p)*V
                    continue
                if r!=2 and r not in path:
                    walk(path+[r])
        walk([p])
assert min(counts.values())>0
print(dict(counts))
