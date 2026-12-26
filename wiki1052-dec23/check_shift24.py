"""Independent finite tests for the shift obstruction, not the ERH estimates."""
from math import gcd,lcm,prod
from itertools import combinations

def prime(q):
    return q>1 and all(q%i for i in range(2,int(q**0.5)+1))

logs={}
for q in range(3,2001,2):
    if not prime(q):
        continue
    powers={pow(2,i,q):i for i in range(q-1)}
    if len(powers)==q-1:
        logs[q]=powers

def coefficients(B,D,x):
    return [(q-1,s[B*pow(D,-1,q)%q]) for q,s in logs.items()
            if q<=x and B*D%q!=0]

def obstruction(pairs):
    N=1
    for (m,b),(n,c) in combinations(pairs,2):
        g=gcd(m,n)
        N=lcm(N,g//gcd(g,b-c))
    return N

def actual(pairs,w):
    return lcm(*(m//gcd(m,w-b) for m,b in pairs))

tests=0
for B in range(1,48,2):
    for D in range(1,26,2):
        if B==D or gcd(B,D)>1:
            continue
        pairs=coefficients(B,D,19)
        period=lcm(*(m for m,b in pairs))
        assert obstruction(pairs)==min(actual(pairs,w) for w in range(period))
        tests+=1
print('Exhaustive CRT comparisons:',tests)
for B,D in [(3,1),(5,1),(7,1),(11,1),(3,5),(21,13),(3**13,1),(3**40*5**41,1)]:
    pairs=coefficients(B,D,2000)
    N=obstruction(pairs)
    print(B,D,'primes',len(pairs),'minimum order lcm',N)
    assert all(actual(pairs,w)%N==0 for w in range(300))
# Realise the collision identity on arbitrary triples for the
# prime-field units and check both implications.
checks=0
for q in logs:
    if q>100: continue
    for B,D in [(3,1),(5,7),(9,25)]:
        if B*D%q==0: continue
        for w in range(q-1):
            for i in range(1,q):
                d=11
                if d%q==0: d=13
                e=d*pow(D*pow(B,-1,q),i,q)%q
                assert (pow(2,i*w,q)*e%q==d%q)==(pow(2**w*D*pow(B,-1,q),i,q)==1)
                checks+=1
print('Translation congruences:',checks)
