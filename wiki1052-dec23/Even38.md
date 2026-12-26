# The chain 3,5 is forced when the paid primes move and a is twice odd

Let n be unitary perfect with a=ν₂(n)≡2 modulo four. Use the
[maximal odd chains](Gaps32.md) from
[lania980 with OpenAI Codex](https://gist.github.com/lania980/9a48976afd8a1b3933863102d2422960#file-unitary-md).
A chain runs from a head x to an end y=1+2^h(x−1)=p^e.
Let T contain precisely the odd primes dividing x+1 for at least
one head with (x+1)/2 composite. Write Y=2^a+1.

**Unconditional computer-assisted restriction.** If

    Σ_{q∈T} 1/q < 10^(−8),

then 3,5 form a maximal chain, both to exponent one. In particular
5 does not divide a. Thus on the subclass 5|a with bounded |T|≤M
there must be a paid prime at most 10^8 M. By [Unconditional36](Unconditional36.md)
at least two distinct paid primes are then necessary for all sufficiently
large solutions. The restriction also applies when all paid primes
move to infinity and their number stays bounded, but leaves open the
case with the forced chain present.

**If the odd part of a is 5 or 7 modulo eight, at least two distinct
paid primes are necessary for all sufficiently large n.** Thus the
conclusion extends to this subclass even when 5 does not divide a.

Three further consequences in the forced case are

* Every odd prime q≠5 with q≡2 modulo three has even exponent in n,
  allowing zero.
* For every such q outside T the valuation ν_q(Y) is even.
* If 7 divides a, then 29 divides a. If 3 divides a, then either
  7,13 is a maximal chain or 13 divides a.

Logs in the proof are natural.

## Reducing to a prime-pair bound

Suppose the reciprocal sum is below the stated threshold, so every
member of T exceeds 10^8. Every end base outside T divides Y
by the [one free payment argument](Moving37.md). Its order of
two is therefore 4 modulo 8, and it is 1 modulo four. A chain
contributes log abundance

    log(2^h(x+1)/y) < 2/(x−1).

As in Moving37, summing over all x+1=2^t d with d>1 odd supported
on T gives less than 10^(−6) by the geometric series and Euler
product. This includes free heads paying members of T.

Assume 3,5 is absent. A head 3 cannot end at 3 and cannot proceed
past 5 because 9 repeats the base 3. Thus there is no such head.
The other Mersenne heads have x=2^t−1 with prime t as in Moving37.

* A head 7 can proceed at most to 25 since 49 repeats the base 7.
  Its log contribution is at most log(32/25)<0.247. If the free
  head 25=2·13−1 occurs then 13 must be repeated, excluding a
  chain from 7 ending at or passing through 13. Nor can 7 end
  at 7. Hence the same 0.247 covers both heads together.
* Starting at 31 gives 31,61,121,241,481, with 481=13·37.
  Among the bases 31,61,11,241 only 61 passes the order test.
  The bound is log(64/61)<0.049. The head 127 has no eligible
  end before 253=11·23. The index 11 gives a composite with
  two prime factors. All odd indices ≥13 together cost less than
  0.0004 by the geometric series.

All outstanding heads are 2r−1 with r prime outside T, necessarily
dividing Y. We already counted r=13. The only smaller candidate
is r=5, but 9,17,33 has no eligible end before the composite 33
with distinct prime factors. For 13<r≤10^6 the computation
below sums the largest admissible log contribution for each r.
It stops at the first non-power or repeated base, imposing the
order test on both r and the end base. The latter is below
10^8 throughout. The sum is below 0.021.

For r>10^6 with 2r−1 a proper power, sum 2/(b^d−1) over all
integers b≥2, d≥2 with b^d>2·10^6. The squares cost at most
2.001/1414 by integration. For d≥3, each b≤125 costs at most
2.001/(2·10^6) times the geometric factor b/(b−1)≤2, and
b≥126 costs at most 2.001·(126/125)/(2·125²) in total. The
combined bound is below 0.002.

If x=2r−1 is prime and r>10^6 then r≡1 modulo three since
otherwise x is divisible by three. Thus r=12k+1 and the cost
per pair is below 1/(12k). The segmented sieve below gives a
sum below 0.019 for 10^6<r≤B=10^10, and the next section gives
a tail below 0.330.

For a≥6, adding the binary singleton gives log abundance below

    0.000001 + 0.247 + 0.049 + 0.0004 + 0.021
      + 0.002 + 0.019 + 0.330 + 0.016 < log 2,

a contradiction. For a=2 all r outside T divide 5, so omit the
three large-r bounds and use log(5/4) for the singleton. This also
gives a contradiction.

## The infinite tail

Use the [Selberg calculation in Moving37](Moving37.md#an-explicit-tail-for-the-prime-pairs)
with 12k+1 and 24k+1. Write N(X) for the count with B<r≤X.
Set c=0.44, z=X^c/12, L=log z and use the squarefree sum G of
that calculation. The same residue count gives

    N(X) ≤ z + X/(12G) + (z(L+6)/9)².                              (1)

Indeed the error before squaring is bounded by the sum of τ(n)
over n≤z coprime to six. Write A(t) for the harmonic sum over
such integers through t, and C(t) for their count. We have

    C(t)≤t/3+2/3,      (log t)/3+0.46 ≤ A(t) ≤ (log t)/3+1   (t≥1).

The upper bound follows by partial summation. For the lower bound,
on [1,5) use the term 1, and on [5,7) also use 1/5. For t≥7
put k=floor((t−1)/6)≥1. The pairs 6j±1 for j≤k give
A(t)≥1+(1/3)Σ_{j≤k}1/j. The difference
Σ_{j≤k}1/j−log(6k+7) increases with k and begins at 1−log 13.
These bounds yield

    Σ_{n≤z,(n,6)=1} τ(n) ≤ z A(z)/3 + 2 C(z)/3 ≤ z(L+6)/9.

For F(t)=Σ_{n≤t,(n,6)=1} τ(n)/n the lower harmonic bound gives

    F(t) ≥ (1/3)∫₁^t A(u) du/u + 0.46 A(t)
         ≥ (log t)²/18 + (0.92/3) log t + 0.46²
         ≥ (log t+2.5)²/18                  when log t≥4.7.

Improve G≥F(z) by retaining four local differences. In the radical
grouping of Moving37 a prime p contributes g(p)=2/(p−2) to G
and at most f_p=Σ_{j≥1}(j+1)/p^j=(2p−1)/(p−1)² to F.
Expand each g(p) as f_p plus its positive remainder. The terms
using only the remainder at p give at least (g(p)−f_p) times
F(z/p) restricted to integers coprime to p. That restricted sum
is at least (1−1/p)² F(z/p), by summing out all powers of p.
All terms used in this expansion are distinct. Hence

    G ≥ F(z) + Σ_{p=5,7,11,13} F(z/p)/(p(p−2))
      ≥ 1.075 (L+2.5)²/18.

Indeed L≥0.44 log B−log 12>7.64 and
1+Σ_p (1−log p/(L+2.5))²/(p(p−2))>1.075 at this lower limit.
The last step uses log(z/13)>4.7.

Integrate (1) against dX/X² from B to infinity and multiply by
B/(B−1) to pass from 1/r to 1/(r−1). This gives the claimed
0.330, with arithmetic below.

## Consequences of the forced chain

Since 5 is simple, lifting in 4^(a/2)+1 gives 1+ν₅(a)=1.
The unique copy of 3 has already been paid by 5+1, so a different
odd block cannot be 2 modulo three. This proves the first parity
assertion. For a prime q≡2 modulo three other than 5, the only
possible free payment would come from a head 2q−1 divisible by
three. The full block of base three is already 3. Thus outside T
all copies at an end q come from Y, proving the second assertion
since every prime of Y is an end base. Now 29 occurs exactly once
in 4^7+1=5·29·113. If 7 divides a, lifting forces 29 to divide a
by the second assertion. If 3 divides a, then 13 divides Y and
has no free payment since 25 cannot occur with 5. Thus its
exponent is 1+ν₁₃(a), by lifting from 4³+1. If simple, 13 cannot
itself be a head since that would require 7 as an end base.
Its predecessor 7 must be a head since 4 is even.

## Splitting Y into two coprime factors

Write m=a/2. Then

    Y = (2^m+1−2^((m+1)/2)) (2^m+1+2^((m+1)/2)).

These positive odd factors are coprime since their difference is a
power of two. When m≡5 or 7 modulo eight, reduction modulo 5 and
3 shows that the factor containing 5 is 1 modulo three, and the
other is 2 modulo three. Indeed for m≡5 the minus factor contains
5, and for m≡7 the plus factor contains 5. Removing the single
copy of 5 therefore leaves two coprime integers each 2 modulo
three. Each contains at least one prime q≠5 that is 2 modulo
three to an odd exponent in Y. By the parity assertion these
give two distinct members of T.

This proves the stated large-n consequence. If the reciprocal
hypothesis fails and |T|≤1, then the only paid prime is at most
10^8, so [Unconditional36](Unconditional36.md) bounds n. When
the hypothesis holds, the preceding paragraph applies directly.

## Reproducible checks

The finite sums use integer upper rounding. For the first sum
replace log(1+u) by u below. The second sieve strikes all pairs
with a divisor through the square root of the larger entry. All
striking primes are below the smaller entry.

```python
from math import isqrt, log
from sympy import primerange, factorint, n_order
Q = 10**15
def bound(r):
    x = y = 2*r-1
    best = 0
    seen = set()
    for h in range(50):
        F = factorint(y)
        if len(F) != 1:
            return best
        p = next(iter(F))
        if p in seen:
            return best
        seen.add(p)
        assert p < 10**8
        if n_order(2,p)%8 == 4:
            best = (Q*((x+1)*2**h-y)+y-1)//y
        y = 2*y-1
    raise AssertionError
front = sum(bound(r) for r in primerange(14,10**6+1)
            if n_order(2,r)%8 == 4)
assert front < 21*Q//1000
B = 10**10
N = (B-1)//12
small = 10**6
step = 10**7
primes = bytearray([1])*(isqrt(2*B)+1)
for p in range(2,isqrt(len(primes))+1):
    if primes[p]:
        primes[p*p::p] = bytes((len(primes)-1-p*p)//p+1)
pairs = [(p,(-pow(u,-1,p))%p) for p in range(5,len(primes))
         if primes[p] for u in (12,24)]
total = 0
for lo in range(small//12+1,N+1,step):
    size = min(step,N+1-lo)
    f = bytearray([1])*size
    for p,r in pairs:
        i = (r-lo)%p
        if i<size:
            f[i::p] = bytes((size-1-i)//p+1)
    total += sum((Q+12*(lo+j)-1)//(12*(lo+j))
                 for j in range(size) if f[j])
assert total < 19*Q//1000
c = .44
L = c*log(B)-log(12)
assert 1+sum((1-log(p)/(L+2.5))**2/(p*(p-2))
             for p in (5,7,11,13)) > 1.075
d = 1-2*c
A = (L+6)/9
tail = B**(c-1)/(12*(1-c)) + 18/(12*1.075*c*(L+2.5))
tail += B**(-d)/144*(A*A/d + 2*c*A/9/d**2 + 2*c*c/81/d**3)
assert tail*B/(B-1) < .330
print(front, total, tail)
```

The check gives front = 20652525178007, total = 18351382538277
and tail less than 0.326666.
