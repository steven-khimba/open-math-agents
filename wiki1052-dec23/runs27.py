"""Exact irreducibility controls for Runs27, including shorter replacement words."""
from itertools import product
from sympy import symbols, Poly, QQ
x = symbols("x")
def P(u):
    return u*u-u+1
def check(word,j,d,h):
    f = P(x)/3
    sign = 1
    stack = []
    for letter in word[:-1]:
        if letter == "Q":
            f = (f**h+1)/(2*d)
            sign = d%3
            stack.clear()
        else:
            if j==1 and sign==1:
                stack.append(f)
            else:
                stack.clear()
            f = P(f)/(j*(3 if sign==2 else 1))
            sign = 1
    peel = word[-1]=="Q" and h==2 and bool(stack)
    g = P(f) if word[-1]=="T" else f**h+1
    selected = stack[0]**2+1 if peel else g
    p = Poly(g,x,domain=QQ)
    t = Poly(selected,x,domain=QQ)
    if peel:
        assert p.degree()>t.degree() and p.rem(t).is_zero
    count=0
    for b,n in ((0,1),(1,2),(0,3),(3,3)):
        if n*t.degree()>72: continue
        a = t.compose(Poly(2**b*x**n,x,domain=QQ))
        assert a.is_irreducible,(word,j,d,h,b,n)
        count+=1
    return count, int(peel)
checks = peels = cases = 0
for size in range(1,4):
    for w in product('QT',repeat=size):
        for j,d,h in product((1,7),(1,5),(2,4)):
            if h==4 and d==5: continue
            c,p=check(''.join(w),j,d,h)
            checks+=c
            peels+=p
            cases+=1
for w in ('TTTT','TQQQT','QQTT','TQQT','TTTQ','QTTQ'):
    for j,d,h in ((1,1,2),(7,5,2),(7,1,4)):
        if w=='TQQT' and h==2 and d==1: continue
        if w=='TQQQT' and h==4: continue
        c,p=check(w,j,d,h)
        checks+=c
        peels+=p
        cases+=1
print(cases,'cases;',checks,'irreducibility checks;',peels,'peeling divisibilities')
