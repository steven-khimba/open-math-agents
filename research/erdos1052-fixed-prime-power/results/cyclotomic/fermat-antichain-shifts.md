# Simultaneously large shifts on a Fermat antichain

Let \(F=2^E+1\), \(E=2^t\ge32\), be the ordinary seed of a matching
forest in the pure Fermat branch. Choose \(k\ge3\) pairwise incomparable
ordinary vertices with shifts
\[
 u_i+1=2^{b_i}K_i,\qquad b_i\ge3,\qquad K_i\text{ odd}.
\]
Set \(b=\min_i b_i\) and \(S=\sum_i b_i\). If \(k=3\), then
\[
 \boxed{\ S+b\le E\ }.
\]
More generally, if \(2^b\ge128k\), then
\[
 \boxed{\ S+b\le E+k-3\ }
\]
for every odd \(k\) and arbitrary core. In the actual cores
\(3^{11},3^{13},3^{19}\), the same bound holds for every \(k\), including
even \(k\). At equality in either stated bound, the distinguished
vertices must collectively meet every seed component. There is no bound
on leaves, arities, overlaps of ancestral paths, or number of components.
The triple bound gives a quarter-budget bound for nearly equal shifts,
which does not follow from the pairwise third-budget bound.

## An exact signed evaluation

In the seed product, replace each selected \(u_i\) by \(-1\), expanding
ordinary shifts along their ancestral paths. Call the resulting signed
integer \(F_*\). Hold all off-path child labels fixed. At an active
ancestor the recurrence is \(p=M\prod p_j-1\), with even \(M\ge2\),
where the product runs over its active children. The masked value is
odd and never zero. Its sign is \((-1)^s\), where \(s\) is the number
of selected vertices below it: multiplying child values gives this
sign and subtracting one cannot reverse it because \(M\ge2\).
Thus the sign of \(F_*\) is \((-1)^k\).

Let \(a_i\) be the total dyadic valuations of the ancestors of
\(u_i\), excluding \(u_i\) itself, to its seed root. Varying the selected
labels one at a time gives
\[
 F_*=1\pmod{2^{B_*}},\qquad B_*:=\min_i(b_i+a_i).
\]
Indeed each difference carries all the path multipliers and a factor
\(u_i+1\). Also \(B_*\le E\). To see this, the packet has total shift
valuation at most \(E+1\) by ordinary cancellation and gain less than
2. The path contributing \(b_i+a_i\) is disjoint from the other
selected vertices, so it leaves at least three units of that budget.
No selected vertex is itself a Fermat seed root, because every seed
root has shift valuation 1. Thus \(a_i\ge1\).

If \(k\) is odd, the negative sign makes \(F_*=1\) impossible. The
same is true for every \(k\) in the repeated 3 cores. For if \(F_*=1\),
then every seed component is represented and each masked root has
absolute value 1. An active internal value can be 1 only when its
local multiplier equals 2 and its child product equals 1, and it
cannot be \(-1\). Thus every seed root would itself be neutral,
contrary to \(F\equiv2\pmod3\). This is where the even-cardinality
conclusion uses the core prime 3.

## A sharp multiplicative bound on the mask

For an active subtree let \(G\) be the product of its active ancestor
multipliers, including the multiplier at its top if that vertex is
not selected. Normalize the magnitude of the signed mask there by
\(G\). At a selected vertex the normalized value is 1. At an internal
vertex the normalized value is the product of the child values, with
an additive error of magnitude exactly \(1/G\). We claim the normalized
value is at most
\[
 \prod_{i\text{ selected below}}(2-2^{-a_{i,\mathrm{local}}}),
\]
where \(a_{i,\mathrm{local}}\) counts ancestors only up to the top of
this subtree. At a selected vertex this is exact. At a higher active
vertex with dyadic valuation \(d_0\ge1\), all local ancestor costs
increase by \(d_0\). For any one selected path with previous cost
\(a\), the associated factor increases by
\((1-2^{-d_0})2^{-a}\ge2^{-d_0-a}\ge1/G\). The other factors are at
least 1, so this covers the error and proves the claim by induction.

In the whole forest let \(G\) now also include the product of the
unaffected seed roots. For the actual positive labels, telescoping
the shift identities gives \(G=F\rho_{\rm act}/\prod_i u_i\), where
\(\rho_{\rm act}\) is the gain of the active ancestors. Cover these
ancestors by all the paths starting just above the selected vertices.
The gain on a path starting above \(u\) is at most \(u/(u-1)\), by
comparison with \(p\mapsto2p-1\) and exact telescoping on that slowest
path. Therefore \(G\le F/\prod_i(u_i-1)\). In particular
\[
 |F_*|\le F\prod_i\frac{2-2^{-a_i}}{u_i-1}.
\]

Put \(X=2^b\), \(d=E-S-b\), \(q=B_*-b\ge1\), and
\(m=|1-F_*|/X\). Then \(m>0\), \(2^q\mid m\), and
\[
 m\prod_i K_i\le 2^d\,\mathcal E\,\prod_i(2-2^{-a_i}),
 \qquad
 \mathcal E=\frac{1+2^{-E}}{1-2^{-b-1}}
              \prod_i(1-2^{1-b_i})^{-1}.
\]
Here \(|F_*|\ge mX-1\), and \(m\ge2\) accounts for the single
constant error. The bound also holds when the mask is positive.

There is a useful refinement at \(q=1\). One selected vertex is then
an immediate child of its seed root. If it is the only selected
vertex in that component, the upper step has coefficient \(2D\),
with \(D\) odd. The selected label is \(-1\pmod8\) and its seed root
is \(1\pmod8\), so \(D\equiv3\pmod4\). Its component mask bound is
at most \(1+1/(2D)\le7/6\). If there are \(s\ge2\) selected vertices
in its component, the direct selected child contributes normalized
value 1, while all other branches contribute at most \(2^{s-1}\).
For even \(s\) the top constant is subtracted; for odd \(s\ge3\) it
adds at most \(1/2\). In either case the component bound is at most
\((7/12)2^s\). Thus at \(q=1\) one can replace the whole normalized
mask bound \(2^k\) by \((7/12)2^k\).

## The antichain bounds

If \(2^b\ge128k\), the displayed correction satisfies
\(\mathcal E<16/15\), for instance by the elementary product bound
\((1-x)^k\ge1-kx\) at \(x=2^{1-b}\). Suppose \(d\le1-k\). Then
\(m\le2\), hence \(m=2,q=1\). The factor \(2^{k+d}\le2\)
and the shortened path bound immediately give \(m<2\),
impossible. If \(d=2-k\), the coarse bound makes \(m=2\) or 4.
In the latter case the odd product \(\prod K_i\) must be 1. In the
former case use \(q=1\) to get the same conclusion. Then every
selected label is Mersenne prime, so all \(b_i\) are odd and
\(d=E-S-b\) has parity \(k+1\), contrary to \(d=2-k\). Thus
\(d\ge3-k\) as claimed.

For triples the same conclusion holds without the displayed size
condition on \(b\). Suppose \(d\le0\) and order the shifts as
\(b\le b_2\le b_3\). The [incomparable pair
bound](fermat-incomparable-shifts.md) gives \(2b_2+b_3\le E-3\).
The [single-shift half bound](fermat-half-span-transport.md) gives
\(b_3\le E/2-1\). Combining these with \(2b+b_2+b_3\ge E\) yields
\(b\ge E/8+1\ge5\). In particular \(\mathcal E<5/4\). The same
argument as above, with \(k=3\), excludes \(d\le-2\) and then
\(d=-1\): in the \(m=2,q=1\) case even the weaker factor \(3/4\)
from \(a_i=1\) suffices to force \(\prod K_i=1\). The Mersenne parity
contradicts odd \(d=-1\). Thus \(d\ge0\).

## Equality and the complementary seed

At equality \(d=3-k\) the coarse bound gives \(m\le8\). For \(m=8\),
we have \(q\le3\) and at least one path cost \(a_i\le3\), which reduces
the factor \(2^k\) by at least \(15/16\). The bound
\(\mathcal E<16/15\) excludes this case. For \(m=6\), the refined
shallow-path factor \(7/12\) with \(q=1\) excludes it too. Hence
\(m=2\) or 4. In triples the same reasoning works once \(b\ge7\).
For \(E=32\) and \(b<7\), the \(m=6\) case is still excluded by
\(\mathcal E<5/4\), and \(m=8\) would force every \(K_i=1\). Then
\(b=5\), and the half and pair bounds force the triple \((5,7,15)\),
which is impossible for Mersenne prime exponents.

The carrying argument makes these small values of \(m\) restrictive.
Replace each selected label in the full seed expression by
\(K_i2^{b_i-b}X-1\). After evaluating at negative \(X\) and dividing
by the sign of the number of selected vertices in each branch, all
coefficients are nonnegative. At an internal vertex this follows
from multiplying positive polynomials and adding or subtracting a
single constant from a constant term initially at least 2. Thus
\[
 F=\sum_{j=0}^k(-1)^{k-j}A_jX^j,
 \qquad A_0=mX+(-1)^k.
\]
Let \(P\) be the product of all seed roots whose components have
no selected vertices. All \(A_j\) are multiples of \(P\). If
\(E\ge kb\), carrying gives
\[
 A_j=Xn_j+n_{j-1}\ (1\le j<k),\qquad
 A_k=2^{E-kb}+n_{k-1},\qquad n_0=m.
\]
Reducing modulo \(P\) and using \(mX\equiv(-1)^{k+1}\) gives
\(n_j\equiv(-1)^k m n_{j-1}\), hence
\[
 \boxed{P\mid m^k+2^{E-kb}}.
\]
In the repeated 3 cores the charge guarantees total packet dyadic
valuation at most \(E-1\), so \(E\ge kb\) automatically. For a triple
at equality, \(S+b=E\) gives it directly. For a general odd antichain
at equality with core not 3, total budget \(S\le E+1\) leaves only
one possible case \(kb>E\): all exponents equal \(b=k-4\) and
\(E=k(k-4)-1\), impossible since \((k-2)^2=E+5\equiv5\pmod8\).

With \(m=2\) or 4, every hypothetical prime factor of \(P\) would
therefore divide a sum of two powers of 2 whose exponent difference
has absolute value less than \(E\). This contradicts its exact Fermat
order \(2E\) for 2, so \(P=1\). The selected components cover every
seed root as claimed.

## Removing the cardinality condition in the three actual lanes

For the [fixed lanes](fermat-fixed-lane-small-leaves.md) of
\(3^{11},3^{13},3^{19}\), the exact packet budget is \(B=E-D\), with
\((J,D)=(8,12),(9,14),(14,22)\), respectively. Here \(J\) is the
packet charge. There is at least one ordinary ancestor outside the
selected antichain, so \(S\le E-D-1\). If the envelope is attained or
violated, \(S+b\ge E+k-3\), hence
\(b\ge k+D-2\ge k+10\). This automatically gives \(2^b\ge128k\).
Therefore **the k-way bound and its equality statement hold for every
\(k\ge3\) with \(b_i\ge3\) in these exact lanes**, without the size
condition imposed for arbitrary cores.

There is a separate restriction using the dyadic budget outside the
chosen vertices. Put \(R=B-S\). Expand the masked seed all the way
through the unselected vertices, without folding any ordinary labels
into the local multipliers. Subtrees below selected vertices can be
discarded. Every remaining multiplier is \(m_v=2^{b_v}3^{j_v}\),
and every masked child has absolute value at least one. Consequently
\(|p^*|\le(m_v+1)\prod|p_i^*|\), and
\[
  |F_*|\le\prod_{v\text{ retained}}(m_v+1)
             \le 3^{R+J}.
\]
For the last inequality, \(m_v+1\le(3/2)m_v\), there are at most
\(R\) retained vertices, and their total dyadic sum and charge are at
most \(R,J\). As \(0<|F_*-1|\) is divisible by \(2^{b+q}\) with
\(q\ge1\), we obtain
\[
 R\ge b/\log_2 3-J,
 \qquad
 S+b\le E-D+J+(1-1/\log_2 3)b.
\]
At equality in the k-way envelope this in particular requires
\(k\le (1-1/\log_2 3)b+J-D+3\). This constraint is independent of
which root components contain the selected vertices.

## Parity of the seed groups at even equality

For even \(k\) at equality, the positive masked product is
\(F_*=mX+1\), with \(m=2\) or 4. Every represented masked root is
1 modulo 8, since replacing a selected label by \(-1\) changes it
by a multiple of 8. If its component contains an odd number of
selected vertices, its negative sign makes its absolute value
7 modulo 8. But that absolute value divides the positive masked
product \(2^{b+v_2(m)}+1\), which has no odd divisor 7 modulo 8.
Thus **each seed component contains a positive even number of
selected vertices** at even equality. In particular there are at
most \(k/2\) seed roots.

Moreover even equality in a repeated 3 lane cannot occur when the
entire Fermat seed is prime. In that case \(m=2\) would force a chosen
vertex to be an immediate child of the full seed root, by \(q=1\).
Such a child would be 7 modulo 8, excluded by the
[full-seed character](fermat-fork-signed-masks.md). Hence \(m=4\).
The mask bound then forces \(\prod_iK_i=1\), so \(b\) is odd and
\(F_*=4X+1\equiv0\pmod3\). The sole full Fermat prime root is
charged, so its masked label is \(-1\pmod3\), a contradiction.
The same argument shows that, whenever \(m=4\) at an even equality,
at least one seed root is neutral: no charged root can supply the
factor 3 of the masked product.
