# Resultant certificates with many small extra factors

Use the cycle notation of [CycleResultant61](CycleResultant61.md).
Thus `k>=2`,

    D_1 | X_1,        D_1 | A_k X_k+B_k,
    A_i X_i+B_i=C_i D_(i+1)       for 1<=i<k,

where `A_i,B_i` are positive odd integers and `C_i` is positive
even. For `2<=j<=k`, write

    X_j=p_j^e_j,       D_j=p_j^h_j,
    U_j=X_j/D_j=p_j^(e_j-h_j).

All logarithms below are binary. The number `k` may vary and tend to
infinity.

## A one-core finite certificate

Choose one index `t` with `2<=t<=k`. Put

    S_t = sum_(2<=j<=k, j!=t) log U_j,

and define the coefficient budget

    R = sum_(i<k) log(A_i+B_i+C_i) + log max(A_k,B_k).          (1)

For arbitrary positive integers `a,b`, put

    Q=max(a,b).

Then the parity-resultant construction gives

    log D_1
      <= Q(S_t+R) + |b-a h_t/e_t| log X_t.                      (2)

This estimate is independent of the number of other marked vertices.

To prove it, use degrees `(a_j,b_j)=(1,1)` at every `j!=t` and
`(a_t,b_t)=(a,b)` at `t`. Before reaching `t`, the resultant degree
is one and each mark adds exactly

    log U_j + log(A_(j-1)+B_(j-1)+C_(j-1)).

At `t`, the previous coefficient norm is multiplied by `a`, the
Diophantine error contributes

    |b-a h_t/e_t| log X_t,

and

    log((A_(t-1)+B_(t-1))^a+C_(t-1)^a)
      <= a log(A_(t-1)+B_(t-1)+C_(t-1)).

After `t`, the resultant degree is `b`, so every remaining addition
is multiplied by `b`. The closing evaluation costs at most
`b log max(A_k,B_k)`. Both multipliers are at most `Q`, proving (2).
The final integer remains odd and divisible by `D_1`, exactly as in
CycleResultant61.

## One dominant extra factor is impossible

Consider a sequence with scale `H` tending to infinity. Assume

    log D_1 >= cH,
    log X_t <= MH,
    S_t+R=o(H)                                                     (3)

for fixed positive `c,M`. Pass to a subsequence on which
`h_t/e_t` tends to `rho`.

For every fixed pair `(a,b)`, divide (2) by `H` and let the sequence
tend to infinity. This gives

    c <= M |b-a rho|.                                             (4)

If `rho` is rational, choose an exact positive pair. If it is
irrational, use rational approximations with `|b-a rho|` tending to
zero. Both cases contradict (4).

Thus an arbitrary number of marked vertices cannot support the cycle
when one extra factor `U_t` is dominant and the **combined** log size
of every other extra factor and every coefficient is `o(H)`. No bound
on the individual exponent at the dominant mark is required.

If the dominant extra is `X_1/D_1`, assign degree one at every
`j>=2`. The certificate directly gives

    log D_1 <= sum_(j=2)^k log U_j+R.

Hence the same conclusion holds, with an even stronger linear cluster
bound, at the distinguished first vertex.

The positivity of the limiting share follows automatically in the
usual cycle application. If `R=o(H)` and `log D_1>=cH`, the row
equalities propagate a positive lower log height for every `D_j`.

## A quantitative cluster bound

Suppose instead that

    epsilon = limsup (S_t+R)/H

is finite, with log D_1≥cH, log X_t/H≤M+o(1) and M≥c>0.
Pass to a subsequence on which h_t/e_t→ρ. If epsilon≥c/2 the
bound below already holds. Otherwise log D_t≥log D_1−R by
the successive row equations, so ρ≥(c−epsilon)/M>c/(2M).
For Q=ceil(2M/c), Dirichlet approximation supplies integers
1≤a≤Q and 0≤b≤Q with |b−aρ|≤1/Q. Since ρ>1/Q we have b≥1.
Equation (2) yields

    c ≤ Q epsilon + M/Q ≤ (3M/c) epsilon + c/2.                 (5)

Hence

    epsilon ≥ c²/(6M).                                          (6)

Therefore a dominant extra factor forces a cluster of all the other
extras and coefficients having positive total log height. The cluster
may consist of arbitrarily many factors which are individually
`o(H)`, but their sum cannot be `o(H)`.

The coefficient term in (6) is genuine. Since every
`A_i+B_i+C_i>=4`, condition `R=o(H)` already implies `k=o(H)`.
Thus increasing the number of almost trivial marked vertices still
uses part of the required cluster budget.

## A bounded core among arbitrarily many marks

More generally, choose a fixed set `T` of core indices. Give arbitrary
fixed degrees to the indices in `T` and degree one to every index
outside `T`. Repeating the coefficient-norm induction shows that all
noncore contributions enter through

    sum_(j outside T) log U_j + R,                               (7)

multiplied by a constant depending only on the chosen core degrees.
If (7) is `o(H)`, the limiting certificate is precisely the finite
core inequality (2) of CycleResultant61. The number of noncore marks
does not appear.

Consequently:

* an empty core is impossible immediately;
* a one-share core is impossible by rational approximation;
* a two-share core can survive only if both limiting shares are
  irrational and badly approximable.

The last statement follows by the two-denominator argument in
CycleResultant61. If one share is rational, take it exactly and
approximate the other. If both are irrational and one is not badly
approximable, choose its exceptionally good approximation and use
Dirichlet on the other.

Thus the earlier requirement of at least two Diophantine shares is a
requirement on the number of **substantial** extras, rather than on the
raw number of marked vertices.

## Compression interpretation

The same conclusion can be read geometrically. A chain of noncore
rows with total

    sum log U_j + sum log(A_i+B_i+C_i) = o(H)

can be compressed into the neighbouring core equations. Parity is
preserved because every `A_i,B_i` is odd and every `C_i` is even. The
finite certificate above is stronger than performing the compression
explicitly, because it tracks the total small-factor cost and gives
the quantitative lower bound (6).

## Remaining cases

This extension does not handle a diffuse cycle in which the sum of
the individually small extras is a positive fraction of `H`. That
case satisfies (6) and may have no bounded core at all. It also does
not exclude a core of three or more independent irrational limiting
shares. A further argument would need either

1. simultaneous approximation strong enough to overcome the degree
   products for three or more shares, or
2. an arithmetic restriction showing that a positive-mass cluster of
   small extras creates external cost elsewhere in the unitary-perfect
   graph.

The present result nevertheless removes arbitrary strings of
negligible marked vertices from the cycle obstruction and shows that
one dominant extra can never be the sole source of macroscopic height.
