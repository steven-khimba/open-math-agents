# Many prime factors of the binary exponent in the remaining twice-odd case

Use the maximal odd chains of [Even39](Even39.md) following
[lania980 with OpenAI Codex](https://gist.github.com/lania980/9a48976afd8a1b3933863102d2422960#file-unitary-md).
Write a=ν₂(n)=2m with m odd, Y=4^m+1 and let T be the distinct odd
primes paid by heads x with (x+1)/2 composite. Logs are natural.

**Unconditional computer-assisted restriction.** If n is unitary
perfect, a≥10 and Σ_{q∈T}1/q<10^(−8), then

    ω(m) ≥ 22,        and if 9|m then ω(m) ≥ 29 and m > 10^2228.

Consequently, when m has at most 21 distinct prime factors and
|T|≤M, at least one paid prime is at most 10^8 M. The argument
does not bound the number of prime factors of m above.

We use the forced chains 3,5 and 7,13 of Even39. Thus 3|m,
5 and 13 are absent from m, and every prime outside T that
is a chain end base divides Y. No prime below 10^8 belongs to T.

## Propagating small primes if 9 divides m

Start with D=9·37^63·109^255·149^31·593^511, a divisor of m by
[Even39](Even39.md#if-nine-divides-the-binary-exponent).
Suppose p<10^8 is a new prime dividing 4^D+1 exactly once.
It divides Y and is an end base. If p≡2 modulo three and p≠5,
its order in Y is even by [Even38](Even38.md#consequences-of-the-forced-chain),
so p divides m by lifting.

For other p in the list below, exclude a free supply by checking
that 2p−1 is not a prime power. Then the exponent of p in n is
its exponent in Y. We must exclude a simple end p. Follow the
possible predecessors from p by x↦(x+1)/2, stopping at the first
integer that is not an odd prime power. At each possible head,
(x+1)/2 must be a power of two or an odd prime r. Indeed a
composite with any odd prime would give a member of T below 10^8.
In the prime case r would be a repeated end base dividing Y, so
ord_r(2) is 4 modulo 8, coprime to 5 and 13. Also r≡1 modulo
three since 2r−1 cannot share the already used base three, and
3 itself is not a seed. When none of these heads is possible,
p repeats and lifting again gives p|m. Thus replace D by Dp.

The following certificate forces 24 more distinct primes besides
the initial five. Allowing arbitrary perfect powers in the successor
and predecessor checks only enlarges the possibilities.

```python
from sympy import isprime, perfect_power, n_order
D = 9*37**63*109**255*149**31*593**511
extra = [1789,5477,5669,10729,42697,48397,56929,123373,142573,
         147853,202613,241981,263293,328621,353429,385493,
         408169,427717,1024729,1065773,1577377,1710869,1758389,1867717]
def pp(x):
    return isprime(x) or perfect_power(x)
for p in extra:
    assert isprime(p) and D%p and p<10**8
    u = pow(4,D,p*p)+1
    assert u%p==0 and u%(p*p)!=0
    if p%3==1:
        assert not pp(2*p-1)
        x = p
        while x%2 and pp(x):
            x = (x+1)//2
            assert x & (x-1)
            if isprime(x) and x%12==1:
                d = n_order(2,x)
                assert d%8!=4 or d%5==0 or d%13==0
    D *= p
assert len(extra)==24 and D>10**2228
```

## Large free heads when 9 does not divide m

Now ν₃(m)=1. Beyond the two forced chains the log abundance
required is log(65/64). Since 3|m and a≥10, a≥18. The binary
factor contributes below 0.000004. As in Even39 the other
Mersenne heads cost below 0.0004 and heads with x+1=2^t v,
v>1 supported on T, cost below 0.000001. All remaining heads
are 2r−1 for a prime r dividing Y. We have r≡1 modulo 12.
The possibilities through r=13 are excluded by the forced
chains and congruences.

Take B=10^10. We bound all such free heads through B as follows.

* For r≤10^6 use the forward check of Even38,
  with the extra order tests for ν₃(m)=1 and 5,13 absent from m.
  The sum of log contributions is below 0.00538.
* For 10^6<r≤B, if 2r−1 is a proper power, or is prime followed
  by a proper power 4r−3, charge the full 1/(r−1). The sum
  is below 0.00001.
* For prime 2r−1 and prime 4r−3 charge the full 1/(r−1), without
  needing the second block actually present. For other primes
  2r−1 that divide Y charge 1/(2(r−1)), covering a singleton.
  The two charges together are below 0.00223. An uncounted
  singleton prime 2r−1 must be in T and these cost below
  2·10^(−8) in total.

Here is a reproducible check. For a prime r the test removes
the two-part of r−1 and the factors of 5 and 13, then optionally
removes all but one factor of three. If r divides Y the remaining
number is an odd multiple of ord_r(2)/4. In the segmented sieve
we deliberately omit the three-part filter for an upper bound.
Every number struck there exceeds the largest sieving prime.
The contributions are rounded up using integer arithmetic.

```python
from math import isqrt
from sympy import primerange, isprime, factorint
Q = 10**16
P, B = 10**6, 10**10
def test(r,strict=False):
    w = r-1
    w //= w & -w
    for p in (5,13):
        while w%p==0:
            w //= p
    if strict:
        while w%9==0:
            w //= 3
    return pow(2,2*w,r)==r-1
def charge(r):
    x = y = 2*r-1
    best = 0
    seen = set()
    for h in range(50):
        F = factorint(y)
        if len(F)!=1:
            return best
        p = next(iter(F))
        if p in seen:
            return best
        seen.add(p)
        assert p<10**8
        if test(p,True) and p not in (3,5,7,13):
            best = (Q*((x+1)*2**h-y)+y-1)//y
        y = 2*y-1
    raise AssertionError
front = sum(charge(r) for r in primerange(14,P+1)
            if r%12==1 and test(r,True))
assert front<538*Q//100000
powers = 0
for b in primerange(3,200001):
    z = b*b
    while z<4*B:
        for t in (2,4):
            r = (z-1)//t+1
            if ((z-1)%t==0 and P<r<=B and r%12==1 and isprime(r)
                and test(r) and (t==2 or isprime(2*r-1))):
                powers += (Q+r-2)//(r-1)
        z *= b
assert powers<Q//100000
N = (B-1)//12
step = 10**7
pairs = [(p,(-pow(u,-1,p))%p,u)
         for p in primerange(5,isqrt(4*B)+1) for u in (12,24,48)]
both = single = 0
for lo in range(P//12+1,N+1,step):
    size = min(step,N+1-lo)
    f = bytearray([1])*size
    g = f[:]
    for p,r,u in pairs:
        i = (r-lo)%p
        if i<size:
            a = g if u==48 else f
            a[i::p] = bytes((size-1-i)//p+1)
    k = f.find(1)
    while k!=-1:
        r = 12*(lo+k)+1
        if test(r):
            if g[k]:
                both += (Q+r-2)//(r-1)
            elif test(2*r-1):
                single += (Q+r-2)//(r-1)
        k = f.find(1,k+1)
print(front,powers,both,single)
assert 2*both+single<446*Q//100000
```

The replay gives 53741543503288, 53657907254, 7577785867015
and 29262756659286 in the printed order.

For r>B the cases where 2r−1 or 4r−3 is a proper power cost
less than 0.00008 together. The latter is in Even39. For the
former sum 2/(b^e−1) over b^e>2B−1, e≥2. The squares cost
at most 2.001/141420, and the higher powers cost at most
3000·4.002/(2B−1)+2.001·(3001/3000)/(2·3000²) as there.

For l=2,3 let P_l sum 1/(r−1) for r>B with r dividing Y,
r≡1 modulo 12 and the first l of r,2r−1,4r−3 prime.
The remaining log abundance is at most (P₂+P₃)/2 as in Even39.
The preceding bounds imply

    (P₂+P₃)/2 > 0.0073.

Indeed the charges subtracted from log(65/64) total less than
0.00811. In particular there are more than 73 million distinct
candidates r required here if the sums are restricted to actual
free heads, which is also valid in the proof.

## Counting by orders instead of an unrestricted sieve

Group the primes r by d=ord_r(2)/4 dividing m. Thus r=1+4dxk
for k≥1 where x=1 if 3|d and x=3 otherwise. There are at most
cd such primes above B, with c=0.041 if 3|d and c=0.061 otherwise.
Indeed all divide 4^d+1 so d≥17. When 3|d no such prime divides
4^(d/3)+1, and the quotient is less than 4^(2d/3). Taking logs
and dividing by log B gives the asserted bounds.

Because 5 and 13 are absent from d, the primality requirements
exclude l different residues at each of these primes. Thus only
A=33 or 20 classes modulo 65 are possible for l=2 or 3 respectively.
In each such progression r−1 increases by steps of 260dx. Write
B for the lower bound on r−1, which holds since r>B is integral.
If there are N terms in one class, their reciprocal sum is at most

    1/B + log(1+260dx N/B)/(260dx)

by comparison with an integral. Summing and using concavity with
ΣN≤cd gives the bound

    J(d)= A/B + A log(1+260xc d²/(AB))/(260dx).

There is also a decreasing bound (1+log d)/(4d) by summing
over the first d multipliers in the progression 1 modulo 4d.
We need an upper bound valid if d is replaced by any larger
value with the same three-divisibility. Put

    v=√(AB/(65xc)),      K=A/B + 0.41 √(Ac/(65xB)).

Then J(d)≤K since log(1+t²)≤0.82t for t≥0. This elementary
inequality follows by checking zero and the larger critical
point (1+√(1−0.82²))/0.82 of the difference. Also J is decreasing
for d≥v, since log(1+t²)/t decreases for t≥2 by differentiation.
Take the minimum of K and the harmonic bound, including J as
a third choice only for d≥v. The result is nonincreasing.

If ω(m)≤21, besides three the other primes are at least the
first twenty primes other than 2,3,5,13, coordinate by coordinate.
Hence the total is majorised by summing the decreasing bounds
over all products of these twenty small primes with arbitrary
nonnegative exponents, times 1 or 3 since ν₃(m)=1.
For a partial product d above 10^9, sum the harmonic bound
over all remaining exponents by geometric series. For the set
S of primes yet to be processed this gives

    (1+log d + Σ_{p∈S} log p/(p−1)) ∏_{p∈S} p/(p−1) / (4d).

The following calculation gives an upper bound below 0.0070,
a contradiction. The comparison has more than 0.0003 slack
against the required lower bound.

```python
from math import log, log1p, sqrt, prod
P = [7,11,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89]
B = 10**10
def bound(i,d,three):
    if d>10**9:
        return ((1+log(d)+sum(log(p)/(p-1) for p in P[i:]))
                *prod(p/(p-1) for p in P[i:])/(4*d))
    if i==len(P):
        x,c = (1,.041) if three else (3,.061)
        s = 0
        for A in (33,20):
            v = sqrt(A*B/(65*x*c))
            J = A/B + A*log1p(260*x*c*d*d/(A*B))/(260*d*x)
            K = A/B + .410*sqrt(A*c/(65*x*B))
            s += .5*min(K,(1+log(d))/(4*d),J if d>=v else K)
        return s
    ans = 0
    while d<=10**9:
        ans += bound(i+1,d,three)
        d *= P[i]
    return ans + bound(i,d,three)
result = bound(0,1,False)+bound(0,3,True)
print(result)
assert result < .007
```

The replay gives 0.006912840378606112.
