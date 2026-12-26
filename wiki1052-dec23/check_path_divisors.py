"""Enumerate whole-input path multiplier strings and reconstruct from S/A."""
from collections import Counter, defaultdict
from fractions import Fraction
from functools import lru_cache
from sympy import divisors
stats=Counter()
bound=384
classes=defaultdict(set)
def forward(P,R,word):
    for u in range(1,bound//P+1,2):
        A=P*u
        ratio=Fraction(R,A)
        d=ratio.denominator
        n=2*d
        for o in word:
            assert n%o==0
            n=d+n//o
            assert d<n<=2*d
            stats['exact transitions']+=1
        assert n==ratio.numerator*u
        z=u*2**13-1
        for o in reversed(word):z=o*z-1
        assert z==A*2**13-R+1
        classes[ratio].add((word,u))
        stats['strings']+=1
    for o in range(2,bound//P+1,2):
        forward(P*o,R+P*o,word+(o,))
forward(1,2,())
@lru_cache(None)
def options(n):
    return [int(o) for o in divisors(n) if o%2==0]
for ratio,expected in classes.items():
    d=ratio.denominator
    num=ratio.numerator
    actual=set()
    def reverse(n,P,word):
        if n%num==0 and (n//num)%2 and P*(n//num)<=bound:
            actual.add((word,n//num))
        for o in options(n):
            if P*o>bound:break
            reverse(d+n//o,P*o,word+(o,))
    reverse(2*d,1,())
    assert actual==expected
    stats['classes']+=1
    stats['multiple strings']+=len(expected)>1
    stats['distinct first values']+=len({u for word,u in expected})>1
print(dict(stats))
assert min(stats.values())>0
