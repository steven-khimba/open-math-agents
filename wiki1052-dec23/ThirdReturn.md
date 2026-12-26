# Large binary returns three steps from 2

**Proposed conditional result.** The inputs are [Theorem A on truncated
counts](https://github.com/openai/math/blob/main/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L238-L265)
and the written geometric arguments linked below. Neither the external
proof nor the geometric deductions have been independently verified here.

Let n be unitary perfect, a=ν₂(n), P=2^a, X_v=v^ν_v(n) and
t_v=ν₂(X_v+1) for odd primes v dividing n. Logs are binary.
An arrow u→v means v divides X_u+1, with X₂=P.
For fixed C,ε>0 consider paths

    2 → q → y → r,     log X_q, log X_y ≤ Ca,     t_r ≥ εa

with q,y,r odd primes. Then for some δ(C,ε)>0 and all large a,

    Σ_{l prime dividing r+1, l ∤ 2(P+1)(X_q+1)} log l ≥ δa.         (1)

The exclusions refer to this path only. There is no bound on
the number of prime factors of the shifts.

## Reduction to an independent penultimate prime

Assume a sequence violating (1) with the sum o(a). Work with the
sequence field L of height O(a), small field k of height o(a) and
valuation v=lim ν₂/a as in [SaturatedPaths](SaturatedPaths.md).
Since t_r>1, the exponent at r is odd, t_r=ν₂(r+1), and
log r≥εa−1. Write X_q=q^b, X_y=y^d. If d tends to infinity,
apply (2) there with root y^d, next coordinate r and prime set {2}.
The scale log X_y is comparable with a, giving a contradiction.
Fix d on a subsequence. Now log y is comparable with a. Similarly
b cannot tend to infinity by using q^b,y^d,r with multiplier exponent
bound d. Fix b as well, so log q is comparable with a.

Adjoin P,q,y,r in order, exposing the shifts P+1,q^b+1,y^d+1
before the corresponding steps. As in the [starting prime argument](SaturatedPaths.md#the-starting-prime),
a transcendental step of valuation zero has transcendental residue
over the preceding residue field. In particular r, with residue −1,
is algebraic over k(P,q,y). All uses of small coefficients descend
to finitely many elements of k, including the coefficients of any
algebraic relations being used.

We claim y is transcendental over k(P,q). Otherwise consider two cases.

* If q is algebraic over k(P), the [curve argument](VojtaChildren.md#a-curve-over-the-small-field)
  applies simultaneously to q,y,r and the three integer quotients.
  Only the classification before the dyadic factorisation is needed.
  With P=λu^N, λ,u positive, they are polynomials in u over k
  with positive leading coefficients. In the real closure of the
  ordered field k the successive products P+1,q^b+1,y^d+1 are
  positive for u≥0, inductively making both factors positive there.
  Since v(u)>0, r has positive constant term as residue, impossible.
* Otherwise [the surface classification](ReturnSurface.md#algebraic-factors-of-qb1)
  gives y=F(q) with F in k[Q] and F(0)>0 by the same sign argument.
  Apply the Euler derivative argument on that same surface to r and
  (y^d+1)/r. Here the product is G(q)=F(q)^d+1 with G(0) nonzero.
  For clarity, the finite span and negligible denominator argument
  uses the boundary before adjoining q^b+1 and applies to either
  integer of height O(a) algebraic over k(P,q). In z=q^(1/N) the
  two finite Laurent expansions have lowest terms multiplying to
  G(0). Each term has negligible denominator, so these two have
  negligible height separately and exponent zero. All coefficients
  are algebraic over k by factoring G(z^N) and fixing the constant
  terms. For each nonzero term c z^j in L, its Nth power divided by
  q^j belongs to k by relative algebraic closure. Taking q-orders
  gives N dividing j since q is prime of log size comparable with a.
  Thus c belongs to k and r is a polynomial in q over k. The residue
  of q is transcendental over k, ruling out residue −1 for r.

## A distinct prime cannot be counted twice

Choose F₀ finitely generated inside k containing the small coefficients
needed above and for x=r+1 to be algebraic over F(y), F=F₀(P,q).
Use a transcendence basis of F₀ with zero and infinity boundaries,
then a finite pullback for F₀. All these heights and counts are o(a).
Adjoin P and q as above. This gives a smooth projective model X of F
with normal crossings boundary D including zeros and poles of P,q,
P+1,q^b+1. It is saturated, meaning h(K_X+D)=N¹(D)+o(a).
This follows from the [finite pullback and boundary rules](SaturatedPaths.md#finite-extensions-and-resolutions).

For **each** nonzero f in F resolve and expose f on X as well.
Saturation persists. Take the product with the y-line, with boundary
0,∞ and y^d+1=0 on the line. It is a generic sequence by independence.
The log canonical height increases by d h(y). The prime y is already
counted at q^b+1. The truncated count therefore increases by at most
log(y^d+1)+O(1), less log r if ν_r(f)≠0, since r divides y^d+1
and would already be counted on X. There are no moving bad primes
for this fixed model. The truncated inequality and log r≫a force
ν_r(f)=0 along the ultrafilter. Thus the moving r-adic valuation
is trivial on F and on elements algebraic over F by the minimal
polynomial. This argument works one f at a time.

## A logarithmic derivative

Return to the product with only 0,∞ on the y-line over (X,D).
It is saturated since y is already counted. Resolve a finite cover
with field F(y,x), resolving x as a map to the projective line too.
For the reduced inverse boundary D' the log determinant has effective
zero divisor R of height o(a) by saturation. Add the remaining
components E of the zeros and poles of x, reduced, with the union
resolved to normal crossings. The extra count is o(a) by the
assumed failure of (1), allowing O(1) for 2. Hence h(E)=o(a)
by the boundary rule.

For a local frame θ of the top logarithmic forms on X compare
the pullbacks of θ wedged with dlog y and with dlog x. Both are
regular logarithmic forms for D'+E, the first vanishing precisely
on R+E. Their ratio is g=y(∂x/∂y)/x with F fixed. Its pole divisor
is bounded by R+E, giving h(g)=o(a) by resolving the ratio and
pulling back this effective bound. Thus g belongs to k.

Extend constants to F(g), still with y transcendental. For the norm
of x from F(g,y,x) to F(g,y), the logarithmic derivative is m g
where m is the degree. Its value at y=0 is the integer order of
the norm there. Hence j=−m g is integral. Now x^m y^j has derivative
zero and is algebraic over F(g) by differentiating its monic minimal
polynomial. Since g is rational this is algebraic over F.

But x≡1 and y^d≡−1 modulo r. Therefore (x^m y^j)^(2d)−1 has
positive r-order. It is nonzero since x is even and y odd.
This contradicts triviality on algebraic elements and proves (1).

## Counting every prime beyond the second step

Let S be the odd prime divisors of P+1, T the other odd primes
of n and R the members of T with no incoming arrow from S.
Write T_R=Σ_R t_r. For each fixed ε>0 and sufficiently large a,

    max t_v ≥ εa    implies    log n ≥ 3a + T_R + δ' a             (2)

for some δ'>0. This removes the fixed number of selected primes
in [StrictReturn](StrictReturn.md) for the set R.

Indeed put c=Σ_S t_q, V=(∏_S X_q)/(P+1), A_U=∏_U(1+1/X_v),
W=∏_R((X_r+1)/2^t_r). Let Z be the odd part of ∏_T(X_v+1)
after division by ∏_R X_r. It is integral by the supplier identity.
The exact ledger is

    n = 2^(2a+1−c+T_R) (P+1) V Z W / (A_T A_R).

Both abundance factors are at most 2. Also c≤2|S|=O(a/log a)
by the seed order obstruction and |S|!≤P+1. Thus it suffices to
bound log W below by a positive multiple of a when log n≤5a,
the other case being immediate from T_R≤a+1.

Choose r with t_r≥εa. It lies in R by [ReturnSurface (2)](ReturnSurface.md)
and the seed bound. A supplier y must belong to T. If y belongs to R,
then r divides W, giving log W≥εa−1. Otherwise some q in S supplies
y and (1) applies with C=5. The odd part of r+1 divides W because
the exponent at r is odd. This proves (2).

Consequently if log n≤4a+o(a) and one return is ≥εa, a positive
fraction of a must come from T outside R, precisely the primes
at distance two. Each such return is uniformly o(a) by ReturnSurface,
so their number must grow. This leaves both diffuse returns and
larger n unresolved. No effective value of δ' follows here.

[Lean checks](ThirdReturn.lean) cover the additive ledger rearrangement,
residue identity and final inequality only. [Numerical controls](check_third_return.py)
test the product identity and residue computation.
