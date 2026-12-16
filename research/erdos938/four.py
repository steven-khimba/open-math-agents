from torus import families,good
from moments import mul,power
p=23
def times(a,b):
    v=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):v[i+j]=(v[i+j]+x*y)%p
    return v
def run():
    from sympy import Poly, symbols, invert
    z=symbols('z')
    results=[]
    for groups in families():
        if any(n!=23 for b,n in groups):continue
        h=[1]
        for b,n in groups:h=mul(h,b)
        if not good(power(h,11)):continue
        # coefficient of z^22 in z^22 * selector mod h^11
        H=Poly.from_list(h[::-1],z,modulus=p)
        # function z^23 has derivative 0, so its first 10 derivatives agree with constant.
        if all((4*(Poly(z**(22+23*j),z,modulus=p)%(H**11)).nth(22)-sumroots(h,j))%p==0 for j in [1,2,3]):
            results.append(h)
    print(len(results),results)
def sumroots(h,j):
    a=h[-2]; b=h[-3]; c=h[-4]
    return [-a,a*a-2*b,-a**3+3*a*b-3*c][j-1]%p
if __name__=='__main__':run()
