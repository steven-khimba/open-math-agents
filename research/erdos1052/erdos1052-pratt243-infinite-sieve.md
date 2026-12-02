# An infinite Pratt-weight sieve for the D=243 residual core

## Scope and assumptions

Assume the surviving local residual tuple really occurs in a unitary
perfect number:

* `3^5` is the sole repeated odd row;
* 61 and 31 are residual simple rows;
* every other odd row belongs to the binary simple forest, so every
  simple prime has one supplier and occurs to exponent one.

Put `N=2^a+1` and let `S` be the set of all simple odd row bases,
including 61, 31 and every vertex of the binary simple forest.  The
global unitary-perfect identity is exactly
\[
 N(3^5+1)\prod_{s\in S}(s+1)
 =2^{a+1}3^5\prod_{s\in S}s.                 \tag{1}
\]

For the completely additive Pratt weights supplied by the new Lean
lemma,
\[
 W_\ell(s)=[s=\ell]+W_\ell(s+1)
\]
at an odd prime `s`.  Applying `W_l` to (1) and cancelling every
`W_l(s+1)` gives the exact global identity
\[
 W_\ell(N)+W_\ell(244)
 =(a+1)[\ell=2]+5W_\ell(3)+[\ell\in S].       \tag{2}
\]

The Pratt chain of 244 is
\[
244=2^2\cdot61,\qquad61+1=2\cdot31,
\qquad31+1=2^5.
\]
Consequently (2) gives
\[
 W_2(N)=a+3,\qquad W_3(N)=5,                  \tag{3}
\]
and, for odd prime `l != 3`,
\[
 W_{31}(N)=W_{61}(N)=0,
\qquad W_\ell(N)\in\{0,1\}\quad
  (\ell\ne31,61).                             \tag{4}
\]
Equation (4) is precisely no-duplicate supply expressed solely on the
binary seed.  At 31 and 61 the occurrence in the residual chain uses
the available simple row, so the binary seed has weight zero.

## Infinite exponent progressions

If `d|a` and `a/d` is odd, equivalently
\[
a\equiv d\pmod {2d},                           \tag{5}
\]
then `2^d+1` divides `N`.  Complete additivity and nonnegativity imply
that every weight of `2^d+1` is at most the corresponding weight of
`N`.  Therefore a violation of (3) or (4) excludes the whole
progression (5), not merely the single exponent `d`.

Exact examples:

* `d=10`: `2^10+1=5^2*41`, so `W_5>=2`.  Hence
  `a = 10 (mod 20)` is impossible.
* `d=12`: `2^12+1=17*241` and `241+1=2*11^2`, so `W_11>=2`.
  Hence `a = 12 (mod 24)` is impossible.
* `d=14`: `2^14+1=5*29*113`.  The prime 5 occurs in the Pratt
  trees through 5 itself, through `29+1=2*3*5`, and through
  `113+1=2*3*19`, `19+1=4*5`.  Thus `W_5=3`, and
  `a = 14 (mod 28)` is impossible.
* `d=21`: `2^21+1=3^2*43*5419`.  Its 3-weight is 6: two direct
  copies, one through `43 -> 11 -> 3`, one through `5419 -> 5 -> 3`,
  and two through `5419 -> 271 -> 17 -> 3^2`.  Thus
  `a = 21 (mod 42)` is impossible.
* `d=30`: `2^30+1` contains the prime 61, so `W_61>=1`, contrary
  to `W_61(N)=0`.  Thus `a = 30 (mod 60)` is impossible.

The [PARI/GP replay](erdos1052-pratt243-infinite-sieve.gp) checks these
weights and uses proven primality checks for its factors. Run
`python3 erdos1052-pratt243-infinite-sieve-replay.py` to reject any PARI error.

## All odd multiples of 27

The 3-weight also excludes the entire progression
\(a\equiv27\pmod {54}\). Indeed,
\[
 2^{27}+1=3^4\cdot19\cdot87211,
 \qquad W_3(2^{27}+1)=8.
\]
To see the weight without factoring large numbers, `19+1=4*5` and
`5+1=2*3`, so `W_3(19)=1`. Also `87211+1=4*21803` and
`21803+1=4*3*23*79`; the primes 23 and 79 have 3-weight one, so
`W_3(87211)=3`. The replay checks every factor and primality needed.

If `a` is an odd multiple of 27, `2^27+1` divides `2^a+1`, giving
`W_3(2^a+1)>=8`, contrary to the required value five. Thus any odd
surviving exponent has `v3(a)<=2`. This one progression includes the
previously noted classes `a=81,243,405 mod 486`.

## Limitation

This is a genuine infinite sieve, not a bound for `a`.  The identities
still permit hypothetical arbitrarily long unary Pratt chains with
3-weight zero and no repeated odd node.  The Lean domination bound
only gives
\[
2^a+1=N\le2^{W_2(N)}=2^{a+3},
\]
which has constant factor-eight slack.  A quantitative theorem forcing
3-weight or a duplicate odd Pratt node along every sufficiently large
admissible seed would be needed to make the sieve cofinite or to bound
`a`.
