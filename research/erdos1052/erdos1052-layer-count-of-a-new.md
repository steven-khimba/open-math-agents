# Layers of `2^a + 1` constrain the odd part of `a`

The cyclotomic layers of the binary seed are indexed by the divisors of the
odd part of `a`.  Each layer needs its own support prime, which gives a
width lower bound in terms of `a` itself, and the reciprocal product
identity gives an exact inequality relating `v2(a)` to the abundancy of
`oddpart(a)`.  Both are proved below.  Neither bounds `a`: the first is
trivial against `width <= a+1`, and the second has a solution for every odd
part.  What they do show is exactly where `a`'s own arithmetic enters, and
that `v2(a)` -- not `oddpart(a)` -- is the unconstrained factor.

Throughout `n` is unitary perfect, `a = v2(n) = padicValNat 2 n >= 1`,
`n = 2^a * m` with `m` odd, and `prod (1 + 1/q_i) = T_a = 2 - 2/(2^a+1)`
over the odd prime-power components `q_i`.

## The layer decomposition

Write `a = 2^s M` with `M` odd and `s = v2(a)`.  The standard factorisation
of `x^u + 1` at `x = 2` gives

\[
  2^a + 1 = \prod_{d \mid 2a,\ d \nmid a} \Phi_d(2). \tag{1}
\]

**Lemma 1 (count).**  The index set in (1) is
`{2^(s+1) * c : c | M}`, so it has exactly `tau(M)` elements.
*Proof.*  `d | 2a` with `d ∤ a` means `v2(d) = s+1` exactly, so
`d = 2^(s+1) c` with `c | M`; conversely every such `d` divides `2a` and not
`a`.  There are `tau(M)` choices of `c`.  Verified for `a <= 200`
together with (1).  Kernel-checked as the divisor-count form
`(Nat.divisors (2*a) \ Nat.divisors a).card = (Nat.divisors M).card` in
`experiments/lean/Erdos1052LayerCount.lean` (standard axioms only).

**Lemma 2 (primitive primes).**  For every index `d` of (1) the layer
`Phi_d(2)` has a prime divisor `r` with `ord_r(2) = d`, except for
`d = 6`, where `Phi_6(2) = 3` and `ord_3(2) = 2`.
*Proof.*  Bang-Zsigmondy for `2^d - 1`; the only exceptions for base 2 are
`d = 1` (`Phi_1(2) = 1`, not an index here) and `d = 6`.
Verified for `a <= 200`: the only deficient layer is `(d, Phi_d(2)) = (6, 3)`.

Since every odd prime divisor of `2^a + 1` is a seed prime and hence a base
of a component of `n`, and distinct `d` give distinct `r`:

**Theorem 1 (width lower bound).**
\[
  k := \#\{i\} \;\ge\; \tau(M) - [\,6 \text{ is an index}\,]
  \qquad\text{where } 2^a+1 = \prod_{d} \Phi_d(2).
\]
Here `6` is an index exactly when `3 | a` and `a` is odd.  Combined with the
standard `k <= a+1` this is trivial (`tau(M) <= M + 1 <= a + 1`), so Theorem 1
gives no bound by itself; its content is that the width is controlled by
`a`'s divisor structure, not by `n`.

## Layer primes have exact dyadic cost one

**Lemma 3.**  If `r` is a primitive prime of index `d = 2^(s+1) c`, then
`d | r - 1`, so `2^(s+1) | r - 1`.

**Theorem 2 (cost and terminal exclusion).**  If `a` is even (`s >= 1`),
every layer prime satisfies `r = 1 mod 4`, hence:

* its component has dyadic cost exactly one:
  `v2(r^e + 1) = 1` for every `e >= 1` (for even `e` since `r^e = 1 mod 8`;
  for odd `e` since `r + 1 = 2 mod 4`);
* `r` is not a Mersenne terminal (a terminal has `r + 1` a power of two,
  so `r = 3 mod 4` for `r >= 7`).

So for even `a` at least `tau(M)` distinct support primes have cost one and
nonempty odd successor.

## The reciprocal constraint

For distinct layer primes `r_d` the components are distinct bases, so

\[
  \sum_{c \mid M} \frac{1}{2^{s+1} c + 1}
  \;\le\; \sum_{d} \frac{1}{r_d}
  \;\le\; \sum_i \frac{1}{q_i} \;<\; 1, \tag{2}
\]

because `prod (1 + 1/q_i) = T_a < 2` implies `sum 1/q_i < 1` (the
elementary inequality `sum x_i <= prod (1+x_i) - 1`).

**Theorem 3.**  `v2(a) >= s_min(M)`, where `s_min(M)` is the least `s`
with (2).  For every `M` some `s` works, so Theorem 3 never contradicts
existence; it says that an `a` with an abundant odd part must have a large
power of two in it.

Computed (exact fractions): the first `M` that forces `s >= 1` (i.e. `a`
even) is the primorial
`M = 3*5*7*11*13*17*19*23 = 111546435`, where the left side of (2) is
`1.037...` at `s = 0`; all smaller primorials stay below one (the one-step
smaller primorial is `4849845` with `0.985...`).  At `s = 1` this `M` gives
`0.562...`, far below one, so much larger `M` would be needed to force `s >= 2`.
The known solutions have `(a, s, M) = (1,0,1), (2,1,1), (6,1,3), (18,1,9)`
with left side `1/3, 1/5, 0.277, 0.304`.

## Scope: what this does and does not give

- Proved: Theorem 1 (width from `tau(oddpart a)`), Theorem 2 (cost-one,
  non-terminal layer primes for even `a`), Theorem 3 (the exact inequality
  (2) and hence a lower bound on `v2(a)` in terms of `oddpart(a)`).
- Not proved, and not implied: any bound on `a`.  The layers depend only on
  `M = oddpart(a)`; as `s` grows the constraint (2) only becomes weaker,
  so no value of `M` excludes large `a`.  What remains is exactly a bound
  on `v2(a)` -- the factor the layer structure cannot see.
- The layer analysis at `a = Q l^j` (a prime-power odd part) in
  `erdos1052-exact-prime-power-layers.md` is the special case `M = l^j`
  of Lemma 1, so the general count is a natural extension rather than a
  new mechanism.
