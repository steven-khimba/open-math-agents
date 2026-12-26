# A strict threefold bound for two concentrated binary shares

**Proposed conditional theorem for Erdős 1052.** Assume the truncated
Vojta input and written deductions of [RadicalForest](RadicalForest.md)
and [ParentExclusion](ParentExclusion.md), including the surface
arguments. These have not been independently checked. Logs are binary.

There exist η,δ>0 such that for every sufficiently large a=ν₂(n)
and unitary perfect n with two distinct odd primes x,z dividing n,

    t_x+t_z ≥ (1−η)a    implies    log rad(n) ≥ (3+δ)a,

where X_v=v^e_v is the full power in n and t_v=ν₂(X_v+1).
There is no bound on log n. The constants are ineffective. The
conclusion still permits larger radicals and says nothing about a
sequence with all individual binary shares tending to zero.

Suppose otherwise. Let a grow with η and δ tending to zero, take a
nonprincipal ultrafilter and use the small field K and rate notation
of [TerminalRadical](TerminalRadical.md). Thus P=2^a, R is the
limiting log radical divided by a, b_v and H_v are log base and
full power rates, c_v is the limiting binary share, s_v=b_v−c_v.
We have R≤3 and c_x+c_z=1. Both shares are positive by TerminalRadical.
Every other odd prime has c_v=0.

## How much weight can seeds send back to seeds?

Call a prime dividing P+1 a seed. For any seed q with b_q>0 and
fixed exponent e_q, the first copies of seed primes in X_q+1 have
combined rate at most 2b_q. This estimate includes small recipients.

If q is transcendental over K(P), use the independent product of the
P and q lines marked at zero, infinity and their respective shifts.
The q support is included in P+1. The log canonical rate is 1+H_q
and the entire available count is at most 1+H_q before overlaps
of the shifts. Thus the overlap has rate zero.

If q is algebraic over K(P), apply the [curve argument](VojtaChildren.md#a-curve-over-the-small-field)
to q and the integer (P+1)/q. Only the genus and polynomial
classification are used, before any restriction on the exponent of 2.
In a positive parameter u of height rate 1/m with negligible log
denominator, write

    P=c u^m,      q=F(u),       F(T) divides 1+cT^m in K[T].

Here c>0 in the ordered field K, d=deg F=m b_q>0 and F(0)≠0.
Let G be the monic gcd of 1+cT^m and F(T)^e_q+1. Work over a real
closure of K with a square root of −1 adjoined. Every root α of G
has α·conjugate(α)=ρ² for the same positive ρ=c^(−1/m). Since F(α)
is a root of unity and the coefficients of F are real, α is a root of

    T^d (F(T) F(ρ²/T) − 1).

This is a nonzero polynomial of degree 2d because F(0)≠0.
The first binomial is separable, hence deg G≤2d. The two cofactors
after removing G are coprime. A Bézout identity evaluated at u shows
that every common prime outside a set of log cost o(a) divides the
numerator of G(u). Indeed denominators of u and of the finitely
many coefficients have negligible log. Its height rate is at most
2d/m=2b_q, proving the estimate.

## Why the finite surplus inequalities are strict

Use the countable reverse ancestry V of x,z, stopping at 2, from
[RadicalForest](RadicalForest.md#constructing-only-the-incoming-graph).
All odd vertices have positive b and fixed exponent. Every incoming
copy is accounted for. The argument there for impossibility of
summable balance gives Σ_V H_v=∞ on the odd vertices since R≤3.
Also Σ_V b_v≤3 and the total rate of copies after the first on
odd edges is at most three.

In fact the nonseeds in V alone have infinite total full height.
Otherwise sum incoming payments to the seeds in V. The input from
2 is at most one. Nonseed sources contribute at most their summable
full heights. The first copies from seed sources contribute at most
twice the sum of seed base rates by the preceding estimate, and
the extra copies are summable. This would give finite total seed
height as well, a contradiction. All sums use nonnegative terms.

Consequently, for every fixed finite list I of distinct odd nonseeds,
choose a nonseed v in V outside I and different from x,z. Its
surplus is b_v>0. The ordinary surplus budget applied to I and v gives

    Σ_I s_u ≤ R−2−b_v < 1 = c_x+c_z.

No uniform lower bound on this extra b_v is needed. This is precisely
the strict finite-set hypothesis in [TwoTerminalCircuit](TwoTerminalCircuit.md#budgets-on-finite-sets).
The rest of that reduction uses the strict inequality only for
finite lists. Thus the two terminals have a common supplier y with
e=e_y≥3, b=b_y≥max(c_x,c_z)≥1/2, and all field and supplier
conclusions there apply.

## Strictness in both branches

Use the exceptional-case proof of [ParentExclusion](ParentExclusion.md)
with this strict finite-set hypothesis in place of R<2+c_x+c_z.

* If a seed q supplies y, then P,q,y are independent and
  R≥1+H_q+eb. In fact H_q>b. Equality would put the positive integer
  (X_q+1)/y in K, contradicting independence of q and y.
  Hence R>1+(e+1)b≥3.
* Otherwise take three suppliers as in that proof. With its parameter
  T independent of y, let C have degree D and T height rate λ.
  The earlier Dλ≥b is strict. Write C(T)=N/M in lowest terms with
  M>0. We have log M=o(a) and y divides N. If Dλ=b, the nonzero
  rational C(T)/y has height o(a) and belongs to K. This makes y
  algebraic over K(T), a contradiction. The polynomial bound
  L≥2D+2 and the count then give

      R ≥ 1+(L−2)λ+eb−b ≥ 1+2Dλ+eb−b > 1+(e+1)b ≥ 3.

Both contradict R≤3. The sequential contradiction yields fixed
positive η,δ as stated.

[Lean](StrictPair.lean) checks four numerical steps ([output](StrictPair.log)).
The separate [polynomial lemma](ParentExclusion.lean) was checked
using Mathlib. Neither check covers the full conditional argument.
