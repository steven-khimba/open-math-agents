"""Recheck the earlier path evidence, then sieve the odd parts of e."""
from check_five_paths import prime, rows, F, Path, prod
from collections import defaultdict
if not __debug__:raise RuntimeError('Assertions required')
def bad(d,p):
    assert prime(p) and p>5 and p%3==2
    assert pow(5,d,p)==p-1 and pow(5,d,p*p)!=p*p-1

for s,p in [(3,17),(5,641),(7,257),(9,19457),(11,1503233),(13,163841)]:
    bad(1<<s,p)
assert prime(2593) and prime(1297) and prime(11)
assert 5**16+1==2*2593*29423041 and 29423041%2593
assert 2593+1==2*1297 and 1297+1==2*11*59
bad(16*2593,259548929)
assert prime(1655809) and pow(5,256,1655809)==1655808
assert pow(5,256,1655809**2)!=1655809**2-1
assert (1655809+1)%47==0 and (1655809+1)%47**2 and prime(47)
blocked=defaultdict(set)
for row in Path(__file__).with_name('lift_factors.txt').read_text().splitlines():
    s,q,p=map(int,row.split())
    assert s in (1,2,4,8) and q>2 and prime(q)
    bad(q<<s,p)
    blocked[s].add(q)
error=defaultdict(F)
for line in rows:
    d,r,*rest=map(int,line.split())
    s=(d&-d).bit_length()-1
    u=d>>s
    if s not in (1,2,4,6) or any(u%q==0 for q in blocked[s]):continue
    if u!=1 and not all(u%i for i in range(2,u)):continue
    if u>1:assert prime(u)
    if r in (13,37):pass
    elif r%3==2:bad(d,r)
    elif d in (14,38,62,64,74,94):
        p={14:105168269249,38:1551275369027693,62:1007450985027673829597,
           64:142824833,74:5783249,94:11433503693}[d]
        bad(r*d,p)
    else:
        error[s]+=F(1,u*r)
    blocked[s].add(u)
saved=F()
for s in range(1,14):
    if s in (3,4,5,7,9,11,13):loss=F(1)
    elif s==8:loss=1-F(1,1655809)
    else:loss=1-prod(F(q-1,q) for q in blocked[s])-error[s]
    print('v2',s,'indices',len(blocked[s]),'excluded ppm',int(loss*10**6))
    saved+=loss/(1<<s)
print('even exponents excluded ppm',int(saved*10**6))
assert saved>F(839,1000)

# Exercise the distinct-order argument on synthetic rows, without
# assuming that the rows arise in a unitary perfect number.
from sympy import n_order, factorint, cyclotomic_poly, Symbol
t=Symbol("t")
def v(n,p):
    h=0
    while n%p==0:n//=p;h+=1
    return h
def exercise(p,e):
    assert pow(p,e,3)==1
    R={r:h for r,h in factorint(e).items() if r%3==2 and r>2 and pow(p,e,r)==r-1}
    selected=set()
    exits=0
    for r,h in R.items():
        d=int(n_order(p,r))//2
        for i in range(1,h+1):
            j=d*r**i
            assert e%j==0 and (e//j)%2
            x=p**(j//r)
            Q=(x**r+1)//(x+1)
            assert v(Q,r)==1 and Q%3==1
            C=int(cyclotomic_poly(2*j,t).subs(t,p))
            assert Q%C==0 and v(C,r)==1 and C%3==1
            s=min(s for s,b in factorint(C).items() if s!=r and s%3==2 and b%2)
            order=int(n_order(p,s))
            assert order==2*j and v(order,r)==i and s>r and s not in selected
            selected.add(s)
            if e%s:
                assert v(p**e+1,s)%2
                exits+=1
            else:assert s in R
    assert exits>=sum(R.values())-len(R)+bool(R)
    return len(selected),len(selected)-exits
samples=[(p,e) for p in (5,7,11,13,17,19,23,29,31,37,41,43,47)
         for e in range(1,32) if pow(p,e,3)==1]
# 19 + 1 contains 5, and (19^5+1)/20 supplies a new prime.
for p in (19,):
    s=min(q for q,h in factorint((p**5+1)//(p+1)).items() if q!=5 and q%3==2 and h%2)
    if s<100:samples.append((p,5*s))
out=[exercise(p,e) for p,e in samples]
print('synthetic rows',len(out),'layers',sum(a for a,b in out),'internal',sum(b for a,b in out))
