# Prime binary forests when the only split power is 3^5

Let `n` be unitary perfect, put `a=v_2(n)`, and suppose that

* `a` is an odd prime;
* 3 is the only split prime; and
* `v_3(n)=5`.

The result of [ThreeLayers](ThreeLayers.md#the-minimum-exponent) gives
`a>=103`.  This note records a further consequence for unbounded prime
`a`.  It does not prove finiteness, but it makes the remaining pure
binary forest quantitatively expensive.

All logarithms below are binary.  Let

    C_a=(2^a+1)/3,

and let `Q` be the prime support of `C_a`.  Since no member of `Q` is
split, its whole power `X_q` is supplied by the binary row.  Write

    X_q+1 = 2^(t_q) 3^(h_q) H_q,       gcd(H_q,6)=1,
    E = sum_(q in Q) log H_q.

## Result

As `a` tends to infinity through hypothetical solutions of the stated
type,

    E >> (log a)^2/log log a.                                  (1)

Consequently

    product_(q in Q) H_q >=
        2^(c (log a)^2/log log a)
      = a^(c log a/log log a)                                  (2)

for an absolute `c>0` and all sufficiently large `a`.

There is also a useful structural alternative.  Put `L=log a`.
Either `E>L^2`, or at least

    (1-o(1)) L/log L - 4                                      (3)

binary-root components are completely pure: no row in such a component
pays 3, and every leaf is a distinct Mersenne prime `2^s-1` with `s`
prime.  Thus an attempt to avoid many pure branches has to put more than
`L^2` bits into the coprime odd outputs at the first forest layer.

The extra logarithm in (1), compared with the direct specialisation of
[PrimeReturn](PrimeReturn.md), comes from using the budget of exactly
four odd copies of 3 and then counting prime Mersenne indices rather
than arbitrary pairs of terminal exponents.

## 1. Only four root components can be contaminated

The binary row supplies exactly one copy of 3, because `a` is prime and
`a!=3`.  Taking the 3-adic valuation of the unitary-perfect identity
shows that all odd rows together therefore supply exactly four copies:

    sum_(r odd) v_3(X_r+1) = 4.                                (4)

Every prime other than 3 has a unique supplier.  Following whole odd
payments down from the binary roots consequently gives disjoint finite
rooted components: a child is strictly smaller than its parent.  Call a
component contaminated if one of its rows pays 3.  Each contaminated
component costs at least one unit in (4), so there are at most four.

Every other component is closed and pure.  At a leaf `X+1=2^s`.  If
`X=r^e`, then `e` cannot be even, since `r^e+1` is 2 modulo 8.  If odd
`e>1`, the odd quotient `(r^e+1)/(r+1)>1` cannot divide a power of two.
Thus `e=1`, `r=2^s-1` is prime, and hence `s` is prime.  Leaves in
different components are distinct.

## 2. A sharper count of binary roots

For `T>=3`, split `Q` according as `log H_q` is at most `T` or exceeds
it.  The latter set has size at most `E/T`.

There are at most four small-output roots in contaminated components.
For every remaining small-output root choose a child dividing `H_q`
and continue down through arbitrary whole children until reaching a
leaf.  Such a child exists.  Otherwise the clean root itself would be a
Mersenne prime `q=2^s-1`; but `q` has order `s` for 2, whereas every
`q|C_a` has order `2a`.  This would give the impossible equality
`s=2a` with `s` prime and `a>=3`.

The component is pure, so the eventual leaf is `2^s-1`; it is at most
the first child and hence at most `H_q`.  Therefore `s<=T+1`.  Distinct
root components give distinct leaves.  It follows that

    |Q| <= 4 + pi(T+1) + E/T,                                  (5)

where `pi` is the prime-counting function.  The elementary estimate
`pi(x)<<x/log x`, with

    T = sqrt(E log(E+2)),

gives, once `E` is large,

    |Q| << 1 + sqrt(E/log(E+2)).                                (6)

This is the point at which the exponent improves from the general
`E^(2/3)` terminal-pair count to essentially `E^(1/2)`.

## 3. Combining with the prime-index prefix bound

Use the prefix estimate (5) in
[PrimeReturn](PrimeReturn.md#a-lower-bound-for-the-number-of-rows),
with `d=a` and `U=a`.  Its proof applies here verbatim.  If `E<=L^2`,
and `m(a)` counts the exact-order rows with `log X_q<a`, it gives

    L <= 2 log L + (m(a)+2) log(1+c_0 L),

so

    |Q| >= m(a) >= (1-o(1)) L/log L.                            (7)

Combining (6) and (7) yields

    E >> (L/log L)^2 log(L/log L) >> L^2/log L,

which is (1).  If `E>L^2`, (1) is immediate.  In the former case (7)
and the four-component observation also give (3).

## What remains

The estimate does not bound `a`: a bounded number of contaminated
components may have enormous first-layer output, or many pure
components may support large branching trees.  The concrete remaining
target is therefore narrower.  One needs either an upper bound for the
total `E` available at the binary roots, or a cost for a pure component
strong enough that the `>>L/log L` components in (3) cannot fit inside
the global abundance and binary-valuation budgets.

No new finite computation is used here.  The only non-elementary input
is the Matveev prefix estimate already isolated in `PrimeReturn.md`.
