# A second forced chain when the binary exponent is twice odd

Let n be unitary perfect with a=ν₂(n)≡2 modulo four and a≥6.
Use the [maximal odd chains](Gaps32.md) from
[lania980 with OpenAI Codex](https://gist.github.com/lania980/9a48976afd8a1b3933863102d2422960#file-unitary-md).
Write T for the odd primes dividing x+1 at a chain head x with
(x+1)/2 composite. All logs below are natural.

**Unconditional computer-assisted restriction.** If

    Σ_{q∈T} 1/q < 10^(−8),

then both 3,5 and 7,13 are maximal chains, with all four primes
simple. Consequently

    3 | a,    5 ∤ a,    13 ∤ a,    and 9 | a implies a > 10^2102.

In particular on the other twice-odd classes, a bounded number M
of paid primes forces one below 10^8 M. By [Unconditional36](Unconditional36.md)
at least two distinct paid primes are then required for sufficiently
large solutions on those classes. This leaves open the case of
the two forced chains. They actually occur together at n=87360.

## Counting the extra term in each free chain

Assume the reciprocal sum is below the threshold. The first chain
and 5∤a follow from [Even38](Even38.md), whose notation and finite
checks are used here. Every end base outside T divides Y=2^a+1,
so the order of two at that base is 4 modulo 8 and divides 2a.

Suppose 7,13 is absent. The head 7 is impossible since 7 is not
a seed, and 25 conflicts with 5. The free head 25 is excluded too.
A head 31 could only end at 61 by the checks of Even38, but the
order there is 60, excluded since 5∤a. Thus all Mersenne heads
except 3 contribute less than 0.0004 to log abundance. As there,
all heads with x+1=2^t d for d>1 odd supported on T, including
free payments into T, contribute below 0.000001.

The remaining heads have x=2r−1 with r prime dividing Y, r>13.
Use the bounds of Even38 up to B=10^10. The free heads with
r≤10^6 contribute less than 0.021. Proper powers x with r>10^6
cost less than 0.002, and prime x with 10^6<r≤B cost less than
0.019. These upper estimates allow the additional candidates
excluded here by 5∤a.

For prime x and r>B we have r=12k+1 by reduction modulo three
and four. The first block costs at most 1/(2r−1)<1/(2(r−1)).
Any further blocks require 4r−3 to be a prime power. Their total
additional cost is less than 1/(2(r−1)), by summing
1/(1+2^j(x−1)) for j≥1. For l=2,3 define

    P_l = Σ 1/(r−1)

over r>B with r≡1 modulo 12 and the first l of r,2r−1,4r−3
prime. We prove below that P₂<0.259 and P₃<0.095.

The contribution to this sum from 4r−3=b^d a proper power,
even allowing every integer base and exponent, is below 0.00004.
Indeed 1/(r−1)=4/(b^d−1) with b^d>4B−3. For squares use
4.001 Σ_{b≥200000} b^(−2) ≤ 4.001/199999. For d≥3 and b≤3000,
sum a geometric series starting at the first qualifying exponent,
at most 2·4.001/(4B−3) per base. For b>3000 bound the remaining
sum by 4.001·(3001/3000)/(2·3000²).

For a≥10, after the factor 8/5 from the first forced chain,
the remaining log abundance is therefore below

    0.0004 + 0.000001 + 0.021 + 0.002 + 0.019
      + (0.259+0.095+0.00004)/2 + 0.001 < log(5/4).

The last term covers the even block. For a=6 there is no r>13
since Y=65. The cost beyond 8/5 is then at most
0.0004+0.000001+1/64, again impossible. This proves that 7,13
occurs. Since 13 divides Y and has order 12 for two, 3 divides a.
Lifting from 4³+1=65 gives ν₁₃(Y)=1+ν₁₃(a), so 13∤a.

## The two sieve estimates

We adapt the weights of [Moving37](Moving37.md#an-explicit-tail-for-the-prime-pairs),
the local corrections of [Even38](Even38.md#the-infinite-tail)
and the remainder estimate of [Odd38](Odd38.md#a-bound-for-both-tails).
For l=2 or 3 the first l of 12k+1, 24k+1, 48k+1 have l distinct
roots in total at every prime above three. For squarefree d coprime
to six let g(d) be multiplicative with g(p)=l/(p−l), and take it
zero on the other integers. Put G=Σ_{d≤z}g(d), w=log z. With N_l(X)
the corresponding count on B<r≤X, the same square of the sieve
weights gives

    N_l(X) ≤ z + X/(12G) + (D/G)²,
    D = Σ_{n≤z} g(n) σ(n),

where σ is the sum of divisors. Indeed the formula in Moving37
uses f(d)=l^ω(d)/d on the allowed squarefree d. The quadratic
main coefficient is again 1/G by inversion. The absolute remainder
before squaring is bounded by Σ |λ_d| l^ω(d)=D/G upon substituting
the weights. The term z covers primes r≤z.

Write τ_l(n) for the number of ordered l-tuples of positive integers
with product n. On squarefree n coprime to six we have

    g(n) σ(n) = τ_l(n) ∏_{p|n} (1+(l+1)/(p−l)).

Expand the product over divisors and use τ_l(dm)≤τ_l(d)τ_l(m),
which follows by distributing the powers of each prime separately.
Writing A(t)=Σ_{j≤t,(j,6)=1}1/j, the bounds from Even38 give

    (log t+1.38)/3 ≤ A(t) ≤ (log t+3)/3,            t≥1.

If F_l(t)=Σ_{n≤t,(n,6)=1} τ_l(n)/n, summing A(t/j) with the
weights τ_{l−1}(j)/j gives

    3F_l(t) ≥ ∫₁^t F_{l−1}(v) dv/v + 1.38 F_{l−1}(t),

and the corresponding upper bound uses 3 in place of 1.38.
Here F₁=A. Thus F₂(t)≤((log t)²+12 log t+18)/18.
The sum of τ₂ over integers coprime to six up to t≥6 is at
most t(log t+6)/9 by Even38. For smaller t this last bound may
fail, so for **all** t≥1 use t(log t+9)/9 instead, by summing
the count bound v/3+2/3 over eligible j at v=t/j. The resulting
sum is ≤ t(log t+3)/9+2t/9+4/9, as required. Applying the same
count bound once more with τ₂ weights gives for τ₃ a bound
t((log t)²+16 log t+54)/54. We obtain

    D ≤ E_l z U_l(w),
    U₂(w)=(w+9)/9,          U₃(w)=(w²+16w+54)/54,
    E_l = ∏_{p≥5 prime} (1+l(l+1)/(p(p−l))).

The finite product check below gives E₂<2.1, E₃<5. For primes
above 2000 the log of the remainder is at most l(l+1)/(2000−l)
by integrating the upper bound l(l+1)/(t−l)².

For lower bounds take s=1.38 and put

    V₂(w)=(w²+4sw+2s²)/18,
    V₃(w)=(w³+9sw²+18s²w+6s³)/162.

The recursion above gives F_l(exp w)≥V_l(w). Group terms by
radical, where the unrestricted local contribution of positive
powers of p to F_l is (1−1/p)^(−l)−1. This is less than g(p)
by Bernoulli's inequality. Expand g(p) as this contribution plus
the difference. Keep the term using no differences and those
using a difference at exactly one prime p≤47. The remaining
part in each such term majorises F_l(z/p) restricted to integers
coprime to p, hence at least (1−1/p)^l F_l(z/p). Therefore

    G ≥ V_l(w) + Σ_{5≤p≤47 prime}
             ((1−1/p)^l/(1−l/p)−1) V_l(w−log p) =: G_l(w)

when z≥47.

## Integration and arithmetic

Choose z=√X exp(−c) with c=2.7 for l=2 and c=4.2 for l=3.
Partial summation bounds P_l by B/(B−1) times the integral of
N_l(X)/X² from B to infinity. With u=log X and w=u/2−c,
we may start at u=23<log B. The integrand in u is bounded by

    exp(−u/2−c) + 1/(12 G_l(w))
        + (exp(−c) E_l U_l(w)/G_l(w))².

For u≥500 use w≥0.49u, U₂≤1.04w/9, U₃≤1.07w²/54,
and only the leading terms of V_l. This costs less than 0.014
for l=2 and 0.0008 for l=3. Through 500 bound U_l from the
right of each interval and G_l from the left. The following
code computes the resulting bounds, rounding up the final
comparisons with slack.

```python
from math import exp, log, prod
from sympy import primerange
B = 10**10
s = 1.38
for l,c,E in [(2,2.7,2.1),(3,4.2,5)]:
    check = prod(1+l*(l+1)/(p*(p-l)) for p in primerange(5,2001))
    assert check * exp(l*(l+1)/(2000-l)) < E
    terms = [(log(p),(1-1/p)**l/(1-l/p)-1) for p in primerange(5,48)]
    def V(w):
        if l==2: return (w*w+4*s*w+2*s*s)/18
        return (w**3+9*s*w*w+18*s*s*w+6*s**3)/162
    def U(w):
        if l==2: return (w+9)/9
        return (w*w+16*w+54)/54
    a = 0
    for i in range(2300,50000):
        u = i/100
        w = u/2-c
        g = V(w)+sum(t*V(w-v) for v,t in terms)
        a += (exp(-u/2-c)+1/(12*g)+(exp(-c)*E*U(w+.005)/g)**2)/100
    tail = 2*exp(-250-c)
    if l==2:
        tail += (1.5+(exp(-c)*E*1.04*2)**2)/(.49**2*500)
    else:
        tail += 13.5/(2*.49**3*500**2)
        tail += (exp(-c)*E*1.07*3)**2/(.49**2*500)
    print(l,a,tail,(a+tail)*B/(B-1))
    assert tail < (.014 if l==2 else .0008)
    assert (a+tail)*B/(B-1) < (.259 if l==2 else .095)
```

## If nine divides the binary exponent

Under the same reciprocal hypothesis, there is a further restriction
on a. If 9|a, then

    ν₃₇(a)  ≡ −1 modulo 64,      ν₁₀₉(a) ≡ −1 modulo 256,
    ν₁₄₉(a) ≡ −1 modulo 32,      ν₅₉₃(a) ≡ −1 modulo 512.

In particular a exceeds 10^2102 in this case.

To see this, 4⁹+1=5·13·37·109 divides Y. No free head pays
37, since 73 has order of two equal to nine and 145 is not a
prime power. Nor does one pay 109, since 217=7·31. Thus
each p=37,109 has exponent e=1+ν_p(a) by lifting. Neither
can be simple. An end 37 cannot itself be a head since 19
cannot be an end base. Its predecessor 19 would have to be a
paid head with successor 20, as its own predecessor is even.
An end 109 has no predecessor since 55 is not a prime power,
and the head would pay 55 as odd part.

For e>1 write d=2^ν₂(e). The integer (p^d+1)/2 divides
(p^e+1)/2. Whenever the former has at least two distinct prime
factors including one below 10^8, the latter cannot be an internal
payment, which has to be a full prime power. It cannot be the
quotient (x+1)/2 at a head either, since the head
would be paid and the small prime would be in T. For odd e>1
at 37 use 19|(37^e+1)/2. This cannot be a pure power of 19
since its 19-part is at most 19e by lifting. At 109 the quotient
for d=1 already has two distinct small factors. The checks below
then force 64|e at 37 and 256|e at 109.

Since 37|a we also have 4^37+1 dividing Y, containing 149 and
593 each exactly once in 4^37+1. Both are 2 modulo three,
so by [Even38](Even38.md#consequences-of-the-forced-chain)
their exponents are even and equal to their valuations in Y.
Lifting gives e=1+ν_p(a) again. The same check gives the last
two congruences. Each listed entry certifies a divisor for the
next power d=2,4,8,… in order, and the division loop verifies
the presence of another prime.

```python
from sympy import isprime
data = {
    37: [5,89,17,5566657,449],
    109: [13,41,17,1601,1153,4375937,257],
    149: [17,7001,23873,97],
    593: [5,17,241,193,635969,257,769,345089]
}
lower = 1
for p,divisors in data.items():
    seed = 4**(9 if p in (37,109) else 37)+1
    assert isprime(p) and seed%p == 0 and seed%(p*p) != 0
    for i,r in enumerate(divisors,1):
        t = (p**(2**i)+1)//2
        assert isprime(r) and r<10**8 and t%r==0
        while t%r==0:
            t //= r
        assert t>1
    lower *= p**(2**(len(divisors)+1)-1)
assert lower>10**2102
```
