# Binary-seed phases of a self-coprime reciprocal sink

The self-coprime reciprocal construction leaves its external input columns
unfilled. This note asks a narrower ancestry question: can the binary row
`2^a` directly supply either displayed repeated base, or both at once?

There is an exact order criterion. A natural Dirichlet subfamily makes the
two phases incompatible, but incompatibility is not universal: the explicit
pair `p=3`, `r=281` is a capacity-valid self-coprime reciprocal sink whose two
bases are simultaneously seeded in infinitely many binary phases.

This remains a partial ledger. Most successor factors and most of both
repeated columns are not closed.

## The simultaneous-seed criterion

Let `q` be an odd prime. The congruence

\[
 2^a\equiv-1\pmod q                                  \tag{1}
\]

has a solution exactly when

\[
 \operatorname{ord}_q(2)=2b_q                       \tag{2}
\]

is even. In that case its positive solutions are precisely

\[
 a=b_q u,\qquad u\text{ odd}.                       \tag{3}
\]

Indeed, `2^b_q` is the unique element of order two modulo `q`, and (3)
is the complete `-1` coset modulo the order.

For two odd primes `q_1,q_2` whose orders are even, a common seed phase
exists if and only if

\[
 \boxed{v_2(b_{q_1})=v_2(b_{q_2}).}                 \tag{4}
\]

Necessity follows from (3), since `a/b_q` must be odd. Conversely, when
the two valuations agree, `L=lcm(b_{q_1},b_{q_2})` has odd quotient by
each half-order, so every

\[
 a=L u,\qquad u\text{ odd},                         \tag{5}
\]

is a common phase.

The exact incoming valuations are also controlled. Put

\[
 \lambda_2(q)=v_q(2^{b_q}+1).
\]

Odd-prime lifting gives, for every phase (3),

\[
 \boxed{v_q(2^a+1)=\lambda_2(q)+v_q(u).}             \tag{6}
\]

Here `q` does not divide `b_q`, because `2b_q` divides `q-1`.
For a common phase `a=Lu`, the multiplier in (6) is not `u` but
`(L/b_q)u`. Thus the exact common-phase formula is

\[
 \boxed{
 v_{q_i}(2^{Lu}+1)
 =\lambda_2(q_i)+v_{q_i}(L/b_{q_i})+v_{q_i}(u)
 }
 \qquad(i=1,2).                                      \tag{6a}
\]

Consequently infinitely many common phases retain the two fixed minimal
valuations

\[
 \lambda_2(q_i)+v_{q_i}(L/b_{q_i}):
\]

take odd `u` coprime to `q_1q_2`. This equals the individual baseline
`lambda_2(q_i)` only when `q_i` does not divide `L/b_{q_i}`. For example,
`q_1=3,q_2=19` have half-orders 1 and 9; every common phase has an
unavoidable extra `v_3(9)=2` copies at 3.

## The fixed source base

In the reciprocal construction the fixed base satisfies `p=3 mod 4`.
If `p=7 mod 8`, then 2 is a quadratic residue modulo `p`. The quadratic
residue subgroup has odd order `(p-1)/2`, so `ord_p(2)` is odd and the
binary seed can never supply `p`.

If instead `p=3 mod 8`, then 2 is a quadratic nonresidue. Since
`v_2(p-1)=1`,

\[
 \operatorname{ord}_p(2)=2b_p,\qquad b_p\text{ odd}. \tag{7}
\]

Thus `p` is seeded in infinitely many odd phases, with exact valuations
given by (6).

## An infinite individually seeded but incompatible subfamily

Recall that the reciprocal family chooses primes `r` satisfying

\[
 r\equiv p^K-1\pmod {p^{K+1}},\qquad r\equiv1\pmod4. \tag{8}
\]

Refine the second condition to

\[
 r\equiv5\pmod8.                                    \tag{9}
\]

The Chinese-remainder class modulo `8p^(K+1)` is reduced, so Dirichlet's
theorem still gives infinitely many such primes. For (9), 2 is a quadratic
nonresidue modulo `r` and `v_2(r-1)=2`; hence

\[
 v_2(\operatorname{ord}_r(2))=2,\qquad v_2(b_r)=1.   \tag{10}
\]

Every such `r` is individually seeded in infinitely many phases of
two-adic valuation one. If `p=3 mod 8`, its phases have valuation zero by
(7), so (4) proves that `p` and every `r` in this refined subfamily can
never be seeded simultaneously. If `p=7 mod 8`, the source `p` cannot be
seeded at all.

This is a genuine infinite phase obstruction, but only for the deliberately
selected residue-5 subfamily.

## A simultaneous capacity-valid example

The obstruction does not cover every prime in (8). Take

\[
 p=3,\qquad K=1,\qquad r=281.
\]

Then

\[
 r\equiv2\pmod9,\qquad r\equiv1\pmod4,              \tag{11}
\]

and exact orders give

\[
 \operatorname{ord}_{281}(3)=280,\qquad d=140,
\]

\[
 \operatorname{ord}_{281}(2)=70,\qquad b_{281}=35.  \tag{12}
\]

Also

\[
 c=v_{281}(3^{140}+1)=1,\qquad
 E=3,\qquad v_3(281^3+1)=2.                          \tag{13}
\]

Thus the reciprocal payments fit strictly inside the repeated columns:

\[
 3^{140}\longrightarrow281,\qquad
 281^3\longrightarrow3^2.                           \tag{14}
\]

The self-coprime conditions are

\[
 \gcd(3,140)=\gcd(281,3)=1.                         \tag{15}
\]

For the seed, `b_3=1` and `b_281=35` are both odd. Therefore every

\[
 a=35u,\qquad u\text{ odd},                         \tag{16}
\]

simultaneously supplies both bases. More precisely,

\[
 v_3(2^a+1)=1+v_3(u),\qquad
 v_{281}(2^a+1)=1+v_{281}(u).                       \tag{17}
\]

There are infinitely many odd `u` coprime to `3*281`. In all those phases,
the binary seed supplies exactly one copy of each base. Including the two
reciprocal payments, the displayed input is then three copies at base 3 and
two at base 281. The remaining positive deficits are

\[
 140-(2+1)=137,\qquad 3-(1+1)=1.                    \tag{18}
\]

At the least phase `a=35`, the exact seed factorisation is

\[
 2^{35}+1=3\cdot11\cdot43\cdot281\cdot86171.       \tag{19}
\]

The extra seed factors in (19), the other factors of both odd successors,
and the deficits (18) all remain open columns.

## Consequence

Binary ancestry does not by itself remove the self-coprime reciprocal sink.
It supplies both outcomes:

* an infinite Dirichlet subfamily whose two seed phases are incompatible;
* an exact reciprocal pair with infinitely many simultaneous phases and
  fully controlled seed valuations.

Therefore a general exclusion must use the additional seed roots and the
complete successor/deficit closure, not merely the existence or phase of a
direct binary edge.

[`erdos1052-self-coprime-seed-phases-replay.py`](erdos1052-self-coprime-seed-phases-replay.py)
checks the order criterion on finite samples and verifies every displayed
arithmetic assertion for `p=3,r=281`.
