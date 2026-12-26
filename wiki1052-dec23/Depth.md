# Erdős 1052 · exact height conservation along successor walks

## Result

There is an exact height-conservation law for successor walks.  Applied to all
odd-row dyadic costs it shows that walk propagation does not lose height.  The
23 December proposal, however, deliberately uses only the dyadic costs of
**nonseed** rows.  For that vector the conservation law gives a corrected
identity: every possible fractional saving comes exactly from the Green
potential of the omitted seed-row costs.

Thus a bounded-depth argument has a precise target.  It must force substantial
weighted return to rows whose bases divide `2^a+1`, or force a large boundary
handoff which later returns there.  Depth or stochastic bookkeeping alone
does not provide this.  This isolates the quantity that a Mersenne-product,
`abc`, linear-forms, or large-prime argument must control.

## The exact row identity

Let `P` be the odd prime divisors of a unitary perfect number `n`.  Put

```text
e_p = v_p(n),                    X_p = p^e_p,
H_p = log_2 X_p,                 h_p = v_2(X_p+1),
a_pq = v_q(X_p+1),               epsilon_p = log_2(1+1/X_p),
W(p,q) = a_pq/e_q.
```

Taking base-two logarithms of the exact successor factorisation gives, for
every odd row `p`,

```text
h_p + sum_q W(p,q) H_q = H_p + epsilon_p.                 (1)
```

Let `Y=2^a+1`, where `a=v_2(n)`, and put

```text
b(q) = v_q(Y)/e_q.
```

The supplier identity says

```text
b(q) + sum_p W(p,q) = 1.                                  (2)
```

Also

```text
sum_q b(q) H_q = log_2 Y.                                  (3)
```

The matrix `W` has spectral radius below one.  Indeed (1) gives

```text
(W H)_p = H_p - h_p + epsilon_p
          <= H_p - log_2(3/2),
```

because `h_p>=1`, `X_p>=3`, and
`epsilon_p<=log_2(4/3)`.  Comparing with the positive vector `H` gives a
coordinatewise contraction after scaling by `max H_p`.

First define the two **all-row** Green potentials

```text
F_all = sum_(j>=0) W^j h,
G = sum_(j>=0) W^j epsilon.
```

Summing (1), or multiplying by `(I-W)^(-1)`, gives the exact pointwise
identity

```text
F_all = H + G.                                              (4)
```

Every entry of `G` is positive.  Consequently the all-row potential satisfies

```text
(F_all)_p > H_p                                             (5)
```

for every odd row.

Now split the dyadic-cost vector as

```text
s_p = h_p if p divides Y, and 0 otherwise,
x_p = h_p-s_p,
Z = sum_(j>=0) W^j s,
F_ns = sum_(j>=0) W^j x.
```

The vector `x` is the one used in [README.md](README.md).  Equation (4) gives
the corrected identity

```text
F_ns = H + G - Z.                                           (5a)
```

Therefore a local bound

```text
(F_ns)_p <= (1-eta)H_p+C
```

is equivalent to

```text
Z_p >= eta H_p + G_p-C.                                    (5b)
```

This estimate is not contradicted by conservation.  It requires a large
weighted return to seed-supported rows.  Any attempted proof of the local
saving must establish (5b), explicitly or implicitly.

## The global excess is known exactly

Apply the finite walk identity in [SeedWalk.lean](SeedWalk.lean) and let the
remainder tend to zero.  Equations (2)--(4) give

```text
b^T F_all = sum_p h_p = a+1,
b^T H = log_2(2^a+1),
b^T G = 1-log_2(1+2^(-a)).                                  (6)
```

For the seed and nonseed split, the same finite walk identity gives

```text
b^T Z = sum_(p divides Y) h_p,
b^T F_ns = a+1-sum_(p divides Y) h_p.                        (6a)
```

Thus all the apparent all-row loss reappears as the accumulated local
abundance corrections `epsilon_p`.  The nonseed saving is exactly the
propagated seed-row cost `Z`.  OortCloudd's concentration theorem says the
last sum in (6a) is `o(a)` along an unbounded sequence, in its explicit
quantified sense.  A pointwise estimate (5b) would instead force it to carry
a fixed proportion of the seed height, yielding the desired contradiction.

For reference, an absolute `eta>0` with

```text
b^T (I-W)^(-1) epsilon <= 1-eta                             (7)
```

would also give

```text
a <= -log_2(2^eta-1).
```

Conversely any uniform upper bound on `a` supplies such an `eta`.  Hence (7)
is an exact reformulation of the remaining exponent problem.  It is useful
for calibrating a global Mersenne-product gap, while (5b) is the relevant
form of the proposed nonseed walk approach.

## Whole successor trees and boundary handoff

The same conservation law has a useful finite form.  Take a finite rooted
tree of full odd prime powers.  A child `X_w` is a *whole* child of `X_v` when
its full power divides `X_v+1`.  Write

```text
X_v+1 = 2^h_v C_v product_(w child of v) X_w,
L = product_v C_v,
A = product_v (1+1/X_v).
```

Multiplication and cancellation of all nonroot powers gives

```text
sum_v h_v + log_2 L = log_2 X_root + log_2 A.               (8)
```

This explains both sides of the existing tree estimates.

* If `L=1`, a pure tree converts essentially all root height to binary cost.
  For a seed root, its own cost `h_root<=2`; all whole descendants are
  nonseed, because a target with positive seed input cannot also receive a
  whole odd-row payment.  Hence its nonseed cost is
  `log_2 X_root+log_2 A-h_root`, with no fixed fractional saving.  Mersenne
  leaves record where that binary cost ends.
* If `L>=X_root^(1-delta)`, the binary cost inside the tree is at most
  `delta log_2 X_root+1`.  The missing height has not disappeared.  It has
  been handed to boundary prime powers through `L`.
* Recursing at a boundary prime `q` with `v` supplied copies scales the next
  full-row identity by `v/e_q`.  Its initial height is then exactly
  `v log_2 q`, the logarithm already present in `L`.  Thus repeated partial
  payments preserve the same height accounting.

The large-boundary conclusion in [Coding.md](../uniform1052/Coding.md) is
therefore compatible with near-perfect global transport.  The boundary must
eventually be shown to return substantial weight to the seed-supported set in
order to prove (5b).  Reciprocal sparsity of roots with small `L` cannot by
itself control seed *logarithmic mass*: one very large seed divisor can have
tiny reciprocal weight and carry almost all of `log Y`.

## What bounded depth really gives

Bounded depth only truncates the geometric series.  For every `d`,

```text
sum_(j<d) W^j x
  = H + sum_(j<d) W^j epsilon - W^d H
      - sum_(j<d) W^j s.                                    (9)
```

The last two terms are respectively height transported across the depth-`d`
boundary and seed-row cost encountered before that boundary.  A proof from
bounded depth must show that their combination yields the saving in (5b),
including partial payments to repeated prime powers.  Counting paths without
these weighted terms leaves exactly the unresolved contribution.

There is a quantitative necessary condition.  Let `S` be the set of odd
bases dividing `Y` and define the weighted number of visits

```text
R_p = sum_(j>=0) sum_(q in S) (W^j)(p,q).
```

For `q in S` one has `h_q<=2`.  If `e_q` is even then
`q^e_q=1 mod 8` and `h_q=1`.  If `e_q` is odd, then
`h_q=v_2(q+1)`, while `q=7 mod 8` is impossible because the order of 2
modulo a seed divisor must be even.  Hence

```text
Z_p <= 2 R_p.                                                (9a)
```

Combining (5b) and (9a), any fixed fractional saving on a row of height
`H_p` requires

```text
R_p >= (eta H_p+G_p-C)/2.                                   (9b)
```

In particular, suppose the relevant walk graph is nilpotent of depth `d`, so
`W^d=0`.  Merely bounding the depth and the weighted number of seed returns by
a constant cannot yield the desired estimate on unbounded rows.  The total
weighted multiplicity of seed visits must grow linearly with row height.
This is a sharper obstruction than the existence of a bounded-length return:
one return of bounded weight is asymptotically negligible.

For a pure unary path ending in a Mersenne prime there are additional, useful
but insufficient restrictions.  Suppose

```text
p_i+1 = 2^s_i p_(i+1),       p_t=2^k-1,
D p_0 = 2^a+1.
```

Put `S_0=0`, `S_i=s_0+...+s_(i-1)` and
`R=sum_(i<t)2^S_i`.  Substitution yields

```text
p_0 = 2^(S_t)(2^k-1)-R,
2^k-1 divides 2^a+1+D R.                                    (10)
```

The binary digit lemma therefore gives

```text
k <= popcount(2^a+1+D R) <= 2+t popcount(D).                 (11)
```

For `p_t>3`, every `s_i` is odd.  Inductively `p_i=1 mod 3`; an even `s_i`
would make `p_i` a multiple of 3.  Also a Mersenne prime cannot itself be a
seed divisor unless it is 3: its exponent is an odd prime, so the order of 2
modulo it is odd and `2^a=-1` is impossible.

These observations constrain the terminal exponent `k`, but (8) shows the
intermediate dyadic costs `s_i` can still carry almost all the root height.
No bound on `k` alone yields the needed gap.

## Two successive gaps in a rational limiting Mersenne product

One unconditional restriction does apply when a limiting branch genuinely
reduces to an inverse Mersenne product.  Let

```text
2 <= k_1 < k_2 < ...,
P_m = product_(i<=m) (1-2^(-k_i))^(-1),
R = product_(i>=1) (1-2^(-k_i))^(-1).
```

If `R=A/B` is rational in lowest terms and `S_m=sum_(i<=m)k_i`, then, for
all sufficiently large `m`,

```text
k_(m+1) < S_m + 3 + log_2(BR).                              (12)
```

To prove this, write `P_m=2^S_m/Q_m`, where the odd integer
`Q_m=product_(i<=m)(2^k_i-1)` is below `2^S_m`.  Rational separation gives

```text
R-P_m >= 1/(B Q_m) > 1/(B 2^S_m).                          (13)
```

For `k=k_(m+1)>=3`, distinctness of the remaining integer exponents and
`-log(1-x)<=2x` on `[0,1/4]` give

```text
log(R/P_m) <= 2 sum_(j>=k)2^(-j) = 2^(2-k).
```

Consequently `R-P_m<=R 2^(3-k)` for large `k`.  Comparison with (13)
proves (12). The bounded additive allowance alone would still permit a
superincreasing sequence. An exact integer recurrence rules that out and
gives a stronger two-step restriction.

Set `d_m = A Q_m − B 2^S_m`. These are positive integers and the tail
bound just proved gives `d_m ≤ 8A 2^(S_m−k_(m+1))`. With `k=k_(m+1)`
and `l=k_(m+2)` one has

    d_(m+1) + d_m = 2^k d_m − B 2^S_m.

This positive integer is divisible by 2^min(k,S_m). If k ≥ S_m then
d_m ≤ 8A and d_(m+1) ≥ 2^S_m − 8A. Thus for large m the tail bound at
m+1 forces l ≤ k + log₂(16A). In particular k ≥ S_m cannot hold at
every sufficiently large step. Even if k < S_m, whenever
2k ≥ S_m + log₂(16A), one obtains d_m ≤ 2^(k−1), hence
d_(m+1) ≥ 2^(k−1) and l ≤ S_m + log₂(16A).

These bounds apply only to the exact infinite product above. The restriction
is necessary only. In particular,
prime exponents may satisfy (12), and the present successor arguments do not
force lacunarity.  A complete limiting-product proof would need an order or
congruence theorem that violates (12), or a stronger approximation result
incorporating the ancestor factors.

## Verification on the five known examples

The all-row identities were evaluated with exact rational `W,b,h` and
50-digit real logs.  The maximum error in `F_all-H-G` was below `1.6e-49`.

| n | odd vertices | `b^T F_all` | `b^T Z` | `b^T F_ns` | `b^T G` |
|---:|---:|---:|---:|---:|---:|
| 6 | 1 | 2 | 2 | 0 | 0.415037499278844 |
| 60 | 2 | 3 | 1 | 2 | 0.678071905112638 |
| 90 | 2 | 2 | 1 | 1 | 0.415037499278844 |
| 87360 | 4 | 7 | 2 | 5 | 0.977632186971545 |
| 146361946186458562560000 | 11 | 19 | 4 | 15 | 0.999994496565669 |

In each row, `b^T G` agrees with
`1-log_2(1+2^(-a))`.  The fifth known example is particularly instructive:
the excess potential is already within about `5.5e-6` of one.  A prospective
uniform gap must use the exact admissible arithmetic.  The integer columns
also verify (6a): the nonseed potential differs from the total binary budget
by exactly the sum of the costs at seed-supported bases.

## Revised research target

The next useful theorem should be one of the following.

1. A uniform seed-return estimate (5b) for the nonseed vector.
2. A theorem that a set carrying positive seed logarithmic mass cannot hand
   nearly all its height through large boundary products at every generation
   without later returning a fixed fraction to seed-supported rows.
3. An arithmetic exclusion of the near-equality cases in (8).  These are the
   cases in which successors consist almost entirely of whole children and
   large partial payments.  Effective `abc` can attack a fixed cut, while a
   linear-forms or shifted-prime result would need constants uniform in the
   growing number of boundary primes.

Pure Mersenne products are only the `L=1` endpoint of this picture.  The known
pure-forest gap handles them.  The genuinely open configuration is repeated
handoff through `L` with an unbounded collection of receivers.
