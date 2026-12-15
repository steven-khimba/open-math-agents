# Marker phase is paid by the seed or the prefix

For an internal ordinary path, the exact marker numerator and denominator
are always coprime. Thus any proposed cancellation in the marker fraction
is vacuous: its modulus is `KL`. The
[cost-flat parent note](erdos1052-cost-flat-parent-new.md) uses this
corrected form.

This observation also gives two quantitative restrictions on the
large-order escape.  First, an order larger than the path cost forces a
logarithmically growing complementary binary budget.  Second, the order
modulo `KL` is the order modulo the seed cofactor `K`, inflated by a factor
no larger than the prefix's complete odd multiplier `L`.  These combine
with the cost-flat parent theorem to give an unconditional
parent-versus-complement dichotomy.

The result does not bound the complementary budget, the seed coindex, or the
prefix output.  It therefore does not prove a uniform bound for the binary
exponent.

## Internal path and prefix notation

Let

\[
 x_0=y,x_1,\ldots,x_n=r,
 \qquad
 x_i=2^{c_i}x_{i-1}-1,
 \qquad c_i\ge1,
 \tag{1}
\]

be a nonempty internal ordinary prime path in the actual binary simple
forest of a unitary perfect number.  Put

\[
 C=\sum_{i=1}^n c_i,
 \qquad
 T=\max_i c_i.
 \tag{2}
\]

As in the
[internal periodic-marker note](erdos1052-internal-periodic-markers-new.md),
write the path recurrence and the compressed ancestry prefix as

\[
 r=2^Cy-A,
 \qquad 0<A<2^C,
 \tag{3}
\]

and

\[
 z=2^sLr-V,
 \qquad L\text{ odd},
 \qquad 0\le V<2^sL.
 \tag{4}
\]

Here `z` is the simple binary seed root above `r`, `s` is the total dyadic
cost on the ancestry prefix, and `L` is the product, with multiplicity, of
all complete odd output on the selected prefix rows other than the selected
child.  Thus `L` includes both simple siblings and repeated output.  The
empty-prefix convention is

\[
 s=0,
 \qquad L=1,
 \qquad V=0,
 \qquad z=r.
 \tag{5}
\]

Suppose

\[
 z\mid2^a+1,
 \qquad
 K=\frac{2^a+1}{z},
 \qquad
 Q=KL,
 \qquad
 W=\frac{1+KV}{2^s}.
 \tag{6}
\]

The actual-forest budget gives `a>=s+C`, so `W` is an odd integer and the
marker calculation gives

\[
 1\le W\le Q,
 \qquad
 QA\equiv-W\pmod {2^C}.
 \tag{7}
\]

Define

\[
 h=
 \begin{cases}
 1,&Q=1,\\
 \operatorname{ord}_Q(2),&Q>1.
 \end{cases}
 \tag{8}
\]

## The exact coprimality identity

There is a stronger identity hidden in (6).  Combining

\[
 K(2^sLr-V)=2^a+1
 \quad\text{and}\quad
 2^sW=1+KV
\]

gives

\[
 2^s(KLr-W)=2^a,
\]

and hence

\[
 \boxed{Qr-W=2^{a-s}.}
 \tag{9}
\]

Every common divisor of `W` and `Q` is odd and, by (9), divides a power of
two.  Therefore

\[
 \boxed{\gcd(W,Q)=1.}
 \tag{10}
\]

In particular `gcd(W,L)=1`. The rational marker `-W/Q` is already in
lowest terms, and for `Q>1` its least binary period is exactly `h`.

The case `Q=1` causes no exception.  It is equivalent to `K=L=1`; then
(7) gives `W=1`, and (9) becomes

\[
 r-1=2^{a-s}.
 \tag{11}
\]

The convention `h=1` is therefore valid.  Since the path is nonempty,
`C>=1`, so the large-order inequality `h>C` is impossible in this case.

Equation (9) also locates the modulus in a short interval.  For `Q>1`,
(10) and (7) imply `W<Q`, and hence

\[
 \frac{2^{a-s}}r<Q<\frac{2^{a-s}}{r-1}.
 \tag{12}
\]

For `Q=1`, the upper inequality becomes equality by (11).

## A complementary-budget cost for large order

Assume `h>C`.  The preceding edge case shows that `Q>1`.  Euler's bound
and integrality give

\[
 h\le\varphi(Q)\le Q-1,
 \qquad
 Q\ge h+1\ge C+2.
 \tag{13}
\]

The path recurrence in (3) gives

\[
 r-1=2^C(y-1)+(2^C-A-1)\ge2^C(y-1).
 \tag{14}
\]

Since `W<Q`, equations (9), (13), and (14) now give the strict inequality

\[
 2^{a-s}=Qr-W
 >Q(r-1)
 \ge(C+2)2^C(y-1).
\]

Thus

\[
 \boxed{
 a-s-C>\log_2\bigl((C+2)(y-1)\bigr).
 }
 \tag{15}
\]

To express this in actual forest quantities, let `C_bin` be the total
dyadic cost of the binary simple forest and let `D` be its complete odd
transfer to repeated odd bases.  Put

\[
 b=\lceil\log_2D\rceil,
\]

with `b=0` when `D=1`.  The exact binary balance is

\[
 a+1=C_{\rm bin}+b.
 \tag{16}
\]

Define the complementary dyadic cost

\[
 R=C_{\rm bin}-s-C.
 \tag{17}
\]

It includes the positive cost of the endpoint row `y`, every binary row
off the selected prefix and path, and no part of the transfer bit length.
Equations (16)--(17) give

\[
 a-s-C=R+b-1.
 \tag{18}
\]

Consequently the large-order branch forces

\[
 \boxed{
 R+b-1>\log_2\bigl((C+2)(y-1)\bigr).
 }
 \tag{19}
\]

This strengthens the endpoint-size budget by an additional logarithmic
term in `C`.  In particular, because `C>=n` and `y>=3`, a sequence with
path length tending to infinity cannot remain in the large-order branch
while `R+b` stays bounded.

## The unconditional parent-versus-complement dichotomy

Suppose now that the ancestry prefix is nonempty, and enumerate its rows
from `r` upwards.  Let `m_1` be the complete multiplier at the row
immediately above `r`, as in the cost-flat parent note.  Thus

\[
 u_1+1=m_1r,
 \qquad
 m_1=2^cB,
 \tag{20}
\]

where `B` is the complete odd output at that row other than the selected
child `r`.

The cost-flat parent theorem says that `h<=C` implies

\[
 m_1<2^{T+1}.
 \tag{21}
\]

If `h>C`, equation (19) applies instead.  Hence every such actual internal
path satisfies the unconditional alternative

\[
 \boxed{
 m_1<2^{T+1}
 \quad\text{or}\quad
 R+b-1>\log_2\bigl((C+2)(y-1)\bigr).
 }
 \tag{22}
\]

The two displayed conclusions need not be disjoint: a light parent may
also have a large marker order and a large complement.  The empty-prefix
case still satisfies the exact identity and the large-order budget, but
has no immediate prefix parent `m_1`, so (22) is stated only for a
nonempty prefix.

For the cost-flat subruns with `T=o(n)`, equation (22) says that the
remaining alternatives are now a `2^{o(n)}` immediate-parent multiplier
or a complementary dyadic-cost-plus-transfer budget growing at least as
`log_2 n`.  Neither is contradictory.

## Separating seed phase from prefix inflation

The marker order can be related more precisely to the seed exponent and
the odd prefix output.  Assume first that `K>1`, and put

\[
 h_K=\operatorname{ord}_K(2).
 \tag{23}
\]

Since `K` divides `Q`, one has `h_K|h`.  Also `2^a=-1 mod K`, so `h_K`
divides `2a` but does not divide `a`.  It follows that

\[
 \boxed{
 h_K=\frac{2a}{d}
 }
 \tag{24}
\]

for an odd divisor `d` of `a`.  Moreover `2^{a/d}` is the unique element
of order two in the cyclic group generated by `2` modulo `K`, and hence

\[
 \boxed{K\mid2^{a/d}+1.}
 \tag{25}
\]

Thus `d` is the common seed coindex represented by the complete cofactor
`K`, not an arbitrary order parameter.

It remains to bound the increase from `K` to `KL`.  Factor

\[
 L=L_{\parallel}L_{\perp},
 \tag{26}
\]

where every prime factor of `L_parallel` divides `K`, and
`gcd(L_perp,K)=1`.  For an odd prime `p`, reduction from units modulo
`p^{k+ell}` to units modulo `p^k` has kernel of order `p^ell`.  Therefore

\[
 \operatorname{ord}_{K L_{\parallel}}(2)
 \mid h_KL_{\parallel}.
 \tag{27}
\]

The two moduli `K L_parallel` and `L_perp` are coprime, so

\[
\begin{aligned}
 h
 &=\operatorname{lcm}\left(
   \operatorname{ord}_{K L_{\parallel}}(2),
   \operatorname{ord}_{L_{\perp}}(2)
  \right)\\
 &\le h_KL_{\parallel}\varphi(L_{\perp})
 \le h_KL.
\end{aligned}
 \tag{28}
\]

Since `h_K|h`, there is consequently an integer `j` such that

\[
 \boxed{
 h=\frac{2aj}{d},
 \qquad
 1\le j=\frac h{h_K}\le L.
 }
 \tag{29}
\]

The factor `j` measures the phase inflation beyond the seed cofactor, and
the complete prefix odd output pays for all of it.  In particular,

\[
 \boxed{
 h>C\quad\Longrightarrow\quad d<\frac{2aL}{C}.
 }
 \tag{30}
\]

For example, if `C>=epsilon*a` and `L<=U`, the seed coindex satisfies

\[
 d<\frac{2U}{\epsilon}.
 \tag{31}
\]

Thus a linear-cost path with bounded odd prefix output confines `K` to
one of finitely many bounded-coindex divisors `2^{a/d}+1`.  This does not
bound `a`, because such moving high layers remain possible.

If `K=1<Q=L`, then there is no seed-cofactor phase.  Instead

\[
 h=\operatorname{ord}_L(2)\le\varphi(L)\le L-1.
 \tag{32}
\]

Hence `h>C` directly forces

\[
 L\ge C+2.
 \tag{33}
\]

Together with the `Q=1` analysis, equations (29)--(33) cover every edge
case.

## Check on Wall's unitary perfect number

For the internal path `11 -> 3` in Wall's known unitary perfect number,

\[
 a=18,
 \qquad C=2,
 \qquad s=1,
 \qquad L=5,
 \qquad K=2405,
 \qquad Q=12025,
 \qquad W=1203.
\]

The exact identity is

\[
 12025\cdot11-1203=131072=2^{17}.
\]

Here

\[
 h_K=\operatorname{ord}_{2405}(2)=36=2a,
 \qquad
 h=\operatorname{ord}_{12025}(2)=180,
\]

so `d=1` and

\[
 j=\frac h{h_K}=5=L.
\]

The factor `5` in the prefix raises the `5`-adic modulus from `5` in `K`
to `25` in `KL`, and the bound `j<=L` is attained.  This actual example
shows that one cannot replace the marker order by the seed-cofactor order
or expect `h<=2a`: prefix output can genuinely inflate the phase.

## Scope of the advance

The exact identity removes a nonexistent cancellation escape and makes the
large-order alternative explicit:

* its size requires logarithmic complementary binary budget by (19);
* its seed part has phase `2a/d` for an odd coindex `d|a`;
* all phase inflation beyond that seed part is at most the complete odd
  prefix output `L`.

What remains is also explicit.  The current global results do not give a
uniform upper bound for `R+b`, do not bound `L` along arbitrary ancestry
prefixes, and do not exclude bounded-coindex moving factors of
`2^a+1`.  A uniform proof must control at least one of those three
quantities or couple them to the residual abundance and receiver ledgers.
