"""Partial forced closure for every exponent with a given 2-part."""
from square import F,factors,screen,Counter

def necessary(q,k,pair):
    # q^k+1 divides q^e+1 if e/k is odd.
    seen={q}
    if pair:seen.update([3,5])
    d=int(pair)
    stack=[q**k]
    A=F(4,3) if pair else F(1)
    while stack:
        x=stack.pop()
        for p,m in factors(x+1).items():
            if p==2 or p==q:continue
            if pair and p==3:
                d-=m
                if d<0:return False
            elif m>1 or p in seen:return False
            else:
                seen.add(p)
                A*=F(p+1,p)
                if A>=2:return False
                stack.append(p)
    # The complete q group has abundance 2^C times 3^h / q^2.
    for h in range(int(pair)-d,int(pair)+1):
        B=F(3**h,q*q)
        while B<=1:B*=2
        if B*(F(4,3) if pair else 1)>A and B*(F(4,3) if pair else 1)<2:
            return True
    return False

if __name__=='__main__':
    for pair in (True,False):
        C=screen(6,pair,Counter())
        for k in (1,2):
            R=[q for q in sorted(C) if necessary(q,k,pair)]
            print('pair',pair,'2-part',k,'bases',len(R),'max',max(R,default=None),flush=True)
