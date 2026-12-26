# A vanishing fraction of the seed on paths with small terminal odd part

Let n be unitary perfect, a=v₂(n), Y=2^a+1, and X_p=p^v_p(n).
Use binary logarithms. A seed base p divides Y and its seed payment
is M_p=p^v_p(Y), possibly smaller than X_p. Select any family of
vertex-disjoint paths of odd full powers in n. Each starts at a
seed base's full power P=X_p and takes zero or more downward steps

    X ↦ (X+1)/2^g,      g=v₂(X+1)≤8,

with each result another full odd power. The last row X=2^t d−1
is unrestricted in t, and d is odd. For arbitrary fixed B>0
retain the paths with d≤(log a)^B.

**Theorem.** For every fixed ε>0, uniformly as a grows,

    ∑ log M_p ≪_{B,ε} a/(log a)^(1/2−ε).                         (1)

If each M_p=X_p the stronger estimate is

    ∑ log M_p ≪_{B,ε} a/(log a)^(1−ε).                           (2)

The sums are over the selected tops. This includes Mersenne
prime terminals, arbitrarily many paths and arbitrarily large
terminal costs. The first estimate allows arbitrary extra supply
at the seed. The proof uses [DenseDivisibility](DenseDivisibility.md)
and [EightSteps](EightSteps.md), including the external analytic
inputs cited there.

In particular, take the maximal paths in the [cover of PathPrices](PathPrices.md#exact-cancellation)
whose tops are seed bases. Every seed base is a top since a
whole odd supplier is impossible there. Thus for **all but o(a)
bits of Y** the path stops at a row whose odd output exceeds
every chosen fixed power of log a, in the sense of (1) for
each fixed B. Such a stop can be a branch, a split payment or
a step of size at least nine. This still permits unbounded a.

## 1. One long run and a small coefficient

Put L=log a. Each path is read upwards from its bottom 2^t d−1.
Let s be its total upward cost. The [height estimate](EightSteps.md#a-uniform-height-estimate-on-each-path)
gives log P≪t+log d+1. By disjointness ∑t≤a+1. For fixed t,d
there is at most one path since they determine the bottom.
Therefore t≤a^(2/5) contributes O_B(a^(4/5)L^B) bits. Work with
larger t throughout.

By the proof of that height estimate each word has the form

    u,  h ones,  v

where the costs of u and v are bounded by absolute constants.
Choose the last maximal run of ≥60 ones or use h=0 and take the
entire bounded word as u if there is none. For the prefix cost r
use z−1≥2^r(X−1) and log z≤log X+2^65 at the run input z.
There are only a fixed number of possibilities for u,v, however
large the constant. Since d≤L^B, the [short path argument](PathPrices.md#short-paths-above-nearly-pure-powers-of-two)
before (4) there, using the explicit estimate for the run, gives

    h ≤ L^A,       s=h+O(1),

for some fixed A (increase A to absorb constants). In detail,
z−1=2(2^(r+t−1)d−c) for bounded odd c when h>0, so the two
terms in the run bound are powers of log(2d) and log(2(r+t)).
Also, writing T=t+s,

    P=2^T d−C,        C odd,      2^s≤C<2^(s+1).                 (3)

Here C depends only on the word, starting at 1 and updating
by C ↦ 2^g C+1. In particular log P is asymptotic to t uniformly.

## 2. A bound on each payment

Write M=M_p and m=ord_M(2)/2. Since 2^a≡−1 modulo M, m divides
a and 2^m≡−1 modulo M. We claim, with W=s+log d+2,

    log M ≪ √(mW)+W.                                             (4)

For m≤4W this follows from M≤2^m+1. Otherwise choose
1≤j≤⌊√(m/W)⌋ with |jT−im|≤m/⌊√(m/W)⌋ for some integer i by
pigeonholing fractional parts. Raising (3) modulo M to power j
gives, for e=jT−im,

    2^max(0,−e) C^j ≡ (−1)^i 2^max(0,e) d^j mod M.

Both terms have O(√(mW)+W) bits. Equality as integers would
require e=0 and C=d by oddness. Then P=d(2^T−1), impossible
for large T. Indeed 2^T−1 would be a prime power whose prime
divides Y. Composite T is impossible since an odd prime power
p^f with p^f+1 a power of two has f=1 (even f gives 2 modulo 8,
and proper odd f gives a nontrivial odd cofactor). A prime
2^T−1 for T≥3 has odd order for 2 since T is odd. This proves
(4) without any assumption that M is the full power.

## 3. Large h forces wide spacing

It suffices to take 0<ε<1/2. Set H₀=L^(ε/4) and F=√L for (1),
or F=1 for (2). In the split case discard log M<t/F at total
cost ≤(a+1)/F. In the whole case log M≥t−1. Thus on all retained
paths t≪F log M. Consider h≥H₀ in a dyadic interval [H,2H),
with u,v,d fixed. By (4) and log d=O_B(log L),

    log M ≪ √(aH),          t ≪ F√(aH).

Any two distinct t,t' in this group have

    |t−t'| ≥ H^N                                                   (5)

for every fixed N and all sufficiently large a depending on N,B,ε.
Indeed the two run inputs are z=2^(r+t)d−C_u and its analogue
with t'. By [the uniform modulus](AllRuns.md#uniform-modulus-by-excluding-two-squares)
both are 1 modulo each prime q≤H−O(log H) with 2 primitive, with
at most four exceptions. These primes number ≫ H/log H. Those
dividing d number O_B(log L) and may be discarded. Subtraction
forces q−1 to divide |t−t'| for the rest. The elementary divisor
bound τ(j)=j^o(1) proves (5).

There are O(L^B) choices for d. The resulting total weight is

    ≪ L^B ∑_H [√(aH) + F a H^(1−N)].

Since H≤L^A, the first sum is negligible even compared with a/L.
Taking N large depending on ε,B makes the second O(a/L) as well.

## 4. Small h allows d to vary in one spacing estimate

For h<H₀, W≪H₀. Discard tops with base p dividing a. There are
at most log a of them, costing O(L√(aH₀)) by (4). Otherwise
ord_M(2)=2m divides p−1 by Euler's theorem, since it is coprime
to p. It therefore divides P−1. From t>a^(2/5), t≪F log M and
(4) we have m≫a^(4/5)/(F²H₀). For any two of these m,m' the gcd
is at least mm'/a since both divide a. Its odd part G satisfies

    log G ≥ (3/5−o(1))L,

because v₂(m)≤v₂(P−1)=v₂(C+1)≤s+1=O(H₀) by (3).

Fix the word, allowing all d simultaneously. If t'≥t then (3)
gives G dividing 2^(t'−t)d'−d. This integer is nonzero for
distinct paths, since equality forces t=t' and d=d'. Hence

    t'−t ≥ log G − log(max(d,d')) ≫ L.

All t are O(F√(aH₀)) and each payment costs O(√(aH₀)) bits.
There are O(H₀) words. Their total contribution is at most

    O(H₀√(aH₀) + Fa H₀²/L).

Adding the discarded weights proves (1) and (2). This spacing
argument builds on [PatternSpacing](PatternSpacing.md), with
one common coefficient C for each word and no fixed d in this
last comparison.

## Checks and limitations

[Exact controls](check_seed_mass.py) reconstruct the seed paths in
the five known examples, then exercise the order and spacing
identities with prime-power tops through 50,000, including proper
partial seed payments. The [transcript](seed_mass.log) records
1,459 nonzero comparisons, four tiny equalities with T≤2, and
8,706 comparisons between paths. The synthetic rows test the local
identities without requiring a unitary perfect number. [Lean checks](SeedPathMass.lean)
verify the coefficient update, cancellation in a field, congruence
at a prime power expressed in a monoid, and the budget division.
[Axiom output](SeedPathMass.log). These checks do not formalise
the analytic argument or establish the result for finiteness.
