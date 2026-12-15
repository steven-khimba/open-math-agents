# Exact product support on two disjoint receiving branches

Status: proved local lemma and exact counterexample to the proposed
product lower bound for the signed boundary. This does not bound the
binary exponent.

## The exact full-support term factorises

Freeze every selected label except two distinct receiving primes
`q,r`. Suppose that all `q`-marked rows lie in a child subtree `U` of
a vertex `z`, all `r`-marked rows lie in a different child subtree
`V`, and neither label occurs outside those subtrees. Let `E_q(U)` and
`E_r(V)` be the evaluated sums of terms having exact support `{q}` and
`{r}` in the respective subtree polynomials. Let `E_{q,r}` be the
exact-`{q,r}` sum at the forest root.

Then

\[
 E_{q,r}=P\,E_q(U)E_r(V),                                      \tag{1}
\]

where `P` is the product of the multiplier at `z`, all fixed sibling
values there, the multipliers on the path from `z` to the root, and
all fixed sibling values along that path. If the forest has other
roots, their fixed values also enter `P`. In an actual simple-row
forest, `P` is a positive nonzero integer.

To prove (1), expand
\(F_v=a_v\prod_wF_w-1\) by target support. At `z`, a term with both
labels has to take a `q`-term from `U`, an `r`-term from `V`, and the
fixed value of every other child. The `-1` has empty support. Above
`z`, the term with both labels has to take the unique child containing
them and the fixed value of every sibling. Induction to the root gives
(1). This also proves there is no cancellation inside the exact full
support on two separated branches.

Let `Q_q` and `Q_r` be the products of all reachable selected powers
of the respective targets in `U` and `V`. The switching estimate in
`erdos1052-exact-target-support.md` gives
\(|E_q(U)|\ge Q_q\) and \(|E_r(V)|\ge Q_r\). Hence

\[
 |E_{q,r}|\ge P Q_qQ_r.                                      \tag{2}
\]

Thus a product lower bound is available for the exact full-support
term. It is not a product lower bound for the signed boundary used in
the simultaneous-residue budget.

## The signed boundary can cancel to the sum scale

Take a two-level forest with

\[
 U(q)=2q-1,\qquad V(r)=2r-1,\qquad
 F(q,r)=2U(q)V(r)-1.
\]

The two labels occur on disjoint branches. Direct expansion gives

\[
 F(q,r)=8qr-4q-4r+1,\qquad E_{q,r}=8qr.
\]

The signed boundary from the nonempty zero faces is therefore

\[
 c^*_{\{q,r\}}=F(q,0)+F(0,r)-F(0,0)
               =F(q,r)-E_{q,r}=1-4(q+r).                    \tag{3}
\]

The product term in (2) is cancelled to the sum scale. As a formal
forest identity, (3) has
\(|c^*|/(qr)=4/q+4/r-1/(qr)\), which tends to zero when both targets
grow. Consequently no positive product-scale lower bound for `c*`
follows from the forest recurrence and branch separation alone.

This phenomenon also occurs in an exact prime-row fragment. Take

\[
 q=19687,\quad r=19867,
\]
\[
 u=2q-1=39373,\quad v=2r-1=39733,
\]
\[
 z=2uv-1=3128814817.
\]

All five displayed numbers are prime, and

\[
 u+1=2q,\qquad v+1=2r,\qquad z+1=2uv.
\]

Thus `z` is a simple prime row with the two simple prime children
`u,v`, which pay the separate repeated receiving primes `q,r`. For
this fragment

\[
 qr=391121629,\qquad E_{q,r}=3128973032,
\]
but

\[
 c^*_{\{q,r\}}=-158215,\qquad
 \frac{|c^*_{\{q,r\}}|}{qr}<0.000405.
\]

Trial division through the square root verifies the five primality
claims. The successor identities and the displayed exact-support and
boundary values were also checked by integer arithmetic.

## An upstream repeated-prime parent exists locally

The same fragment can be supplied by a repeated prime-power row. Put

\[
 d=521469136=2^4\cdot19\cdot47\cdot36497,
 \qquad e_0=d/2=260734568.
\]

Exact modular exponentiation gives

\[
 \operatorname{ord}_{z}(3)=d,
 \qquad 3^{e_0}\equiv-1\pmod z.
\]

Here is a short checkable order certificate. The prime `z` satisfies
`z-1=6d`; the prime divisors of `d` are `2,19,47,36497`; and

\[
 3^d\equiv1\pmod z,
\]

while the residues of \(3^{d/\ell}\pmod z\), for those four prime
divisors in the order displayed above, are respectively

\[
 3128814816,\quad2531500459,\quad2400080225,\quad841346660.
\]

None is `1`, so the order is exactly `d`. (Trial division through
the square root also verifies that `36497` is prime; `19` and `47`
are immediate.)

The lift modulo \(z^2\) is

\[
 3^{e_0}\equiv6775943815144808903
 \not\equiv-1\pmod {z^2},
 \qquad z^2=9789482159078743489.
\]

Indeed

\[
 \frac{6775943815144808903+1}{z}=2165658312,
\]

which is not divisible by `z`. Consequently

\[
 v_z(3^{e_0}+1)=1.                                      \tag{4}
\]

There are in fact unboundedly many parent exponents with the same
property. For every integer \(t\ge0\), let

\[
 e_t=e_0+t d z.
\]

To see this without assuming an order computation modulo \(z^2\),
write \(3^d=1+az\). The binomial theorem gives

\[
 3^{dz}=(1+az)^z\equiv1\pmod {z^2}.
\]

It follows that \(3^{e_t}\equiv3^{e_0}\pmod {z^2}\) for every `t`.
Thus (4) holds with `e_t` in place of `e_0`: each successor
\(3^{e_t}+1\) supplies `z` exactly once. Since \(e_t\to\infty\), the
local prime-row chain can therefore be placed below repeated parents
of unbounded exponent.

One may also keep the donor row free of direct `q`- and `r`-factors.
Exact modular exponentiation at the initial exponent gives

\[
 3^{e_0}+1\equiv13248\pmod q,
 \qquad 3^{e_0}+1\equiv5722\pmod r,
\]

both nonzero. Restrict the preceding progression to

\[
 E_s=e_0+s d z(q-1)(r-1),\qquad s\ge0.
\]

Its increment is still a multiple of `dz`, so the residue modulo
\(z^2\) is unchanged. It is also a multiple of both `q-1` and `r-1`;
Fermat's theorem therefore preserves the two displayed nonzero
residues. Hence for every `s`, the row \(3^{E_s}+1\) contains `z`
exactly once but is divisible by neither `q` nor `r`. In this precise
local sense, the two receiver markers remain confined to the separate
branches below `z` throughout an unbounded exponent progression.

## The exact component-cut abundance does not exclude the fragment

First refine the progression so that the donor has no direct factor
at either intervening prime. Exact modular exponentiation gives

\[
 3^{e_0}+1\equiv32790\pmod u,
 \qquad 3^{e_0}+1\equiv1589\pmod v,
\]

both nonzero. Put

\[
 \Pi=(q-1)(r-1)(u-1)(v-1)
\]

and take the subprogression

\[
 n_s=e_0+s d z\Pi,\qquad s\ge0.                         \tag{5}
\]

The increment remains a multiple of `dz`, so the residue modulo
\(z^2\) is unchanged. It is also a multiple of each of `q-1`, `r-1`,
`u-1` and `v-1`. Fermat's theorem and the four nonzero residues above
and in the preceding section show that \(3^{n_s}+1\) is divisible by
none of `q,r,u,v`, while `z` divides it exactly once.

There is a general cut identity behind this example. Let \(n\ge2\),
and suppose `p,q,r,u,v,z` are pairwise distinct odd primes with

\[
 u=2q-1,\qquad v=2r-1,\qquad z=2uv-1
\]

and the repeated prime-power row \(p^n\) satisfies

\[
 p^n+1=2zC
\]

with `C` odd and \(\gcd(C,pqruvz)=1\). (Coprimality with `p` follows
already from the displayed identity and \(p\ne z\), but it is included
in the clean-cut hypothesis.) Retain the four distinct physical
rows \(p^n,z,u,v\), cutting every factor of `C` and the two receivers
`q,r` as exterior output. Pairwise distinctness is essential here: it
keeps both receiver powers outside the cut and prevents an intervening
simple row from also being a receiver or the repeated donor. This cut
has exact odd input, odd output and dyadic cost

\[
 I=p^n,\qquad O=Cqr,\qquad K=4.
\]

Indeed its four successor identities are

\[
 p^n+1=2zC,\quad z+1=2uv,\quad u+1=2q,
 \quad v+1=2r.
\]

All internal odd factors cancel. Consequently its abundance is

\[
 A_{\rm cut}=
 \frac{p^n+1}{p^n}\frac{z+1}{z}
 \frac{u+1}{u}\frac{v+1}{v}
 =\frac{2^K O}{I}=\frac{16Cqr}{p^n}.             \tag{6}
\]

Put

\[
 L=8qr,\qquad \delta=L-z=4(q+r)-1.
\]

Here `L` is the exact full-`{q,r}` term and `-delta` is the signed
boundary. Substitution of \(p^n=2Cz-1\) into (6) gives the two exact
gaps

\[
 A_{\rm cut}-1=\frac{2C\delta+1}{p^n}>0,
\]

and

\[
 2-A_{\rm cut}
 =\frac{2C(L-2\delta)-2}{p^n}>0.                 \tag{7}
\]

The last inequality is automatic: for odd `q,r`,

\[
 L-2\delta=8(q-1)(r-1)-6\ge26.
\]

Thus the exact physical cut satisfies \(1<A_{\rm cut}<2\) even when
the boundary has collapsed from the product `L` to the sum-scale
quantity \(\delta=4(q+r)-1\). The ordinary abundance condition on a
proper collection of rows therefore supplies no missing product lower
bound.

The refined progression (5) meets every hypothesis of this cut
identity with `p=3`, \(n=n_s\), and

\[
 C_s=\frac{3^{n_s}+1}{2z}.
\]

The six primes `3,q,r,u,v,z` are pairwise distinct. The exponent
\(n_s\) is even and at least two, so `C_s` is odd. The fixed nonzero
residues exclude `q,r,u,v` from `C_s`, the calculation modulo
\(z^2\) excludes `z`, and \(3\nmid C_s\) because
\(3^{n_s}+1\equiv1\pmod3\). For every `s`, therefore, this is an exact
four-row physical prime-power cut, not merely a formal forest
recurrence. Its exterior completion is not asserted. In the
numerical example

\[
 L=3128973032,\qquad \delta=158215,
 \qquad \frac{\delta}{z}=0.000050567\ldots .
\]

Moreover

\[
 A_{\rm cut}=\frac{L}{z}\left(1+3^{-n_s}\right),
\]

so increasing the donor input \(I_s=3^{n_s}\) does not enlarge the
boundary. If the cut occurred inside a UPN, all complementary rows
would have to have the exact abundance

\[
 A_{\rm rest}=\frac{2}{A_{\rm cut}}
 =\frac{2z3^{n_s}}{L(3^{n_s}+1)}
 <\frac{2z}{L}=1.9998988709\ldots .               \tag{8}
\]

This is a genuine quantified condition, but it is not contradictory
by itself. An exclusion must use further information about the
suppliers of the external input \(3^{n_s}\), the destinations and
descendants of the cofactor `C_s`, or a lower abundance bound for the
complement stronger than (8).

This remains a local divisibility fragment, not a unitary-perfect-number
construction. The cofactor of \(3^{e_t}+1\), the other components and
their successor factors, the dyadic ledger, and global abundance are
uncontrolled. In particular, unbounded admissible parent exponents do
not imply that any one of these fragments embeds in a UPN.

## Consequence for the two-receiver attack

For separated branches, the new factorisation preserves the whole
product in the exact full-support sum, but the component ledger uses
the complementary signed boundary `F-E_{q,r}`. The example shows that
the two large face contributions can nearly cancel that product even
when every row in the local fragment is prime and every successor
identity is exact.

A uniform two-receiver proof therefore needs a global restriction on
the embedding of this fragment, such as a bound from the upstream
origin, the component input, or the remaining abundance. The local
forest recurrence, exact support, path gcd and disjointness do not by
themselves provide the missing bound. This fragment is not asserted to
extend to a unitary perfect number, and one example does not prove that
such prime fragments form an infinite family.
