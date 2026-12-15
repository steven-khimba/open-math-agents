# Seed mass versus the odd part of the binary exponent

This is a conditional restriction on a unitary perfect number, not a proof of
the uniform bound. It combines the seed-order estimate in
`erdos1052-seed-order-group-effective-bound.md` with the finite-product gap in
`erdos1052-prime-product-gap-carrier-new.md`. No claim of priority is made.

Let `n = 2^a product(p^e_p)` be unitary perfect, with `a >= 1`, and write
`a = 2^u m`, with `m` odd. Let `t` count the odd prime bases of `n` which do
not divide `2^a+1`. Set

\[
 \delta=\Delta(t)=\frac1{2(8\max(1,t))^{2^t}}.
\]

If `a > log_2(4/delta)`, then

\[
 2^u < \frac8\delta
     \bigl(1+(u+1)\log 2+\log m\bigr)(1+\log m).       \tag{1}
\]

In particular, for fixed `t`, along any sequence of such numbers with
`u -> infinity`, there is a positive constant `c_t` such that eventually

\[
 \log m \ge c_t 2^{u/2}.                              \tag{2}
\]

Consequently, a fixed exterior width and a sufficiently large dyadic valuation
of `a` force its odd part to be very large. This does **not** bound `u` or
`a` without an additional restriction on `m` or `t`.

A substantially stronger asymptotic conclusion follows from the previously
established seed estimate in `erdos1052-seed-and-mersenne.md`. Writing
`w=omega(m)`, that estimate states, with an absolute implied constant,

\[
 S\ll \frac{\log(2+w)\,\log(2^{u+1}(2+w))}{2^u}.     \tag{2a}
\]

Combining it with `S>delta/16` gives, for fixed `t` and `u -> infinity`,

\[
 \log(2+w)\gg_t 2^{u/2},\qquad
 \log\log m\gg_t 2^{u/2}.                              \tag{2b}
\]

For the first assertion set `x=log(2+w)` and `k=2^u`; the two estimates
imply `k <<_t x(x+log(2k))`. Since `log(2k)=o(sqrt(k))`, the inequality
forces `x >>_t sqrt(k)`. For the second, `m >= 3^w`, and therefore
`log log m >= log w + log log 3` once `w>0`. Thus this strengthening uses
the prime-divisor estimate (2a), including its Chebyshev and Euler-product
input, in addition to the elementary argument below. Its implied constants
depend on `t` through the very small `delta` and are not made explicit here.

There is a corresponding transfer-multiplicity consequence. Let `D` be
the binary group's odd transfer as in
`erdos1052-exterior-divisor-layer-bound-new.md`, and put `J=Omega(D)`.
That note proves `tau(m)<=t+J+1`; on the other hand `tau(m)>=2^w`.
Therefore, along any sequence with fixed `t` and `u -> infinity`,

\[
 \log\log(J+t+1)\gg_t 2^{u/2}.                          \tag{2c}
\]

Indeed `J+t+1>=2^w`, so
`log log(J+t+1)>=log w+log log 2` once `w>0`, and (2b) implies the claim. In
particular, the repeated-target transfer multiplicity must grow at least
doubly exponentially in a positive constant times `2^(u/2)`. This is a
necessary condition, not an upper bound or a contradiction: the exact
transfer equations currently allow `J` to grow.

## Proof

For each seed prime `p | 2^a+1`, its order group has parameter
`h=2^u d` for some `d | m`. As shown in the seed-order note, its group has
reciprocal sum at most `(1+log(h+1))/(2h)`. Hence, with `S` the sum of
`1/p` over all seed primes,

\[
 S\le \frac1{2^{u+1}}\sum_{d\mid m}
       \frac{1+\log(2^u d+1)}d
 \le \frac{(1+(u+1)\log2+\log m)(1+\log m)}{2^{u+1}}. \tag{3}
\]

For the second inequality use `2^u d+1 <= 2^(u+1)m` and
`sum_{d|m} 1/d <= sum_{d=1}^m 1/d <= 1+log m`.

The product of the exterior odd-row abundance factors is strictly less than
2, since it is a subproduct of the full odd abundance
`2/(1+2^(-a)) < 2`. The finite-product gap gives an upper bound `2-delta`
for that exterior product, including the empty-product case. The logarithm
of the seed product is at most `S`. If `S <= delta/16`, then

\[
 \prod_{p\text{ odd}}(1+p^{-e_p})
 \le (2-\delta)e^{\delta/16}\le 2-\delta/2.
\]

But its exact deficit from 2 is `2/(2^a+1)`, which is less than `delta/2`
when `a > log_2(4/delta)`. Therefore `S > delta/16`, and (3) gives (1).

For (2), put `R=1+log m`. The right-hand product in (1) is at most
`R(R+u+1)`. With fixed `t`, inequality (1) forces `R>u+1` for all
sufficiently large `u`, because otherwise its right side grows only
quadratically in `u`. Then `R(R+u+1)<2R^2`, so (1) yields
`R > sqrt(delta/16) 2^(u/2)`. Absorbing the additive 1 into the constant
establishes (2).

The bounds are deliberately elementary and have very poor dependence on `t`.
In particular, no estimate on `t` follows unless the growth of `m` relative
to `u` is independently controlled.
