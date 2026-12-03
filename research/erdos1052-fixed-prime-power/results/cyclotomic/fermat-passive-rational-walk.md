# A signed rational approximation for passive Fermat groups

Consider an ordinary supplier forest whose seed product is
\((2^E+1)/M_0\), with \(M_0\) odd. At each vertex \(p\),
\[
 p+1=2^{b(p)} Q(p)\prod_{u\text{ child of }p}u ,
\]
where \(Q(p)\) is its odd core multiplier. Fix a root-to-leaf
path and choose a nonempty collection of other seed components
as the passive group. Let \(P\) be its seed product, \(S\) its
total shift valuation, and \(G\) its core multiplier product.
By cancellation its gain is \(\Gamma=G2^S/P\).

Suppose, for odd coprime \(A,D\ge1\) and an integer \(c\), that
\[
  \Gamma=2^c(A/D)(1+\theta),\qquad |\theta|<1/2.
\]
Let \(W\) be the product of \(M_0G\), the external seed labels not
in the passive group, and all odd side-child labels and core
multipliers along the path, including the leaf's multiplier.
Set
\[
 L=\max(1,\lceil\log_2(2DW)\rceil),\qquad
 K=\left\lfloor\log_2\frac{1}{A|\theta|}\right\rfloor-1,\qquad
 K_0=\min(E-S+c,K).
\]
Set \(K=+\infty\) when \(\theta=0\). Then either
\[
                 K_0\le 50(A+D)^2W^2+2L+3,
 \tag{1}
\]
or all the following hold:

- \(D=1\) and \(\theta<0\).
- At a vertex of the path, the old odd denominator \(H\)
  defined below divides \(A\). With \(n=E-S+c-d>K\), where
  \(d\) is the valuation spent strictly above that vertex, its
  label is exactly \((A/H)2^n-1\), and its shift is \(n\).
- Every off-path ordinary child above that vertex divides \(A\).
  Every ordinary child at it divides \(A/H\).
  In particular the entire selected seed component outside the
  path to that vertex consists of branches with labels at most \(A\).
  If all core multipliers are powers of \(q\), \(A\) is a power
  of \(q\), and \(q\) is excluded from the ordinary labels, the
  entire selected seed component is a unary chain ending at
  the stated vertex.

This discounts arbitrarily many passive roots and permits a
nontrivial fixed contribution to their gain from small ordinary
primes. For \(D>1\) the estimate applies to either sign of the
approximation. The special case \(A=D=1,\ \theta>0\) is a variant
of the [passive small-gain walk](fermat-neutral-denominator-rescaling.md).

## Rounding and the one possible long crossing

At a vertex with strict ancestor valuation \(d\), let \(H\mid W\)
be the product of \(M_0G\), the unremoved external seed labels,
and the odd side-child and core factors through strict ancestors.
The [exact ceiling formula](exact-seed-denominator-walk.md)
with actual denominator \(PH/G>1\) gives
\[
                    p=\left\lceil
                       \frac{A2^n(1+\theta)}{DH}
                      \right\rceil,\qquad n=E-S+c-d .
 \tag{2}
\]
For \(0\le n\le K\), the absolute perturbation from \(A2^n/(DH)\)
is at most \(1/(2DH)\). If \(DH\nmid A\), the unperturbed value
has distance at least \(1/(DH)\) from any integer, so (2)
agrees with \(u_H(n)=\lceil A2^n/(DH)\rceil\).
If \(DH\mid A\), then \(D=1\) and \(H\mid A\).
With \(a=A/H\), the normalized state is \(a2^n+1\)
for positive perturbation, and \(a2^n\) for nonpositive perturbation.

Along an edge with shift \(b=v_2(p+1)\), temporarily use the old
denominator in (2). For \(1\le j\le b\), the state at exponent
\(n-j\) is exactly \((p+1)/2^j\), by repeated rounded halving.
In particular it is even at every strict intermediate exponent.
At shift \(b\), divide by the odd edge multiplier to obtain
the actual child. At the leaf, insert a formal child of label
1 and multiply the denominator by the leaf's core multiplier.
Its exponent \(n_{\rm end}\) then satisfies
\[
 2^{n_{\rm end}}\le DW/[A(1+\theta)]\le 2DW,\qquad
 n_{\rm end}\le L.
\]

For a nonintegral normalized state, the corrections
\(DHu_H(n)-A2^n\) lie from 1 to \(DH-1\).
Every even output at the next exponent doubles the correction.
There is therefore an odd value among every \(L+1\)
consecutive exponents. The integral positive case gives
odd outputs at every exponent \(n\ge1\).

Take \(K_0>2L+3\), since otherwise (1) holds. If the root
already starts at \(n\le K\), its exponent is \(K_0\) and
its state is an odd prime. Otherwise the first edge
crossing \(K\) cannot skip all the exponents \(K-L,\ldots,K\)
in either of the preceding cases. An odd old-denominator
state at a skipped exponent would be impossible.
Thus the first exponent in the normalized range is
at least \(K_0-L>L+2\), unless the crossing has
integral negative old denominator.

In that remaining case, at the beginning of the crossing
write \(p=a2^n-f\), \(a=A/H\), \(f=\lfloor a|\theta|2^n\rfloor\).
Since \(n>K\) and \(K>2L+3\), the parity of \(p\)
makes \(f\) odd. If \(f\ge3\), then
\[
                0<f-1<a|\theta|2^n\le 2^{n-K-1}.
\]
It follows that \(b=v_2(f-1)<n-K\), so this is not a crossing.
The remaining value \(f=1\) gives \(p=a2^n-1\) and \(b=n\).
The description of the side branches follows from the
factorization of \(H\) and of \(p+1\), and from strict
decrease of labels down ordinary edges.

## The length of the normalized range

Within the normalized range, the integral nonpositive case cannot
occur at an actual prime with \(n>L+2\), since its value is
even. In the nonintegral case, write \(p=(A2^n+a_n)/(DH)\);
then \(0<a_n<DH\). As \(2^n>2DH\), the outgoing shift is at
most \(\log_2(2DH)\) by taking the 2-valuation of \(a_n+DH\).
For an integral positive state the shift is one. These bounds
also apply to the step leaving the range above \(L+2\).

At a constant \(H\), every odd normalized quotient over a
stationary interval is visited. In the nonintegral case reduce
\(A/(DH)\) to \(a/m\), with \(m>1\), and write
\(L_m=\lceil\log_2 m\rceil\). Start at the least integer
\(n_*\ge1\) for which \(a2^{n_*}>2m\). Then
\(n_*\le L_m+2\) and \(a2^{n_*}\le\max(2a,4m)\).
Within \(L_m\) more bits an odd output \(p_0\ge3\) occurs,
by correction doubling. It satisfies
\(p_0\le\max(4a,8m)+1\). At increments
\(\operatorname{ord}_m(2)\) its correction stays fixed and the
outputs follow an invertible affine map modulo any prime
factor \(\lambda\) of \(p_0\). The orbit of residue zero has
period at most \(\lambda\). This gives odd composite outputs
at all positive multiples of that period in the progression,
because those outputs exceed \(p_0\).
Thus the first forbidden exponent and all the gaps between
forbidden exponents are bounded by
\[
            2L_m+2+(4a+8m+1)m .
\]
In the integral positive case, use \(p_0=2a+1\) at exponent 1
with affine map \(x\mapsto2x-1\) and the analogous bound
\(2a+2\).

Each distinct \(H\) therefore costs at most
\(40(A+D)^2H^2\) bits including its outgoing step. For the
nonintegral case this follows directly from \(a\le A\),
\(m\le DH\), and \(\log_2(2DH)\le 2DH\); the integral
positive case is smaller. Consecutive distinct \(H\)'s differ
by an odd multiplier of at least three, so the sum of their
squares is at most \(9W^2/8\). Start at the first exponent in
the normalized range and stop at the first exponent at most
\(L+2\). The formal endpoint guarantees the latter exists.
Adding the entry loss of at most \(L\) gives (1).

## Application to complements with fixed low-label contributions

Suppose \(M_0,q,e\) are fixed, ordinary labels are distinct,
and the total core multiplier is at most \(q^e\). Take the
passive group to consist of all external seed components.
Along a sequence, suppose their gain tends to a rational
\(2^cA/D\) with relative error tending to zero, and
the selected seed root tends to infinity. Then \(K_0\to\infty\)
by (2) at the root.

For any \(0<\alpha<1/\sqrt8\), set
\[
 Y=\left\lfloor
 2^{\alpha\sqrt{(\log_2K_0)(\log_2\log_2K_0)}}\right\rfloor .
\]
Either the selected component has a fork with two children
exceeding \(Y\), or it has the exact exceptional shape
described above. To see this, take the largest-child path.
In the absence of such a fork, its side labels are at most \(Y\).
Their disjoint subtrees contain distinct leaves, at most
\(e\) charged and at most \(\pi(\log_2(Y+1))\) neutral,
because each neutral leaf \(2^k-1\) has prime exponent.
Thus \(W\le M_0q^eY^{e+\pi(\log_2(Y+1))}\).
The [elementary prime count](exact-seed-denominator-walk.md)
gives \(W\le K_0^{4\alpha^2+o(1)}\), contradicting (1)
for large \(K_0\).

One situation producing a positive relative error is a passive
group containing a fixed finite set of ordinary vertices,
where all other passive vertex labels tend uniformly to
infinity and these other vertices form a nonempty set.
The fixed vertices supply the rational target. For the
rest, if their minimum label is \(x\), assign each such vertex
to a descendant leaf in the induced subforest on labels at
least \(x\). Original terminal leaves still number at most
\(e+\pi(\log_2(Y+1))\) below any \(Y\). The induced terminal
vertices that were not original leaves need a separate count.
If the fixed set is the whole complement of the vertices
at least \(x\), each newly induced terminal vertex has a
child in the fixed set, so their number is bounded by the
size of that fixed set. The same path cover as in the
[small-gain walk](fermat-neutral-denominator-rescaling.md)
then gives excess gain \(O(1/x)\). The bounded contribution
can therefore contain arbitrarily small leaf labels.

## A simultaneous gain obstruction across different complements

Suppose, in addition to the assumptions above, that a sequence
of packets has exact total gain \(R/(1+2^{-E})\) for a fixed
rational \(R>1\) and \(E\to\infty\). Designate \(k\ge1\)
fixed slots for distinct seed components, with their seed labels
tending to infinity. Assume the combined gain of all components
outside the designated slots tends to one. This includes the case
where their minimum leaf tends to infinity, by the disjoint path
cover. There can be arbitrarily many such other components.

Assume that for each designated component the gain of its full
complement tends to a rational \(2^{c_i}A_i/D_i\) as above.
The component gain thus tends to
\(R_i=R/(2^{c_i}A_i/D_i)\), with \(\prod_iR_i=R\).
For each component use its own passive complement and let \(K_{0,i}\)
be the precision in (1). Put \(T=\min_i K_{0,i}\), which tends to
infinity. If a complement is empty infinitely often, the
[prime-seed fork argument](exact-seed-denominator-walk.md)
applies directly on those packets, with \(T=E\).

For every \(0<\alpha<1/\sqrt8\) and every sufficiently large
packet in the sequence, one designated component contains a
vertex with two ordinary children both exceeding
\[
           2^{\,\alpha\sqrt{(\log_2 T)(\log_2\log_2 T)}}.
\]
If none did, the largest-child walk in each designated component
would have \(W_i\le T^{4\alpha^2+o(1)}\). Since the rational targets
and number of slots are fixed, (1) would simultaneously fail for
all paths. Each path would therefore contain the exceptional
vertex with label \((A_i/H_i)2^{n_i}-1\), where \(n_i>K_i\to\infty\).
All labels off the spine down to this vertex are at most \(A_i\).
The product of their gains comes from a finite set of rational
values. The spine gain tends to one, uniformly as \(n_i\to\infty\),
by geometric growth towards the root, and is strictly greater
than one. Consequently the off-spine gain must eventually equal
the limiting component gain \(R_i\) on every packet where all
designated paths are exceptional. Each of these components then
has gain strictly greater than \(R_i\).
The gain of all components combined exceeds
\(\prod_iR_i=R\), contradicting the exact gain \(R/(1+2^{-E})\).

This uses the sign of the global error and the bounded exceptional
shape rather than an a priori bound on the number of leaves,
roots, or forks. It applies even when all individual approximating
fractions have odd denominator one and are approached from below.

The stabilization step also has an exact finite threshold. Write
\(\Gamma_i\) for the actual component gain, and let the target
component gain \(R_i\) have reduced denominator \(b_i\).
The denominator of an exceptional off-spine gain divides
\(P_i^*=\prod_{p\le A_i}p\), since ordinary labels are distinct.
If \(p_i^*\) is the exceptional endpoint prime, the spine log
gain is at most \(2/(p_i^*-1)\), by doubling of the distance
from 1 at each upward step. For \(p_i^*\ge5\), its gain exceeds
one by at most \(4/(p_i^*-1)\). Hence the off-spine gain \(F_i\)
satisfies
\[
 |F_i-R_i|\le
  |\Gamma_i-R_i|+\frac{4\Gamma_i}{p_i^*-1}.
\]
If this right-hand side is below \(1/(b_iP_i^*)\), then
\(F_i=R_i\) by integer separation. Thus the same mass obstruction
can be used with varying rational targets when their products
are \(R\) and this precision is available at each partition.
