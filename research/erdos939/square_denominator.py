"""Small modular certificates for lower bounds on the even fourth-power root."""
from math import isqrt,lcm
from square_index import point,prime

def add_mod(d,p,P,Q):
    if P is None:return Q
    if Q is None:return P
    x,y=P;u,v=Q
    if x==u and (y+v)%p==0:return None
    if x==u:
        assert y==v
        s=(3*x*x+d)*pow(2*y,-1,p)
    else:s=(y-v)*pow(x-u,-1,p)
    z=(s*s-x-u)%p
    return z,(s*(x-z)-y)%p

def order_divides(d,p,m):
    assert prime(p) and p>2
    P=(p-1,1) if d==-2 else (1,3%p)
    R=None
    for bit in bin(m)[2:]:
        R=add_mod(d,p,R,R)
        if bit=='1':R=add_mod(d,p,R,P)
    return R is None

def case(d,k,forced,base,ps,threshold):
    b=2**k
    if forced>1:
        x,y=point(d,b)
        assert prime(forced) and x.numerator%forced and x.denominator%forced
        assert y.numerator%forced==0 and y.numerator%(forced**2) and y.denominator%forced
    m=b*forced
    assert m%base==0
    B=point(d,base)[0].denominator
    D=isqrt(B)
    assert D*D==B
    for p in ps:
        assert order_divides(d,p,m)
        D=lcm(D,p)
    assert D>=threshold
    print(d,k,'multiple',m,'root divisor digits',len(str(D)) if D<10**100 else 'over 100')
if __name__=='__main__':
    lo=10**18
    case(-2,1,7,14,[],lo)
    case(-2,2,257,4,[3083,4111,5009,16193,16433],lo)
    case(-2,3,2113,8,[16903,473311],lo)
    case(-2,4,1,16,[],lo)
    lo=39720347547307224
    case(8,1,113,226,[],lo)
    case(8,2,2593,4,[20743,52177,52313,425251],lo)
    case(8,3,1,8,[],lo)
