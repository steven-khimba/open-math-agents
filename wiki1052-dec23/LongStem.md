# A nearly linear divisor bound from a compulsory chain

Let n be unitary perfect. Write a=v₂(n)=km, with k a power of two
and m odd. A split prime receives factors from at least two distinct
rows X_p+1, where X_p is the full power of p in n. Start at the
binary row, follow every odd payment, and stop each path at its first
split odd prime. Let D be the product paid to these stops, including
direct payments from 2, and J=Ω(D) counting multiplicity. These are
the transfer quantities in [the split layer argument](../erdos1052-research/research/erdos1052/erdos1052-split-transfer-layers.md).
The letter D has a different meaning in LatticeBudget.

**Result.** With an absolute implied constant,

    τ(m) ≪ (1+J)^(1+1/77926).                                    (1)

The previous exponent was 3/2. If m has at most 77,926 different
prime factors, the bound is linear. So is the bound for any even
number of different prime factors. The size of an individual prime
factor remains uncontrolled. In particular (1) does not bound a.

The new step is to look at the first gap in the path above the
smallest Mersenne prime. A short calculation relative to this gap
forces a second run of consecutive rows. The first run supplies
moduli that rule out early starts of the second run. There is no
bound on how many other leaves, branches or vertices occur later.
All finite computations are elementary.

## Local claim

For positive integers b and d with d odd, put

    F=Φ_{2d}(2^b),   g=bd/rad(d),   x=2^g,   N=b φ(d).

Consider a forest of odd full prime powers with distinct bases, root
product F and no odd payments leaving the forest. Thus each vertex y
satisfies y+1=2^t times the product of its children, t≥1. Suppose
g≥13,000,000, all bases exceed 12,600,000 and the abundance A,
the product of 1+1/y, is less than 2. Assume ω(d) is odd. Then

    at least 77,926 distinct odd primes divide g.                  (2)

When b=k this requires **the squares of all these primes** in m.
We use the claim only on unchanged layers. The exclusion of small
bases costs at most 12,600,000 layers across a disjoint family,
even for arbitrarily high prime powers.

### The required accuracy

By Möbius inversion, writing r=rad(d),

    2^N/F = ∏_{s|r} (1+x^(−s))^(−μ(r/s)).

The factor at s=1 is 1+1/x. The first remaining term in the log
is negative and dominates all later terms by geometric summation.
The absolute error in log from omitting s≥3 is at most 2/x³.
Here and in the local proof log means the natural logarithm.
Cancellation on the forest gives A=2^C/F for integral C. Since
1≤A<2 we must have C=N and

    log(1+1/x)−2/x³ ≤ log A < log(1+1/x).

Every row y therefore exceeds x. Leaves are Mersenne primes since
an odd proper power plus one has an odd cofactor and an even power
is 1 modulo 8. The indices are distinct odd primes. All rows are
1 modulo 3 since neither y nor y+1 may be divisible by 3. Thus
each t is odd.

Follow each leaf up to, but excluding, its first parent with two
or more children. On this path the leaf is 2^e x−1, and a step
of cost t sends y to 2^t y−1 and e to e+t. The form 2^e x−c
with 1≤c<2^e persists. Let α be the sum of 2^(−e) over all
these vertices, with no contributions from mergers or above. Then

    1−10/x < α < 1.                                               (3)

Indeed each retained term in log A lies between 2^(−e)/x and
2^(−e)/(x−1), by 1/(y+1)<log(1+1/y)<1/y. To bound the rest,
choose one child at each nonleaf, partitioning into paths from
distinct leaves. On a path from leaf z the first merger has
value w with w+1≥2xz, and thereafter y−1 at least doubles at
each step. This omitted part costs at most 2/(w−1)≤2/(xz).
Summing over leaves gives at most 4/x² since ∑1/z≤2 log A<2/x.
Combining with the lower bound on log A proves (3).

If g is odd, all leaf offsets e are even, starting at 2 or above.
For each such starting offset e, the entire path contributes
at most ∑_{j≥e}2^(−j)=2^(1−e), allowing both parities for j.
Summing over the distinct even starts gives at most 2/3.
If g is 2 modulo 4 the signed factor argument below rules out
the forest. Hence we need only 4|g.

### The first gap

For even g each leaf starts at an odd positive offset and each
start is unique. By (3) the leaf at 1 must occur. Otherwise the
sum is bounded by ∑_{e odd ≥3} 2^(1−e)=1/3. Write K for the first
missing scale on its path. Through K−1 its rows are

    y_e = 2^e(x−1)+1,     1≤e<K.

Suppose K≤12,600,000. The path misses K+1 as well since every
step has odd cost. With q=2^(−K) its missing weight relative to
the entire geometric series lies between 3q/2 and 2q. A different
leaf before K would itself give at least 2q, contradicting α<1.
If there is no leaf at K then all others give at most 4q/3,
by summing over K+1,K+3,… or the smaller tail starting at K+2.
This contradicts (3) since 10/x<q/6. Thus K is odd and a second
leaf starts exactly at K. This argument adapts the [first missing
scale calculation](../erdos1052-research/research/erdos1052/erdos1052-pure-prime-square.md#the-first-missing-scale-and-the-terminal-cap)
to full prime powers using (3).

### Two residue calculations with arbitrary later paths

Use all odd primes p<2000 with 2^1260=1 modulo p. Reject any row
that is 0 or −1 modulo one of them. In the first case its base
is too small, and in the second its successor would pay such a
base. At each step we may take the next path cost to be any
positive odd integer or stop the path.

The [enumeration](check_long_stem.py) uses H=18. It first works
at absolute scales 1 to H, starting any subset of leaves on odd
scales. The only possible multiple of 4 for g modulo 1260 is 0.
Now work at scales K through K+H. The old path was last present
at K−1 with residue 1 at every test prime. It must skip K.
A new leaf is required at K, and further leaves can start at any
even offset from K. A new leaf at K+e has residue 2^(K+e)−1.
The recurrence multiplies by 2^t and subtracts 1 on each path.
The necessary outcomes are

| K modulo 1260 | Surviving lists | Compulsory consecutive scales on one new path |
|---|---:|---|
| 1 | 15 | K through K+9, starting at a leaf |
| −1 | 74 | K+2 through K+9, starting at a leaf |

For the second row there is also a leaf at K with its parent at K+1.
These are overcounts of possible forests.

Here is why the pruning is safe. Give local offset e weight 2^(H−e).
The target is 2^H in the first calculation, 2^(H+1) in the second
after subtracting the old path through K−1. By (3) the true total
is strictly below target and within 1/3 unit of it. Each started
path adds less than one unit beyond H. At the end, starts above H
add at most 4/3 units by the odd-index spacing. Thus the retained
sum plus the number of paths plus two must reach the target.
When only starts through e have been processed, future starts at
e+2,e+4,… add at most (2/3)·2^(H−e) in total. The code allows
two spare units then as well. No limit on the number of future
starts enters either test.

### Repeating the test with the longer first path

Let V(L) be the lcm of p−1 over odd primes p≤L for which 2 is a
primitive root. If y_1,…,y_(L−1) occur then V(L)|g for L≤12,600,000.
Indeed whenever x≠1 modulo such p there is an e from 1 to p−1
with 2^e=−1/(x−1) modulo p. Then p divides y_e, impossible.
So 2^g=1 and p−1 divides g.

The residue table gives K≥1259, hence V(1259)|g. Put j=1260t+1,
where t≥1 and K is j or j−2. In both cases the leaf at j is
compulsory and so are at least eight consecutive rows

    2^h(2^(g+j)−2)+1,    h=0,…,7.

For V=V(L), reject if gcd(j,V)>1, since g+j is prime and exceeds
j. If gcd(j−2,V)>1 then K=j−2 is impossible, so the run must
extend through h=9. Test those required rows at odd primes p
with 2^V=1 modulo p, replacing 2^(g+j) by 2^j. A zero is fatal.

| L | Test primes up to | t tested from 1 | Excluded by gcd | Excluded by a row |
|---:|---:|---:|---:|---:|
| 1,259 | 20,000 | 285 | 150 | 135 |
| 360,000 | 1,000,000 | 10,000 | 7,156 | 2,844 |

The first line forces K≥1260·286−1, permitting the second.
The second forces K>12,600,000, contrary to the assumed early
gap. Thus the initial run always reaches 12,600,000. The lcm
V(12,600,000) has 77,926 distinct odd prime factors. This proves
(2). [Exact log](long_stem.log). An [independent C++ count](check_stem_period.cpp)
uses a prime bitmap and trial division for the last lcm
([output](stem_period.log)).

### Why g twice odd cannot occur

Write b=2u with u odd. Apply the [signed factorisation](../erdos1052-research/research/erdos1052/erdos1052-pure-prime-square.md#the-split-seed-excludes-all-other-pure-negative-layers-at-k2)
to 4^(uc)+1 for c|d, using factors 2^(uc)±2^((uc+1)/2)+1.
The same sign transport applies since the index ratios are
unchanged. In Möbius inversion each prime stays on the sign
determined at d, so F splits into two coprime integers.
Put h=g/2. One factor, normalised by 2^(N/2), is

    (1−z+z²/2)^(−1) (1+O(z³)),     z=2^((1−h)/2).

Indeed the term at h is inverted and the remaining indices are
odd multiples ≥3h, whose log errors sum to at most 4z³.
This ratio lies strictly between 1 and 3/2 at the stated g.
The roots in that factor are whole prime powers by coprimality.
Their subforest has abundance at least 4/3 by the next power
of two, exceeding A. No simplicity of the roots was used.

## Counting the layers

Use b=k first. In the decomposition into F for d|m, move later
copies of each nonsplit binary prime to its first index. Order
and lifting give at most ω(m)+Ω(m) affected indices. Each remaining
layer with no transfer is a forest as above. Write w=ω(m),
T=τ(m), E for the number of d|m with even ω(d).
The [previous split layer bounds (1)–(3)](../erdos1052-research/research/erdos1052/erdos1052-split-transfer-layers.md)
give

    2^w ≪ J+1,     Ω(m) ≤ 2J+5w,     E ≤ 3J+6w+2.

In particular affected indices and indices paying a split prime
together cost O(1+J). At most 13,000,000·2^w indices have small g,
since g and the support of d determine d. The forests are disjoint,
so at most 12,600,000 contain a small base. All remaining odd-support
indices satisfy (2). Therefore T≪1+J if w<77,926.

More explicitly, for m>1 either

    T ≤ 13,000,000·2^w + 12,600,000 + 6J + 12w + 2,

or m contains the squares of all 77,926 specified odd primes,
in which case J≥2^77925−155854 by the squarefree count
2^(w−1)≤J+2+2w. The error terms in the first alternative
include the full allowance for E, the corrections and payments.
This is a dichotomy, so it imposes no such lower bound on J
when the first inequality holds.

For even w, 2E−T=∏_{p|m}(1−v_p(m))≥0. For odd w≥77,927 take
s=min_{p|m}(1+v_p(m)). Pair each divisor omitting a prime attaining
this minimum with that divisor times the prime. Thus T≤sE and
s^77927≤T, giving T^77926≤E^77927. This proves (1).

The [fixed support and variable support bounds](DivisorBudget.md)
also improve. For the M defined there one now has, uniformly for
fixed r and ε>0,

    τ(m) ≪_{r,ε} M^(1+1/77926+ε).

First, if w<77,926 use the original decomposition. With B=O_r(L)
the separation threshold in DivisorBudget, at most
2^w(1+log₂ B)^w indices have g<B. This is O_r(M) since w is
absolutely bounded and L≤M. There are O_r(M) corrections by
the Ω(m) bound there. Among the remaining large indices there
are O_r(M) with R≠1 by separation. The R=1 case for positive
sign is impossible by abundance, and for negative sign (2)
excludes it apart from the absolute small-base and small-g
exceptions. Thus τ(m)≪_r M for w<77,926.

For w≥77,926, write h=m/rad(m). The squarefree count from the
original regrouping in DivisorBudget gives 2^w≪_{r,η} M^(1+η)
for any η>0, since the discarded u satisfies τ(u)≪_η B^η.
If kh<B, then τ(m)≤2^w τ(h)≪_{r,η} M^(1+2η), which suffices.
Otherwise, regroup using **only prime factors from h** until
b=ku≥B, taking u=1 if already k≥B. Thus c=m/u retains every
prime of m. The final multiplication increases τ(u) by at
most two, so τ(u)≪_η B^η. The number of even-support indices
of c is O_r(M) by separation and the correction bound, since
every layer has g≥B. Apply the same parity and pairing argument
to c with ω(c)=w, and multiply by τ(u). Taking η=ε/2 proves
the asserted bound. This extension inherits the logarithmic
forms input of DivisorBudget. Equation (1) is elementary.

## Verification scope

Run `python3 check_long_stem.py` with assertions enabled. The
[Lean file](LongStem.lean) checks the first-gap inequality, both
recurrences, the field collision and the final power comparison
([axioms](LongStem.log)). The layer reductions, the translation
to a finite search and the global theorem are written arguments.
The scripts use no Mersenne prime table or asymptotic conjecture.
