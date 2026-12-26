"""Use PARI's proven primality test on every factor before classifying a root."""
import subprocess,json
from math import prod
from collections import Counter
import sys
limit=int(sys.argv[1]) if len(sys.argv)>1 else 250
def factor_all(ns):
    ns=sorted(set(ns))
    if not ns:return {}
    line='v=['+','.join(map(str,ns))+'];for(i=1,#v,f=factor(v[i]);for(j=1,matsize(f)[1],if(!isprime(f[j,1]),error("uncertified")));print(Vec(f[,1]),"|",Vec(f[,2])))'
    lines=subprocess.check_output(['gp','-q','-s','128M'],input=line+'\n',text=True).splitlines()
    assert len(lines)==len(ns)
    out={}
    for n,r in zip(ns,lines):
        ps,es=map(json.loads,r.split('|'))
        out[n]=dict(zip(ps,es))
        assert prod(p**e for p,e in out[n].items())==n
    return out
roots=factor_all([2**b+1 for b in range(1,limit+1)])
first={}
for y,row in roots.items():
    b=y.bit_length()-1
    for p,e in row.items():
        d,f=first.setdefault(p,(b,e))
        assert b%d==0 and b//d%2 and pow(2,d,p**f)==p**f-1
        z=b//d
        while z%p==0:
            z//=p
            f+=1
        assert e==f
powers=[p**e for p,(d,e) in first.items()]
succ=factor_all([x+1 for x in powers])
def kids(x):
    return [p**e for p,e in succ[x+1].items() if p!=2]
extra={y+1 for x in powers if len(kids(x))<=2 for y in kids(x)}
succ.update(factor_all(extra))
def terminal(x):
    return (x+1)&x==0
def kind(x):
    ys=kids(x)
    if not ys:return 'single'
    if len(ys)==2 and all(map(terminal,ys)):return 'fork'
    if len(ys)==1:
        if terminal(ys[0]):return 'pair'
        zs=kids(ys[0])
        if len(zs)==1 and terminal(zs[0]):return 'chain'
    return 'excluded'
data=[(d,p,e,kind(p**e)) for p,(d,e) in first.items()]
print('Index limit',limit,'distinct roots',len(data),'verified factorizations',len(roots)+len(succ))
print('Shape counts',dict(Counter(t for d,p,e,t in data)))
print('Survivors',sorted(r for r in data if r[-1]!='excluded'))
for b in range(1,limit+1):
    y=2**b+1
    assert y==prod(p**e for d,p,e,t in data if b%d==0 and b//d%2)*prod(p**(roots[y][p]-e) for d,p,e,t in data if p in roots[y])
with open('inherited_roots.json','w') as f:json.dump(sorted(data),f)
