"""Rational upper bounds for the contracting maps in EndpointCover.md."""
from fractions import Fraction as F
from math import gcd
if not __debug__: raise RuntimeError("Enable assertions")
c=F(1007,1000)
assert c**100>2
x,y=c/2,c*c/3
other=x/(1-x*x)/(1-x*x)
assert other<1
print("r>=5 bound below", (other*10**6).__ceil__(),"/10^6")
assert pow(2,12,35)==pow(3,12,35)==1
states=[t for t in range(35) if gcd(t*(t+1),35)==1]
weights={t:{u:F(0) for u in states} for t in states}
for t in states:
    for i in range(1,13):
        for j in range(12):
            u=(t*2**i*3**j-1)%35
            if u in weights:
                weights[t][u]+=x**i*y**j/((1-x**12)*(1-y**12))
v={t:F(1) for t in states}
for m in range(1,13):
    v={t:sum(weights[t][u]*v[u] for u in states) for t in states}
    print(m,"maximum row sum <=",(max(v.values())*10**6).__ceil__(),"/10^6")
assert max(v.values())<F(9,10)
pair=x/(1-x*x)/(1-c**3/5)/(1-c**3/7)
assert pair<1
print("two odd bases >=5 bound below",(pair*10**6).__ceil__(),"/10^6")
# Extra factors of primes >=101 can enter at any step. Their
# products are units mod 35 and permute the nonzero input residues.
weights_full={}
for t in range(1,35):
    if gcd(t,35)!=1: continue
    weights_full[t]={u:F(0) for u in states}
    for i in range(1,13):
        for j in range(12):
            u=(t*2**i*3**j-1)%35
            if u in states:
                weights_full[t][u]+=x**i*y**j/((1-x**12)*(1-y**12))
v={t:F(1) for t in states}
for _ in range(12):
    sums={t:sum(row[u]*v[u] for u in states) for t,row in weights_full.items()}
    v={t:sums[t]+F(1,80)*max(sums.values()) for t in states}
assert 1/(1-c**7/101)-1<F(1,80)
assert max(v.values())<1
print("3 and extra alphabet mass <=1/80 bound below",(max(v.values())*10**6).__ceil__(),"/10^6")
