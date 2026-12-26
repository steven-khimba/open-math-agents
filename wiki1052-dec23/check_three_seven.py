"""Simultaneous deletion of edges without continuation on either side."""
from collections import Counter
if not __debug__: raise RuntimeError("Enable assertions")
edges=[((),(),3),((),(),7)]
loss=0
for q in (7,11,13,17,19):
    edges=[(u+(x,),v+(y,),t) for u,v,t in edges for x in range(1,q)
           if (y:=((x<<t)-1)%q)]
    rounds=0
    while True:
        sources={x for x,y,t in edges}
        destinations={y for x,y,t in edges}
        remaining=[(x,y,t) for x,y,t in edges if x in destinations and y in sources]
        if len(remaining)==len(edges):break
        edges=remaining
        rounds+=1
    loss+=2*rounds
    print(q,len(edges),rounds,loss)
assert loss==366
succ={x:(y,t) for x,y,t in edges}
assert len(succ)==len(edges)==len({y for x,y,t in edges})==39
cycles=Counter()
while succ:
    v=start=min(succ)
    w=''
    while True:
        v,t=succ.pop(v)
        w+=str(t)
        if v==start:break
    w=min(w[i:]+w[:i] for i in range(len(w)))
    cycles[w]+=1
print(cycles)
assert cycles['337']==1 and sum(v*len(w) for w,v in cycles.items() if set(w)=={'7'})==36
for p in (127,8191):
    assert all(p%d for d in range(2,int(p**0.5)+1))
for w in ('337','373','733','7'):
    a,b=1,0
    for t in map(int,w):a,b=a<<t,(b<<t)+1
    print(w,a,b)
    assert 0<b<a-1 and a-1 in (127,8191)
print("bound",loss+3*8190-1)
