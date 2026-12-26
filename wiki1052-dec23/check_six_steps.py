"""Descending from sixty rows at the end of a unit run, Python 3."""
from math import gcd

if not __debug__:
    raise RuntimeError("Enable assertions")

ps=[p for p in range(3,62,2) if all(p%d for d in range(2,p))]
fixed=[]
other=[]
for p in ps:
    # Top rows in a unit run are 1+2^j(z-1), 0<=j<60.
    opts={z for z in range(p) if all((1+(z-1)*2**j)%p for j in range(60))}
    if opts=={1}:
        fixed.append(p)
    else:
        other.append((p,opts))
print("forced to 1",fixed)
ok={b:[{pow(b,e,p) for e in range(1,p) if gcd(e,p-1)==1}
       for p in fixed] for b in (3,7,31)}
assert all(not all(1 in s for s in sets) for sets in ok.values())
front=[([1]*len(fixed),other,'')]
hits=[]
total=0
for i in range(143):
    new=[]
    for A,opts,w in front:
        for j in range(1,7):
            if i==0 and j==1:
                continue
            V=[((t+1)*pow(2,-j,p))%p for p,t in zip(fixed,A)]
            # Test a first small odd Mersenne base before deleting zero.
            for b in ok:
                if all(t in s for s,t in zip(ok[b],V)):
                    hits.append((w+str(j),b))
                    bymod={p:[e for e in range(1,p) if pow(b,e,p)==v and gcd(e,p-1)==1]
                           for p,v in zip(fixed,V) if p!=b}
                    print("possible exception",hits[-1],"exponent classes",bymod)
                    assert bymod[5]==[1] and bymod[53]==[3]
            if 0 in V:
                continue
            newopts=[]
            for p,s in opts:
                t={((r+1)*pow(2,-j,p))%p for r in s}
                t.discard(0)
                if not t:
                    break
                newopts.append((p,t))
            else:
                new.append((V,newopts,w+str(j)))
    front=new
    total+=len(front)
    if not front:
        break
print("first empty level",i+1,"total nonempty prefixes",total)
assert i==142 and not front and hits==[('511115555555555555155115151563',3)]
