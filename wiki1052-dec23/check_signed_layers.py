"""Independent controls for SignedLayers.md, run with assertions enabled."""
from collections import Counter
from itertools import product
from math import gcd, prod
from random import Random
from sympy import factorint

stats = Counter()

# Breadth-first shortest paths in Z/(2^N+1), with cost one per signed bit.
# Each power is already represented by a step because 2^N = -1.
for N in range(3, 21):
    modulus = 2**N+1
    steps = [sign*2**i for sign in (-1,1) for i in range(N)]
    seen = bytearray(modulus)
    seen[0]=1
    frontier = [0]
    targets = {N//m: modulus//(2**(N//m)+1)
               for m in range(3,N+1,2) if N%m==0}
    distance = 0
    while targets:
        nxt = []
        distance += 1
        for u in frontier:
            for step in steps:
                v = (u+step)%modulus
                if not seen[v]:
                    seen[v] = 1
                    nxt.append(v)
        assert nxt
        for B,F in list(targets.items()):
            if any(not v%F for v in nxt):
                assert distance == (N//B if B>1 else (N+1)//2)
                stats['exact shortest signed weights'] += 1
                del targets[B]
        frontier = nxt

# Exact positive digit counts and independent signed-weight checks.
def naf(x):
    count=0
    while x:
        if x%2:
            count+=1
            x -= 2-x%4
        x//=2
    return count

rng=Random(1052)
for B,m in product(range(1,45), range(3,52,2)):
    F=(2**(B*m)+1)//(2**B+1)
    assert F.bit_count()==1+B*((m-1)//2)
    for j in [1,2,2**B-1,2**B+1,2**B+3,rng.getrandbits(115)]:
        if j%(2**B+1):
            assert naf(j*F)>=(m if B>1 else (m+1)//2)
            stats['signed multiples']+=1

# Recursively represent a cleared deviation J*(M-1) by shifted signed
# coefficients. A pair (shift,c) represents c*2^shift. A separate constant
# entry of magnitude J is used only when multiplying subtrees.
def expand(E,J,children):
    factors=[[(0,d)]+terms for d,terms in children]
    den=prod(d for d,_ in children)
    terms=[]
    if 2*E!=1+J:
        terms.append((0,(2*E-1-J)*den))
    for selection in product(*(enumerate(f) for f in factors)):
        if any(i for i,_ in selection):
            terms.append((1+sum(s for _,(s,c) in selection),
                          E*prod(c for _,(s,c) in selection)))
    return den*J,terms

def value(pair):
    d,terms=pair
    return d + sum(c<<s for s,c in terms)

for _ in range(2000):
    levels=[]
    for i in range(rng.randrange(1,12)):
        children=[levels.pop() for _ in range(rng.randrange(len(levels)+1))]
        E,J = rng.choice([1,1,1,7,13]),rng.choice([1,1,1,7,13])
        pair=expand(E,J,[u for u,b,w in children])
        sites=int(E*J>1)+sum(b for u,b,w in children)
        budget=E*J*prod(w for u,b,w in children)
        assert value(pair)==2*E*prod(value(u) for u,b,w in children)-pair[0]//J
        assert len(pair[1])+1<=2**sites
        assert all(abs(c)<=budget*2**sites for s,c in pair[1])
        stats['formal expansion nodes']+=1
        levels.append((pair,sites,budget))

def val(x,p):
    k=0
    while x%p==0:
        k+=1
        x//=p
    return k

for n in (6,60,90,87360,146361946186458562560000):
    X={int(q):int(q**e) for q,e in factorint(n).items()}
    assert prod(x+1 for x in X.values())==2*n
    a=val(n,2)
    k=2**val(a,2)
    paid={p:{int(q):int(q**e) for q,e in factorint(x+1).items() if q!=2}
          for p,x in X.items()}
    for ell,r in factorint(a//k).items():
        for j in range(1,r+1):
            for h in range(j,r+1):
                Q=k*ell**j
                B=a//ell**(r+1-j)
                m=ell**(h-j+1)
                F=(2**(B*m)+1)//(2**B+1)
                gamma=gcd(F,ell**(h-j+1))
                high={p for p in X if p%(2*Q)==1 and (2**B+1)%p}
                seed={p:w for p,w in paid[2].items() if F%p==0 and p!=ell}
                assert set(seed)<=high and F==gamma*prod(seed.values())
                # Enumerate distinct forests reachable through selected edges.
                todo={frozenset()}
                seen=set()
                while todo:
                    edges=todo.pop()
                    if edges in seen: continue
                    seen.add(edges)
                    par=dict(edges)
                    todo.update(edges|{(p,2)} for p in seed if p not in par)
                    todo.update(edges|{(p,v)} for v in par for p in paid[v]
                                if p in high and p not in par)
                    M={p:paid[v][p] for p,v in par.items()}
                    J={p:X[p]//M[p] for p in par}
                    E={v:(X[v]+1)//(2*prod(M[p] for p in par if par[p]==v)) for v in par}
                    E0=prod(w for p,w in seed.items() if par.get(p)!=2)
                    assert all(u%Q==1 for u in list(J.values())+list(E.values())+[E0])
                    def tree(v):
                        sub=expand(E[v],J[v],[tree(p) for p in par if par[p]==v])
                        assert value(sub)==sub[0]*M[v]
                        return sub
                    roots=[tree(v) for v in par if par[v]==2]
                    A=E0*prod(E.values())
                    W=prod(J.values())
                    assert gamma*E0*prod(value(u) for u in roots)==W*F
                    assert gcd(W,2**B+1)==1
                    sites=sum(E[v]*J[v]>1 for v in par)
                    assert (Q+1)**sites<=A*W
                    terms=prod(len(t)+1 for d,t in roots)
                    assert terms<=2**sites
                    target=F.bit_count() if W==1 else (m if B>1 else (m+1)//2)
                    assert target<=terms*(gamma*A*W*2**sites).bit_length()
                    stats['actual forest and interval pairs']+=1
                    stats['nonempty actual forests']+=bool(par)
                    stats['partial actual forests']+=W>1
print(dict(stats))

# All choices at all odd recipients for the unrestricted signed theorem.
counts=Counter()
for n in (6,60,90,87360,146361946186458562560000):
    X={int(q):int(q**e) for q,e in factorint(n).items()}
    a=val(n,2)
    R=a+2-len(X)
    paid={p:{int(q):int(q**e) for q,e in factorint(x+1).items() if q!=2}
          for p,x in X.items()}
    for m in range(3,a+1,2):
        if a%m: continue
        B=a//m
        old=2**B+1
        F=(2**a+1)//old
        gamma=prod(q**val(m,q) for q in X if old%q==0)
        options={q:([2] if old%q==0 else [p for p in X if q in paid[p]]) for q in X if q!=2}
        for suppliers in product(*options.values()):
            parent=dict(zip(options,suppliers))
            M={q:paid[p][q] for q,p in parent.items()}
            G=prod(X[q]//M[q] for q in parent)
            roots={q for q in parent if parent[q]==2 and old%q}
            V=set(roots)
            while True:
                more={q for q,p in parent.items() if p in V}
                if more<=V: break
                V|=more
            J={v:X[v]//M[v] for v in V}
            E={v:(X[v]+1)//(2*prod(M[q] for q in V if parent[q]==v)) for v in V}
            E0=F//(gamma*prod(M[r] for r in roots))
            A=E0*prod(E.values())
            W=prod(J.values())
            assert A<=G*2**R and W<=G and gcd(W,old)==1
            def evaltree(v):
                sub=expand(E[v],J[v],[evaltree(q) for q in V if parent[q]==v])
                assert value(sub)==sub[0]*M[v]
                return sub
            trees=[evaltree(r) for r in roots]
            assert gamma*E0*prod(value(u) for u in trees)==F*W
            leaves=[E[v] for v in V if v not in parent.values()]
            assert len(set(leaves))==len(leaves) and all(x>=2 for x in leaves)
            s=sum(E[v]*J[v]>1 for v in V)
            assert prod(len(u[1])+1 for u in trees)<=2**s
            counts['unrestricted selections']+=1
            counts['reached partial powers']+=W>1
            counts['reached forks']+=any(list(parent.values()).count(v)>1 for v in V)
print(dict(counts))

# Partial prime-power trees using actual local prime-power identities.
# These have unspecified external inputs and exits, not global solutions.
for a,root,children in [(5,11,[61]),(7,43,[25,37])]:
    F=(2**a+1)//3
    assert F==root and root**2+1==2*prod(children)
    sub=[expand((y+1)//2,1,[]) for y in children]
    pair=expand(1,root,sub)
    assert pair[0]==root and value(pair)==F*root
    assert any(c<0 for s,c in pair[1])
    assert len(pair[1])+1<=2**(len(children)+1)
    assert naf(value(pair))>=(a+1)//2
    print('Local signed expansion',a,root,children,pair)
