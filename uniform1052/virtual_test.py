"""Partial ledgers with synthetic repeated boundaries, not unitary perfect numbers."""
from replay import factor
from fractions import Fraction
from math import prod

def run(q,e):
    # Mark duplicate targets as repeated, then cut their descendant branches.
    def walk(t,cut):
        queue=[q**t]
        rows=[]
        incoming={}
        c,D=0,1
        leaves=[]
        while queue:
            x=queue.pop()
            rows.append(x)
            fac=factor(x+1)
            c+=fac.pop(2)
            has_child=False
            for r,j in fac.items():
                incoming[r]=incoming.get(r,0)+j
                if r in cut: D*=r**j
                else:
                    has_child=True
                    queue.extend([r]*j)
            if not has_child and x!=q**t: leaves.append(x)
        return rows,incoming,c,D,leaves
    _,counts,*_=walk(e,{q})
    cut={q}|{r for r,j in counts.items() if j>1}
    full,_,cost,output,_=walk(e,cut)
    strict=branch=empty=returns=0
    for t in range(1,e):
        if e%t or (e//t)%2==0: continue
        rows,inc,c,D,leaves=walk(t,cut)
        assert len(rows)==len(set(rows)) and set(rows[1:])<=set(full[1:])
        assert cost>=c and output%D==0
        A=prod(Fraction(x+1,x) for x in rows)
        assert A*q**t==2**c*D and 1<A and len(rows)<=c
        strict+=1
        branch+=len(leaves)>1
        empty+=not leaves
        if leaves:
            assert min(rows)==min(leaves) and (A-1)*min(rows)<=A*c
        else: assert 2**c*D==q**t+1
        if t==1: assert q not in inc
        if t==2 and q in inc:
            assert (q+1)&q==0
            returns+=1
    return strict,branch,empty,returns

if __name__=='__main__':
    if not __debug__: raise RuntimeError('Assertions required')
    results=[run(q,e) for q in range(3,120,2) if factor(q)=={q:1}
             for e in [3,5,6,9,10,12,15,18] if q**e<10**11]
    print('synthetic origins',len(results))
    print('strict sublayers, multiple leaves, empty forests, square returns')
    print(*map(sum,zip(*results)))
