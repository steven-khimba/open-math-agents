"""Close the two groups independently after a joint prefix."""
from double_entry import F,lib,Counter,smaller
from math import isqrt
def choices(b,other,R,seen,H,d,z,self_debt,banned):
    # z units available of other. Include 3 only when there is a separate pair.
    for a in range(d+1):
        for k in range(z+1):
            extra=((3,) if a else ())+((other,) if k else ())
            for p,ch,h,w in lib['next_vertices'](b,self_debt,banned,R+extra,seen,H):
                if not all(t in ch for t in extra):continue
                if k==0 and other in ch:continue
                if d and a==0 and 3 in ch:continue
                yield p,tuple([t for t in R if t not in ch]+[p]),a,k,h,w

def finish(b,other,T,R,c,seen,d,z,spent,banned,stats):
    stack=[(T,R,c,seen,d,z,spent,None)]
    while stack:
        T,R,c,seen,d,z,spent,e=stack.pop()
        stats['finish']+=1
        if T==1:
            if e and c==0 and spent==e-2:return True
            continue
        if c<=0 or T<1:continue
        H=c*T.numerator//(T.numerator-T.denominator)+1
        if H<=seen:continue
        if e is None:
            k=spent+2
            while b**k<=H:
                X=b**k
                w=1 if k%2==0 else ((b+1)&-(b+1)).bit_length()-1
                if X>seen and w<=c:stack.append((T*F(X,X+1),R,c-w,X,d,z,spent,k))
                k+=1
        if c<=int(e is None):continue
        for p,S,a,k,h,w in choices(b,other,R,seen,H,d,z,e-spent-2 if e else H.bit_length(),banned):
            if w<=c-int(e is None):
                stack.append((T*F(p,p+1),S,c-w,p,d-a,z-k,spent+h,e))
    return False

def joint(x,pair,hx,hy,stats):
    L=F(3,2) if pair else F(2)
    banned={x}|({3,5} if pair else set())
    m=(x**3//3**(2*hx+hy)).bit_length()
    while 2**m*3**(2*hx+hy)<x**3*L**2:
        # T is the residual X^2 Y abundance. v= x^2 times visible X / 3^hx.
        stack=[(F(2**m*3**(2*hx+hy),x**3),F(x*x,3**hx),(),(),2,hx,hy,0,1,0,0)]
        while stack:
            T,v,P,Q,seen,d,f,spent,z,i,j=stack.pop()
            stats['joint']+=1
            r=m-2*i-j
            if r<3 or T<=1:continue
            H=r*T.numerator//(T.numerator-T.denominator)+1
            if H<=seen:continue
            if H>x:
                # Take the cut immediately before y. All remaining rows exceed y.
                for cx in range(i+1,min(x.bit_length(),(m-j-1)//2)+1):
                    cy=m-2*cx
                    u=v/(1<<cx)
                    low=max(seen,x,int(u))+1
                    high=min(H,x*x-1,int(u)+cx-i)
                    for y in range(low,high+1):
                        if y%2==0 or not lib['could_be_prime'](y):continue
                        if F((1<<(cx+cy))*3**(hx+hy),x*y)>=L:continue
                        U=F(y)/u
                        V=T/(U*U)
                        if V<=1 or (V-1)*y>V*(cy-j):continue
                        stats['candidates']+=1
                        if finish(x,y,U,P,cx-i,y,d,1,spent,banned|{y},stats) and finish(y,x,V,Q,cy-j,y,f,z,0,banned|{y},stats):
                            print('match',pair,x,y,cx,cy,hx,hy,flush=True)
            H=min(H,x*x-1)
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
        m+=1

def test(pair,X):
    stats=Counter()
    for i,x in enumerate(sorted(X)):
        if i%20==0:print(i,x,stats,flush=True)
        for hx in range(int(pair)+1):
            for hy in range(int(pair)-hx+1):
                joint(x,pair,hx,hy,stats)
    print('complete',stats,flush=True)
if __name__=='__main__':
    test(True,smaller(True,Counter()))
    test(False,[x for x in range(3,201,2) if lib['could_be_prime'](x)])
