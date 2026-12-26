# A return through a prime divisor of a shifted power

**Proposed conditional theorem.** Assume the rational-point case of
[OpenAI, Theorem A](https://github.com/openai/math/blob/main/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L238-L249),
the truncated Vojta inequality. The external proof has not been rebuilt
here. This argument uses the full geometric input. Use binary logs.

Let P=p^a with p prime and a tending to infinity. Write H=log P.
Fix B≥1 and ε>0. Let q be any prime divisor of P+1, let b≥1
be an integer with b log q≤BH, and let y be a positive integer
dividing (q^b+1)^B, taking B integral. Put T=ν_p(y+1) log p.

For some δ=δ(B,ε)>0 and all sufficiently large a,

    T≥εH   implies   T ≤ min(log q, log y) − δH.                    (1)

The first bound uses just one copy of q even if b is large. It
permits arbitrary other suppliers at q. The bound is uniform over
the two primes and the factorisation of the two shifts. For exponents
b tending to infinity there are no such large returns in this range.

## Application to unitary perfect numbers

Write a=ν₂(n) and X_q=q^ν_q(n). Call a prime divisor q of 2^a+1
a seed. If an odd prime r divides X_q+1 and log X_q≤Ba, then
t_r=ν₂(X_r+1) satisfies

    t_r≥εa   implies   t_r ≤ min(log q, log r) − δa.                (2)

Indeed an even exponent at r gives t_r=1, and an odd exponent
gives t_r=ν₂(r+1), so take y=r in (1). The number of other suppliers
to r is immaterial.

For fixed K,B there is a uniform γ>0 such that any set of at most
K distinct odd r assignable to seeds as above satisfies

    ∑ t_r ≤ (1−γ)a                                                 (3)

for large a, provided each seed of exponent >1 is used at most once.
A seed of exponent one may be used arbitrarily often.

To prove this suppose the sum divided by a tends to 1, the largest
possible limit by ∑ t_r=a+1. Pass to limits for all K entries,
padding with zeros and fixing which assigned seeds coincide.
Discard entries of limiting share zero. The remaining entries are
nonempty and each exceeds εa for some common ε>0. For a repeated
seed charge its one entry to log q using (2). For a simple seed the
product of the assigned r divides q+1. Hence the total charge there
is at most log(q+1) minus δa per entry. Summing over the distinct
seeds gives at most log(2^a+1)+K−δa, a contradiction.

Thus if a bounded number of primes pay all but o(a) bits to 2, and
each has a seed supplier of log full power O(a), then any such
assignment of the positive limiting shares must reuse a seed of
exponent at least two. This leaves shared suppliers, many small
returns, longer paths and much larger full powers unresolved.

## Sequence reduction

Suppose (1) fails along a sequence, with the shortfall divided by
H tending to zero or negative. Use [SaturatedPaths](SaturatedPaths.md)
and [VojtaTwoSteps](VojtaTwoSteps.md) for the generic-sequence
convention, saturation, and local height details. In the field of
rational sequences of height O(H) along a nonprincipal ultrafilter
write k for the field of height o(H). On nonzero elements put

    v(f)=lim ν_p(f)/a,     ρ(f)=lim log |f|/H.

Then v is a valuation trivial on k and v(P)=1. Let c=v(y+1)≥ε.
If b tends to infinity, log q=o(H) and log(q^b) is comparable
with H by the size of y. Apply [SaturatedPaths (2)](SaturatedPaths.md)
at q^b with S={p} and first child y. Its hypothesis p≠q holds,
and log p=o(H). This would give c=0. Thus b may be taken fixed
and ρ(q)>0. Apply SaturatedPaths from P to q and then y. Both
q and y have valuation zero, the latter by c>0. A transcendental
step has transcendental residue over its preceding residue field
at this place. Consequently y is algebraic over k(P,q).

For clarity, these assertions with k as coefficients use only
finitely many coefficients at a time. Include a transcendence
basis s of the small coefficient field over the rationals, with
other required coefficients in its finite extension. These cost
o(H). The p-adic centre initially has P=0 with the s coordinates
generic, since v is trivial on k. The extension, boundary and
product arguments of SaturatedPaths apply with this base. Every
fixed finitely generated field used here has a generic sequence
of points, and Vojta is applied separately on each fixed model.

## If q is algebraic over k(P)

In this case both q and y are algebraic over k(P). Apply the
[curve argument](VojtaChildren.md#a-curve-over-the-small-field)
to the joint finite extension k(P,q,y). Its degree argument uses
only log rad P=o(H). Thus the field is k(t), P=λt^m with λ in
k*, m≥1 fixed. Choose t positive so λ>0. Evaluation at t of a
degree j nonzero polynomial over k has rate j/m and denominator
of log o(H) because P is integral. Coprime polynomials have
evaluated gcd of log o(H) by Bézout. As a result integrality
forces q=F(t), y=G(t) for polynomials over k, by clearing each
reduced rational function's denominator. The same applies to the
two integral quotients in the divisibilities, so

    F(T) | 1+λT^m,           G(T) | (1+F(T)^b)^B.

Over the ordered field k the leading coefficients are positive by
evaluation at t. The first polynomial F has no nonnegative real
root in a real closure, hence F is positive on that half-line.
The same reasoning applies to G. In particular G(0)>0. Since
v(t)=1/m, we obtain v(y+1)=0, impossible. This argument needs
neither irreducibility of the binomial nor a dyadic exponent a.

## If q is transcendental over k(P)

Now q has transcendental residue over k. Put D=P∂/∂P fixing q
and k, extended to the finite algebraic extension containing y,
and set A=Dy/y. We have

    v(A)=c,     c is rational.                                      (4)

Indeed the extension is finite over k(q)(P) and v restricts to
the P-adic order there. After completion and extending constants
to an algebraic closure, use the characteristic-zero Puiseux
expansion in P at the chosen place. The first term of y+1 has
positive rational exponent c, so applying D multiplies its leading
coefficient by c. Division by y preserves the order. Equivalently
one can use a uniformiser in the finite extension of the complete
discretely valued field.

The important height and denominator estimates are

    log den(q A)=o(H),      log⁺ |A|=o(H).                          (5)

Here den refers to reduced positive denominators of the actual
rational sequence. We justify both estimates place by place.

### The two logarithmic forms

Take the product of projective lines for s,P,q over the rationals
with boundary 0,∞ on every coordinate, P=−1 and q^b+1=0.
Its log canonical height is h(P)+b h(q)+o(H), with h the ordinary
logarithmic height. The truncated count is at most that value
plus o(H) since q divides P+1. Thus the product is saturated.
In particular the sum of log primes lost to repetitions or overlap
in (P+1)(q^b+1) is o(H), even counting all excess multiplicities,
by comparing the log of this product with the count. The primes
in s or P cost o(H) in the count.

Resolve the field extension and all divisors, first using the
reduced inverse image of the boundary. The log discrepancy R
has height o(H) by [saturation under pullback](SaturatedPaths.md).
Add the remaining zero and pole components E of y. Their height
is o(H) too, since all its prime support was covered by q^b+1
and the enlarged count increases by o(H). The two divisors are
effective. Thus their local heights, with summable lower bounds
subtracted, cost o(H) in total over all places.

Write Ω for the wedge of dlog s. The two forms

    ω = Ω ∧ dlog P ∧ dlog q,      ω' = Ω ∧ dlog y ∧ dlog q

have ratio ω'/ω=A. Both remain log sections after dividing by
q^b+1, since

    dlog q/(q^b+1) = dlog q − (1/b) dlog(q^b+1).

They also remain log sections after multiplying by q^b/(q^b+1),
since q^b dlog q/(q^b+1)=(1/b)dlog(q^b+1). On the original product the zero divisor of
ω/(q^b+1) in the log canonical bundle is P=−1 plus b copies of
q=∞. For q^b ω/(q^b+1) the latter is replaced by b copies of
q=0. On the resolution add R+E to the pullback of each indicated
zero divisor. These equalities follow directly by taking the
determinant of the logarithmic pullback.

At infinity use the second normalisation for the denominator
section. Its local zero height is o(H) since P,q are positive
integers and q≥2. The ratio bound for sections gives the second
assertion of (5). At finite places use the first normalisation.
Integrality of q eliminates q=∞, giving

    log⁺ |A|_l ≤ ν_l(P+1) log l + λ_{R+E,l} + O_l(1),             (6)

with summable errors. We still have to remove P+1 outside q.

### Removing the other primes of P+1

At a good prime l≠q dividing P+1 suppose ν_l(P+1)=1, and no
other base boundary component is met. Exclude also contacts
with R+E. The discarded primes have total P+1 weight o(H) by
the repetition and overlap estimate, the small cost of s, and
the local bounds for R+E. Fixed bad primes are absorbed using
the same repetition estimate.

At a remaining l the pullback of P=−1 has total local multiplicity
one. Hence exactly one resolved boundary component is met, with
contact one. The function y is a unit at this prime since
l does not divide q^b+1. As its divisor is supported on the
boundary, its order on this sole component must be zero. Thus
dlog y is regular at the reduction point, and the same holds
for dlog q and dlog s. Also q^b+1 is a unit. The ordinary regular
top form ω'/(q^b+1) therefore vanishes at least once as a log
section there, cancelling the single zero of ω/(q^b+1).
This argument uses a smooth model with all the indicated divisors
and maps spread out away from a fixed finite set. Consequently
A is l-integral there. The earlier repetition bound gives
(ν_q(P+1)−1)log q=o(H), hence ν_q(P+1)=1 eventually since ρ(q)>0.
At q itself (6) costs at most one copy
of log q plus o(H). Multiplying by q removes it. This proves (5).

### Strictness

Set u=ρ(q). Equations (4) and (5) imply c≤u by applying the
product formula to qA. Indeed its denominator has negligible
height, its numerator has log at most (u+o(1))H and its p part
has log (c+o(1))H.

If c=u, removing that p part leaves height o(H). Hence qA is a
small scalar times p^j with j/a tending to c. Write c=m/n>0
in lowest terms. Then (qA)^n/P^m belongs to k*, since
|nj−ma| log p=o(H). Thus A is a nonzero constant over the
algebraic closure of k(q) times a positive rational power of P.
This cannot equal Dy/y. At any place over P=∞ the Puiseux
expansion of a nonzero algebraic function has a leading power
and its logarithmic derivative under D has no pole.

We also have c≤ρ(y) from y+1. In case of equality the identical
p-part removal gives (y+1)^n/P^m in k*, so A=c(y+1)/y.
But gcd(y,q)=1 and gcd(y,y+1)=1. Thus the denominator of qA
has log at least log y−O(1), contradicting (5). This proves
strict inequality at both endpoints. A sequence violating uniform
strictness would give equality or worse in one of these limits,
proving (1).

## Arbitrarily many seed primes of controlled order

There is a version of (3) without a bound on the number of selected
returns. For each seed q let d_q be the least positive d with
q dividing 2^d+1. Thus d_q is half the order of 2 and a/d_q
is odd. Fix C≥1 and an integer K≥1. Allow any subset of seeds with

    d_q ≤ C log q,           log X_q ≤ C d_q.

From each such q select at most K different odd primes dividing
X_q+1 if ν_q(n)=1, and at most one otherwise. Let S be the union
of the selections. Then for some σ=σ(C,K)>0 and all large a,

    ∑_{r in S} t_r ≤ (1−σ)a.                                       (7)

In particular this controls the largest return per eligible seed
even if their number grows. When a seed has very high order compared
with its log this conclusion need not apply.

Assign a multiply selected prime to one of its selectors. Use (1)
with P=2^d_q and B=ceil(C), irrespective of the size of a/d_q.
Set ε=1/(4CK). The elementary bounds log q≤d_q+1 and d_q≥1
give log q/2≤d_q≤C log q. At each sufficiently large q there are
two possibilities.

* If all assigned returns are smaller than εd_q, their sum is
  at most (log q)/4.
* Otherwise one has the saving δd_q in (2) with d_q replacing a.
  At a repeated q it is the only assigned prime. At a simple q
  sum t_r≤log r+1 on the other assignments and use the product
  bound q+1. The total is at most log q+K+1−δd_q.

Taking σ₀=min(1/2,δ/4) makes the total at most (1−σ₀)log q
for every sufficiently large eligible q. The finitely many smaller
ones cost O_{C,K}(1) in total, since log X_q≤C d_q. Sum over q
using ∑ log q≤log(2^a+1) and take σ=σ₀/2.

## Verification scope

[Six Lean checks](ReturnDerivative.lean) cover the normalisation,
height bookkeeping and summation implications. [Axiom output](ReturnDerivative.log).
The [finite checks](check_return_derivative.py) check the order and
assignment identities on the five standard examples, the rational
differential identity and the denominator lower bound after removing
a rational scalar. They include 41 assignments, 3,192 denominator
comparisons and 644 simple contacts away from q ([results](return_derivative.log)).
The contacts test coprimality only. These tests give no numerical
δ or γ. The generic-sequence geometry, local argument and asymptotic
conclusions are written proofs for review.

    python3 check_return_derivative.py
