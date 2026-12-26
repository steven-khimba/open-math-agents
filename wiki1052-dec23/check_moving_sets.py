"""Finite recipient sets with all seven potentially growing Mersenne bases."""
from itertools import combinations
from sympy import isprime
from check_six_smooth import run

if not __debug__:
    raise RuntimeError("Enable assertions")

mersenne = tuple(2**j-1 for j in range(3,53) if isprime(2**j-1))

def check(candidates, bound=None):
    v, cut = run(tuple(candidates)+mersenne)
    print(candidates, v, cut, flush=True)
    if bound:
        assert cut <= bound

# Three non-Mersenne Fermat divisors, ordered by when first paid.
check((),112629913)
groups={}
for p in range(129,112000001,128):
    if not isprime(p):
        continue
    b=32
    while (p-1)%(4*b)==0:
        if pow(2,b,p)==p-1:
            groups.setdefault(b,[]).append(p)
        b*=2
for b,qs in sorted(groups.items()):
    print("b",b,"primes",qs)
    for p in qs:
        if p<=56314957:
            check((p,),222400523)
    for pair in combinations(qs,2):
        check(pair,222400523)
    for triple in combinations(qs,3):
        check(triple)
# Final configurations in SmoothPrime and SmoothComposite.
for other in ((17,19,157),(641,6700417,205441),(17,5,29),
              (17,18913,184417),(257,5,1321),(257,17,128307953)):
    check(other)
