# A shared divisor excludes the entire square-root scale

Use natural logs. The main result here is **conditional on the
truncated inequality stated as [Theorem A, lines 239–249 of the
OpenAI manuscript](https://raw.githubusercontent.com/openai/math/main/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex)**.
Only fixed varieties over Q and rational points are needed.
We have checked the statement, not independently verified the
external proof. No uniformity in dimension or in the error
constant is required.

For every fixed odd prime r and unitary perfect n with
b=v_r(n) even tending to infinity, set a=v₂(n), N=b log r,
E=a log 2+N. Then

    (log n−2E)/√(N log b) → ∞.                                  (1)

In particular **no** fixed multiple in [TwoGeneration](TwoGeneration.md)
is sufficient to accommodate the even branch. There is no order
assumption, no restriction on the other exponents, and no
assumption on supplier sharing. This does not imply a linear gap.
The argument below also treats paths of arbitrary length.

## A two-coordinate lemma

For a nonzero rational x write ht(x)=log max(|num x|,den x)
in reduced form. Suppose ht(x),ht(y)=O(H), H→∞, the combined
log radical of the numerators and denominators is o(H), and
no nontrivial fixed monomial x^s y^t takes a fixed nonzero
rational value on an infinite subsequence. Then for positive x,y
with y≠1,

    log gcd(|num(x+1)|, |num(y−1)|) = o(H).                      (2)

Indeed on P¹ × P¹ use the reduced boundary given by 0,∞,−1
in x and 0,∞,1 in y. It has normal crossings and K+D has class
(1,1). Outside the exceptional set, Theorem A with ample class
(1,1) bounds ht(x)+ht(y) by the truncated count plus
ε(ht(x)+ht(y))+O_ε(1). The count is at most

    ht(x)+ht(y) − log gcd(|num(x+1)|,|num(y−1)|) + o(H)

since the union of the two shifted supports is counted once,
and the lcm of their numerators is the product divided by their
gcd. The coordinate supports cost o(H). Fix ε sufficiently
small along a putative failure. A subsequence must lie on
one fixed exceptional curve, since a finite set of points
cannot recur. Pass to its smooth projective normalisation,
omitting singular points. The infinite rational sequence gives
a geometrically integral component over Q.

On this curve use just the reduced zeros and poles of x,y.
Their truncated count is o(H) by pulling back the coordinate
divisors away from finitely many primes. An ample height is
comparable to ht(x)+ht(y), which is comparable to H along
the failure. If the log canonical degree were positive, the
curve inequality with an error smaller than this degree ratio
would contradict that count outside finitely many points.
Thus the genus is zero and there are exactly two geometric
boundary points, since some coordinate is nonconstant.
The degree-zero divisors supported there have rank one, so
some nontrivial monomial is constant, necessarily rational
by evaluation. This contradicts the hypothesis and proves (2).

## One collision, with arbitrary path coefficients

Let p be prime, X>1 divide p^D+1, and suppose

    C X=A p^h−B,       A,B,C≥1 integers,   B≤2AC.
    H=h log p,         V=log(4AC),         Z=D log p.

In the regime H→∞, log p=o(H), V=o(H), we have

    H²=o(Z V).                                                   (3)

Suppose instead ZV=O(H²). We have log X=H+o(H).
Write A/B=p^v u/w with gcd(u,w)=1 and p∤uw.
Put h′=h+v and H′=h′ log p=H+o(H). The rational
y=(u/w)p^h′ equals A p^h/B. The numerator of y−1
is divisible by X₀=X/gcd(X,B), whose log is H+o(H).
Thus p,u,w are units modulo X₀. Choose i nearest D/h′ and
j=D−i h′, so |j|≤h′/2. Then

    x=(u/w)^i p^(−j) ≡ −1 mod X₀,        y ≡ 1 mod X₀.

Indeed x=y^i p^(−D). Both heights are O(H) since
i=O(1+Z/H) and ht(u/w)=O(V). Their combined log radical is
O(V+log p)=o(H). Moreover

    H+o(H) ≤ ht(x)+log 2 ≤ i ht(u/w)+H′/2+log 2.

Thus i ht(u/w)≥H/2−o(H), in particular i→∞.
A fixed monomial x^s y^t with s≠0 has height at least
|is+t| ht(u/w) from the support away from p. With s=0,
t≠0 use ht(y)≥H−o(H). This verifies the nonconstant
monomial hypothesis without any small-field formalism.
Equation (2) now contradicts the common divisor X₀.
This proves (3). The loss from the possible common factors
of A,B,C is already included in X₀.

## Direct application at a fixed odd base

For an odd prime q=m r^h−1 dividing r^b+1 with h>0, r∤m,
put H=h log r. As b→∞, for every fixed 0<θ<1,

    Σ_{m≤b^θ} H = o(N),                                         (4)

summing distinct primes. For such m we have max H=o(√(N log b)):
otherwise V=log(4m)=O(log b)=o(H) contradicts (3) at
p=r,D=b,X=q,A=m,B=C=1. Discard half-orders d<b^(1−ε)
at cost o(N) and use (4) of [SelfProfile](SelfProfile.md)
with 2ε<1−θ. The remaining H are spaced by at least
(1−θ−2ε) log b, proving (4).

For (1), suppose along a subsequence Δ=log n−2E≤K√(N log b).
By [TwoStepCut](TwoStepCut.md) the binary height is o(E).
The exact accounting in SelfProfile then gives simple q dividing
r^b+1 with Σ H=N+o(N) and Σ log(m/2)=O_K(√(N log b)).
For r≡3 mod 4 this step is elementary. For r≡1 mod 4 use
the fixed-set payment estimate cited there. By (4) we may
keep only m>√b, retaining N+o(N). Write S=√(N log b).
On these remaining primes we have

    min (log m / H) / (S/N) → ∞.

Indeed otherwise log m=O(H S/N)=o(H), H≫S from log m>L/2
where L=log b, and N log(4m)=O(H S)=O(H²), contradicting
(3). Summation gives Σ log(m/2)≫S with a multiplier tending
to infinity. This contradicts the proposed bound.

## Consequence for general paths at a fixed base

In [PathSpacing](PathSpacing.md) fix any p, including 2.
In its notation the missing weight plus the extra input penalty
satisfies

    (N−Σ H+2Σ log C) / √(N log log N) → ∞.                      (5)

Indeed assume bounded above along a subsequence. Then Σ V
is O(√(N log log N)) by (3) of that note. Take
R=c√(N/log log N) with c>0 fixed arbitrarily small. Paths
with H≤RV contribute at most O(cN), with implicit constant
independent of c. On the others (3) here gives H=o(N/R),
V=o(N/R²)=o(log log N), uniformly for this c. As there,
first primes dividing the exponent cost o(N). With d the
first half-order, X divides p^d+1 by lifting. Reapply (3)
with D=d to get H=o(d log p/R), and d≥N^(1/3) eventually.
At fixed g=e/d, representatives of distinct A p^h/(B+C)
are spaced in H by at least (log N)/4. Each class has at
most exp(o(log log N))=(log N)^o(1) paths by the triple
count there. Their combined H is therefore bounded by

    (log N)^o(1) O((N/R) log(2N)+N²/(R² log N)) = o(N).

Together this contradicts Σ H≥N−o(N) for small enough c.
All paths here obey the disjointness and payment conventions
of PathSpacing. This argument imposes no depth bound.

## The divisor multiplier survives

For each fixed p we can retain the complete G factors in
[DivisorReturns](DivisorReturns.md) while multiplying both its
one-mark estimate (1) and direct estimate (4) by a factor
tending to infinity. Here are the details to make clear the
uniformity in the layers. Use its notation locally (including
binary logs), Z≥√N, η=φ(d)/d≫1/√log N, and D the local cost.

For its one-mark proof take R=c√(Z/log log Z) for any fixed
c>0. On T>R(2+D), apply (3) above to the shortened equation
WX=V p^h−E with X dividing p^(bd)+1. Thus T=o(Z/R),
2+D=o(Z/R²), uniformly because T→∞, p is fixed and
(2+D)/T→0. The number of triples for one rational value
is now (log Z)^o(1). Spacing of the representatives still
gives total exceptional T at most

    (log Z)^o(1) O((Z/R)(1+Z/(R log Z))) = o(ηZ).

The last step uses log N≤2 log Z. The zero-cost case at 2
remains negligible. The nonexceptional T are at most 3RD
when D≥1, forcing C_d ≫ η Z/R with an absolute constant.

For direct returns at odd p take R=c√(Z/(η log Z)).
On T>RD the same argument gives T=o(Z/R), D=o(Z/R²).
The spacing of T at least (log Z)/4 holds with no multiplicity
by the direct congruence in DivisorReturns, since D=o(log Z).
Therefore the total exceptional T is

    o(Z/R)+o(Z²/(R² log Z)) = o(ηZ).

This gives C_d ≫ η Z/R with an absolute constant, also for
the second unitary sum treated there. Summing and taking c
arbitrarily small proves the stated improvements. In particular
for r=3, the last accounting step of SelfProfile (6) yields

    Δ / (√(N log b) G(1/2,1/2; odd part of b)) → ∞.

This last deduction uses the elementary bound A=O(Δ) from
SelfProfile with A=a log 2, so the omitted weight on copies
of 3 outside the immediate simple returns is O(Δ).

[Finite checks](check_shifted_torus.py) exercise cancellation,
negative remainders and non-squarefree common divisors
([output](shifted_torus.log)). See [TwoRoundABC](TwoRoundABC.md)
for a weaker but independent estimate using only rational abc.
