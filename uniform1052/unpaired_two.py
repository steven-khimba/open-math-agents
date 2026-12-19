from two_groups import F,lib,Counter
from double_entry import integer_nthroot,prod,product

def choices(b,other,R,seen,H,d,z,self_debt,banned):
    assert not d
    if other in R:return
    for k in range(z+1):
        if k and 2*other**k>H+1:break
        for p,ch,h,w in lib['next_vertices'](b,self_debt,banned,R+(other,)*k,seen,H):
            if ch.count(other)==k:
                yield p,tuple(t for t in R if t not in ch)+(p,),0,k,h,w

def finish(b,other,T,R,c,seen,d,z,spent,banned,stats,net=2):
    stack=[(T,R,c,seen,d,z,spent,None)]
    while stack:
        T,R,c,seen,d,z,spent,e=stack.pop()
        stats['finish']+=1
        if T==1:
            if e and c==0 and spent==e-net:return True
            continue
        if c<=0 or T<1:continue
        H=c*T.numerator//(T.numerator-T.denominator)+1
        if H<=seen:continue
        if e is None:
            k=spent+net
            while b**k<=H:
                X=b**k
                w=1 if k%2==0 else ((b+1)&-(b+1)).bit_length()-1
                if X>seen and w<=c:stack.append((T*F(X,X+1),R,c-w,X,d,z,spent,k))
                k+=1
        if c<=int(e is None):continue
        for p,S,a,k,h,w in choices(b,other,R,seen,H,d,z,e-spent-net if e else H.bit_length(),banned):
            if w<=c-int(e is None):
                stack.append((T*F(p,p+1),S,c-w,p,d-a,z-k,spent+h,e))
    return False


def large(x,P,Q,t,m,stats,A):
    pair=False
    hx=hy=0
    banned={x}
    L=2
    edge=2*x-2
    stack=[(F(t,x**3),F(x**3,prod(P)),P,Q,edge,0,0,0,3,0,0)]
    while stack:
        T,v,P,Q,seen,d,f,spent,z,i,j=stack.pop()
        stats['joint']+=1
        r=m-2*i-j
        if r<3 or T<=1:continue
        H=r*T.numerator//(T.numerator-T.denominator)+1
        if H<=seen:continue
        if H>max(x*x,524288):
            # Take the cut immediately before y. All remaining rows exceed y.
            for cx in range(i+1,min(x.bit_length(),(m-j-1)//2)+1):
                cy=m-2*cx
                u=v/(1<<cx)
                low=max(seen,x*x,524288,int(u))+1
                high=min(H,x**3-1,int(u)+cx-i)
                for y in range(low,high+1):
                    if y%2==0 or not lib['could_be_prime'](y):continue
                    if A*t*u >= 2*x**3*y and seen==edge:continue
                    U=F(y)/u
                    V=T/(U*U)
                    if V<=1 or (V-1)*max(seen,y)>V*(cy-j):continue
                    stats['candidates']+=1
                    if finish(x,y,U,P,cx-i,max(seen,y),d,1,spent,banned|{y},stats,3) and finish(y,x,V,Q,cy-j,max(seen,y),f,z,0,banned|{y},stats):
                        print('match',pair,x,y,cx,cy,hx,hy,flush=True)
        H=min(H,x**3-1)
        if H<=seen:continue
        # A simple row below y may pay only x or the optional 3.
        for left,R,debt,budget in [(True,P,d,H.bit_length()),(False,Q,f,z)]:
            if r<=3:break
            for a in range(debt+1):
                for p,ch,h,w in lib['next_vertices'](x,budget,banned,R+((3,) if a else ()),seen,H):
                    if pair and (3 in ch)!=bool(a):continue
                    S=tuple([t for t in R if t not in ch]+[p])
                    if left:
                        stack.append((T*F(p*p,(p+1)**2),v*F(p+1,p),S,Q,p,d-a,f,spent+h,z,i+w,j))
                    else:
                        stack.append((T*F(p,p+1),v,P,S,p,d,f-a,spent,z-h,i,j+w))
def run():
    stats=Counter()
    stack=[(2,F(1),())]
    while stack:
        seen,A,R=stack.pop()
        b=len(R)
        stats['prefix']+=1
        H=int(F(2*b+42)/(1-A/2))+1
        lo=max(81,(seen+3)//2)
        hi=min((H+2)//2,2**38-1)
        if lo<=hi:
            assert 2*b+42<lo
            for tags in product(range(3),repeat=b):
                P=tuple(p for p,a in zip(R,tags) if a==2)
                Q=tuple(p for p,a in zip(R,tags) if a==1)
                t=8*prod(P)**2*prod(Q)
                m=3
                while t<lo**3:t*=2;m+=1
                while t<4*hi**3:
                    u=int(integer_nthroot(t,3)[0])
                    assert u**3<=t<(u+1)**3
                    for x in range(max(lo,u-2*b-46),min(hi,u)+1):
                        if t*A.numerator**2>4*x**3*A.denominator**2:continue
                        if x%2 and x**3<t and lib['could_be_prime'](x):
                            stats['starts']+=1
                            large(x,P,Q,t,m,stats,A)
                    t*=2;m+=1
        if H>seen:
            for p,children,c,_ in lib['next_vertices'](3,0,set(),R,seen,H):
                B=A*F(p+1,p)
                if B<2:
                    stack.append((p,B,tuple(sorted([x for x in R if x not in children]+[p]))))
        if stats['prefix']%100==0:print(stats,flush=True)
    print('complete',stats)
if __name__=='__main__':
    # 17+1=2·3² and 53+1=2·3³.
    assert {(x,k) for x,S,a,k,h,w in choices(7,3,(),2,53,0,3,0,{3,7})}>={(17,2),(53,3)}
    print('multiplicity controls passed: 17 and 53')
    run()
