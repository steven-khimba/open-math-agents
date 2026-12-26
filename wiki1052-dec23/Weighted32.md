# A weighted bound for the defect using earlier odd payments

Let n be unitary perfect, a=ν₂(n), H the largest binary logarithm
of an exact prime-power block, K=Ω(n)−2ω(n)+3 and q=Ω(2^a+1).
Use the chain decomposition of [Defect30](Defect30.md), which
credits [lania980 with OpenAI Codex, Unitary.md, Sections 1–3](https://gist.github.com/lania980/9a48976afd8a1b3933863102d2422960#file-unitary-md),
and the [base-two Artin density input](ArtinForest.md#inputs-and-provenance).
Put c=1+1/0.53949 and λ=1.763. All logarithms are binary.
Then

    H ≪ (K+1)² (cλ)^K c^(−q),
    K ≥ (0.4290−o(1)) log H.                                       (1)

This improves [Payments31](Payments31.md). It uses neither abc nor
a geometric height inequality. The constant in the height bound
is ineffective here. The argument still permits unbounded K.

The two changes are to track the odd part of the numerator and to
distinguish a payment covered by earlier supplies of the same
prime from one exceeding them. A repeated square end receiving
no earlier odd payments also saves a term in the head count.

## Counting heads more closely

Order the maximal odd chains x ↦ 2x−1 and the even singleton by
increasing head x. An odd chain has h+1 terms and end

    y=p^e=1+2^h(x−1).

After telescoping the abundance ratio of this chain is
2^h(x+1)/y. The odd part of the final identity reads

    (2^a+1) ∏ (x+1)_odd = ∏ y

over odd chains. Thus each prime of an odd payment has a unique
target end. For each odd end p^e write d for the total number
of copies of p paid by strictly earlier **odd** heads. A simple
end has d=0 since all such odd parts are strictly below p.

Write b for the number of odd chains, r for the number of ends
with e≥2, E=Σ_ends(e−1)≤K and r₀ for the number with e=2,d=0.
As in Payments31, Σ_heads(Ω(x+1)−2)≤K−q and all summands are
nonnegative. Apart from 3 a zero-cost head must be 2p−1 for
an odd prime p belonging to a repeated end, since otherwise
p is itself a predecessor. Such heads are distinct for distinct
p. We claim

    b−r+r₀ ≤ K−q+O(1).                                             (2)

Indeed a square end p² with d=0 cannot have such a head unless
the head x of its own chain satisfies x≤2p−1. Otherwise 2p−1
is an earlier odd head paying p. If x≤2p−1 then

    2^h ≥ (p+1)/2,        2^(h+1) | p²−1.

One of p±1 has two-order one, so 2^h divides the other. For
large h the only possibilities for p are 2^h−1, 2^h+1 or
2^(h+1)−1. Correspondingly x−1 equals 2^h−2, 2^h+2 or
4(2^h−1). By the [uniform modulus argument](AllRuns.md#uniform-modulus-by-excluding-two-squares)
all but at most two primes ℓ≤h−⌈5 log(4h)⌉ with 2 primitive
divide x−1. In the first two cases ℓ−1 divides 2(h−1),
and in the third it divides h. Each list has O(√h) members
by pairing divisors. This contradicts the positive primitive-root
density for large h. Hence h, and therefore p, is bounded in
these exceptional cases. This proves (2).

## Reduced numerator and denominator

At each prefix use the reduced ratio N/D and set

    s=log D,       A=log N_odd=log N−ν₂(N),       V=s+A/2.

Here 1≤N/D≤2, so 0≤A≤s+1. The next head satisfies
log x≤s+log(4(b+1)) by the deficit estimate in Defect30.
Every additive error below is O(K+1), uniformly over all steps,
since b≤2K+O(1), ν₂(x+1)≤K+1 for odd heads, and e≤K+1.
A prime on a symbol denotes the next prefix.

For each odd prime p of an end the exponent of p in the reduced
numerator is precisely the total number of copies already paid
if the end is still ahead, and zero otherwise. This follows by
subtracting the full end exponent when the end appears, since
total payments never exceed it. In this description include
**all** payments already made, including those from 2^a+1 if
the even singleton has passed. In contrast d and all the
weights below use only odd heads. Ignoring earlier copies
from the even singleton only weakens the inequalities.

At the current odd step let L=log p and let U be the log of
the product of all odd payments of this head to strictly later
ends, counted with multiplicity. Call this step marked if U>0.
Then

    dL≤A,              U≤log x,
    A'≤A+U−dL,
    s'≤s+(e−d)L,
    s'≤s+h+U−dL+O(K+1).                                            (3)

For the third line cancel at least p^d against the new end.
For the fourth line the new numerator has odd part of log A'
and its two-order increases by at most h+ν₂(x+1). This remains
true if a power of two in D cancels all or part of that increase.
Use D'≤N' and log N≤s+1. At the even singleton itself,
s'≤s+a and A'≤A+log(2^a+1), so V'≤(5/2)V+O(K+1) by the
head bound. This is a single absolute factor.

## Weights on the payments

For each marked source and each distinct later target to which
it pays, assign one weight. Put t₁=1.526, t₂=1.155. If the
multiplicity of this payment exceeds the total multiplicity
already sent to that target by earlier odd sources, assign t₁.
Otherwise assign t₂. The latter rule handles multiple copies
from one source without assuming one prime per payment.

At a source let T be the largest outgoing weight, or 1 if
unmarked. At an end let I be the product of all incoming
weights, or 1 if there are none. Then

    ∏ T ≤ ∏ I.

A step with T=t₂ has U+dL≤A. Indeed the earlier odd copies
at each later target suffice for the entire new payment, and
none are copies of the current target p. All were in the odd
numerator before this step. This argument needs no copies
from the even head.

If d=0,1,2 then I is bounded respectively by 1,t₁,t₁t₂.
For d≥1 we also have

    I ≤ t₁^((d+1)/2).                                               (4)

The first source uses t₁ and sends at least one copy. Every
subsequent t₁ requires at least two copies, and each t₂
requires at least one, with t₂²≤t₁.

## Growth per step

In the following bounds F≥1 denotes a factor such that

    V' ≤ F V + O(K+1).

We prove

    F I/T ≤ c                              for e=1,
    F I/T ≤ c λ                            for e=2,d=0,
    F I/T ≤ λ^(e−1)                        for all other e≥2.      (5)

For e=1, use h≤(c−1)log x+O(1) from Defect30. Equation (3)
gives V'−V≤(c−1)s+3U/2+O(K+1). For T=1 take F=c.
For T=t₁ use U≤s+O(K+1), giving F=c+3/2. For T=t₂
use U≤A≤s+1, giving F=1+(c+1/2)/(3/2). Indeed the ratio
((c−1)s+3A/2)/(s+A/2) is increasing in A for fixed positive
s, and an additive one in A costs O(1). These F satisfy (5).

For e≥2 use the lifting bound of Payments31,

    h≤L+O(log(e+1)),         (e−1)L≤s+O(K+1).

For unmarked steps (3) gives F=1 when d≥1 and
F=1+1/(e−1) otherwise. For any marked step,

    V'−V ≤ (e−3d/2)L + U/2.                                       (6)

When d=e, U≤log x≤eL so F=1 as well. If d=0, take
F=3/2+e/(e−1), at most 7/2 for e=2 and 3 for e≥3.
These cases satisfy (5) using (4) and the separate d=1,2
bounds. In particular for e≥3, t₁^((e+1)/2)≤λ^(e−1).

For e=2,d=1 and a marked step the increase is at most
(L+U)/2. At T=t₁ use L≤A and U≤s+O(K+1). Then
(L+U)/2≤2V/3+O(K+1) since A≤s+1. At T=t₂ we have
L+U≤A, so the increase is at most V/3+O(1). The two
weighted factors are thus bounded by 5/3 and 4t₁/(3t₂).

For e=3,d=1 or 2 and a marked step take F=9/4 or F=2,
respectively, by (6) and L≤s/2+O(K+1). The weighted
bounds are (9/4)t₁/t₂ and 2t₁. For e≥4, 1≤d<e, a marked
step has F≤5/2 by (6), and I≤t₁^(e/2). The bound
(5/2)t₁^(e/2)/t₂≤λ^(e−1) holds at e=4 and improves by
a factor √t₁/λ<1 at every increment. This proves (5).

## Multiplication and constants

The original F are at least one, so their product controls
the product on every subinterval. By ∏T≤∏I, (5) and (2)
the product over all steps is

    ≪ c^(b−r+r₀) λ^E ≪ c^(K−q) λ^K.

The even step costs only its fixed factor. Summing the additive
errors over O(K+1) steps gives this bound times O((K+1)²)
for every V. The head bound and log y≤c log x+O(1) control
the actual blocks before cancellation. This proves (1), since
1/log(cλ)=0.4290341392… and the logarithmic error is o(K).

The following exact rational checks cover the endpoints of the
inequalities, with the two geometric comparisons proved above.

```python
from fractions import Fraction as Q
c = 1 + Q(100000,53949)
t, u, v = Q(1526,1000), Q(1155,1000), Q(1763,1000)
assert u*u <= t < v and t < v*v
assert c+Q(3,2) <= c*t and 1+(c+Q(1,2))*Q(2,3) <= c*u
assert Q(7,2) <= c*v and 3 <= v*v
assert t*u <= v and t*t <= v*v
assert Q(5,3) <= v and Q(4,3)*t/u <= v
assert Q(9,4)*t/u <= v*v and 2*t <= v*v
assert Q(5,2)*t*t/u <= v**3
```

For an independent finite control the following checks compare
the reduced odd numerator against all previous payments at each
prefix of the five examples in Defect30. They also exercise the
incoming weight bound for every ordered decomposition of up to
16 copies into positive source multiplicities.

```python
from collections import Counter
from sympy import factorint

def compositions(d):
    if d == 0:
        yield ()
    for k in range(1,d+1):
        for rest in compositions(d-k):
            yield (k,) + rest

checks = 0
for d in range(1,17):
    for parts in compositions(d):
        paid, I = 0, Q(1)
        for k in parts:
            I *= t if k > paid else u
            paid += k
        assert I**2 <= t**(d+1)
        if d == 2:
            assert I <= t*u
        checks += 1
assert checks == 65535

prefixes = 0
for n in (6,60,90,87360,146361946186458562560000):
    f = factorint(n)
    even = 2**f[2]
    odd = {p**e:p for p,e in f.items() if p != 2}
    heads = sorted([x for x in odd if (x+1)//2 not in odd] + [even])
    rows = []
    for x in heads:
        h, y = 0, x
        while x != even and 2*y-1 in odd:
            h, y = h+1, 2*y-1
        rows.append((x,h,y))
    loc = {odd[y]:x for x,h,y in rows if x != even}
    R, paid, odd_paid = Q(1), Counter(), Counter()
    for x,h,y in rows:
        numerator = R.numerator
        while numerator % 2 == 0:
            numerator //= 2
        assert factorint(numerator) == {p:k for p,k in paid.items()
                                        if loc[p] >= x}
        factors = factorint(x+1)
        factors.pop(2,None)
        if x != even:
            earlier = odd_paid[odd[y]]
            late = {p:k for p,k in factors.items() if loc[p] > x}
            if all(k <= odd_paid[p] for p,k in late.items()):
                needed = odd[y]**earlier
                for p,k in late.items():
                    needed *= p**k
                assert numerator % needed == 0
            odd_paid.update(factors)
        paid.update(factors)
        R *= Q(2**h*(x+1),y)
        prefixes += 1
    assert R == 2
print(checks,prefixes)
```

Both code blocks run in order gave 65,535 multiplicity checks
and 16 pre-step numerator checks. These are arithmetic controls
only. They do not verify the prime-density input.
