from check_whole import F,base,prod,combinations,lru_cache


def explore(q,low=1,skip=(),G=F(199,100),exponent=None):
    # Tail cost for new leaves 2^t q^h - 1 beyond H
    @lru_cache(None)
    def cost(H):
        d=1;s=F(0);h=0
        while 2*d<=H+1 or h<low:
            if not h or h>=low:
                s+=F(8,d*2**(((H+1)//d).bit_length()))
            d*=q;h+=1
        return s+F(4*q,d*(q-1))
    stack=[((),(),(),F(1),0)]
    total=0; mx=0
    while stack:
        X,R,P,A,spent=stack.pop()
        total+=1
        if A>=G:raise ValueError((q,low,skip,total,float(A),X))
        H=8
        while cost(H)+F(2*len(R),H)>=1-A/G:H*=2
        mx=max(mx,H)
        last=X[-1] if X else 1
        if H<=last:continue
        for l in range(len(R)+1):
            for sub in combinations(R,l):
                d=2*prod(sub);h=0
                while d<=H+1:
                    if exponent and spent+h>exponent-(q==3):break
                    paid=spent+h
                    k=d
                    d*=q**low if h==0 else q
                    h=h+1 if h else low
                    while k<=last+1:k*=2
                    while k<=H+1:
                        y=k-1
                        k*=2
                        if y in skip:continue
                        p=base(y)
                        if not p or p in P or (p==q and y==q):continue
                        if exponent and p==q and y!=q**exponent:continue
                        stack.append((X+(y,),tuple(z for z in R if z not in sub)+(() if p in (q,3) else (y,)),P+(p,),A*F(y+1,y),paid))
    return total,mx

def cases():
    for q in range(7,109,2):
        if base(q)==q:yield q,1,(),None
    for q in (3,5):yield q,2,(),None
    for e in (2,3):yield 3,1,(),e
    for x in (3,7,13,19,31):yield 5,1,(x,),None

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Assertions required')
    assert (F(1,100)-F(2,513))/2>9*F(1,3000)/(1-F(1,3000))
    assert (F(1,8)-F(2,513))/2>6*(F(1,109)+F(1,3000))/(1-F(1,109)-F(1,3000))
    counts=[]
    for q,h,skip,e in cases():
        n,H=explore(q,h,skip,exponent=e)
        print(q,h,skip,e,n,H)
        counts.append(n)
    print(len(counts),'cases',sum(counts),'prefixes')
