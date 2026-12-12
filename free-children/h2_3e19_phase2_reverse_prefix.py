"""Regenerate the starting supports by disjoint whole trees and trial division."""
from fractions import Fraction
from math import isqrt, prod

OMIT = {5,7,11,13,17,23,31,131,389,2851,101917}
B = 4095
W = Fraction(17 * 3**12, 2**23)
T = W / (1 + Fraction(1,2**1412))


def trees(omitted=OMIT,cap=12):
    # A proposed endpoint determines its entire descendant tree.
    components = {}
    for p in range(5,B+1,2):
        if p in omitted or any(p%d==0 for d in range(3,isqrt(p)+1,2)):
            continue
        x=p+1
        cost=charge=0
        while x%2==0:
            x//=2
            cost+=1
        while x%3==0:
            x//=3
            charge+=1
        mask=1<<len(components)
        while x>1:
            child=next((d for d in range(5,isqrt(x)+1,2) if x%d==0),x)
            if child not in components:
                break
            child_mask,dyadic,threes=components[child]
            if child_mask & mask:
                break
            mask|=child_mask
            cost+=dyadic
            charge+=threes
            x//=child
        if x==1 and charge<=cap:
            components[p]=(mask,cost,charge)
    return [(p,*value) for p,value in components.items()]


def reverse_prefixes(cap=12,target=T,upper=W,include17=False):
    choices=trees(OMIT-{17} if include17 else OMIT,cap)
    required=next(mask for p,mask,_,_ in choices if p==17) if include17 else 0
    # Keep exactly the old relaxed tail threshold, computed here from
    # fractions instead of the original integer power implementation.
    threshold=[target*(1-Fraction(4,8190))*Fraction(4095,4097)**r
               for r in range(len(choices)+cap+1)]
    gates=[(x.numerator,x.denominator) for x in threshold]
    count=0
    def visit(limit,used,cost,c,ends,D):
        nonlocal count
        count+=1
        N=(1<<cost)*3**(cap-c)
        if N*upper.denominator>=D*upper.numerator:
            return
        top,bottom=gates[len(ends)+c]
        if used&required==required and N*bottom>=D*top:
            assert D==prod(ends)
            yield frozenset(ends),c,Fraction(N,D)
        for i in range(limit-1,-1,-1):
            p,mask,h,j=choices[i]
            if not (mask&used) and j<=c:
                yield from visit(i,used|mask,cost+h,c-j,ends+(p,),D*p)
    result=list(visit(len(choices),0,0,cap,(),1))
    print(len(choices),'possible endpoint trees,',count,'forest visits,',len(result),'retained')
    return result


if __name__=='__main__':
    from h2_3e19_charge_replay import prefix_states
    independent=reverse_prefixes()
    original=list(prefix_states(B,12,T,W,terminal_is_seed=True))
    assert len(independent)==len(original)==len(set(independent))==11632
    assert set(independent)==set(original)
    print('All endpoint sets, unused charges and rational abundances agree.')
