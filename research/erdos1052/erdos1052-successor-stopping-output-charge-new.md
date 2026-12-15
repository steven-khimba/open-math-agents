# Successor-stopping certificates turn local collisions into an input charge

The omitted-factor calculations for the explicit `257` and `65537` paths are
instances of one finite certificate. A direct recipient of a complete
compressed group is either repeated, in which case it is already boundary
output, or simple, in which case selected factors of its successor continue
the certificate. A branch stops as soon as its successor meets a column
which is already saturated outside the group.

This gives a reusable lower bound for the repeated output of a group without
deciding which of the displayed rows are simple. Combined with the existing
compressed-group size estimate, the same certificate gives an effective
lower bound for the source's exterior valuation.

## The finite stopping lemma

Let `G` be the complete compressed group of a repeated origin `s^e` in a
unitary perfect number. Let `B` be a set of physical bases outside `G` whose
columns are already completely filled by a fixed **reserved ledger** of
transfer occurrences disjoint from the certificate. The reserved transfers
may come from outside `G` or from separately reserved rows of `G`; only
occurrence-disjointness matters.
Write `O_G` for the product, with valuation multiplicity, which `G` supplies
to repeated bases other than `s`.

Here `G` means the origin together with its assigned simple-descendant
forest. A displayed recipient prime is therefore not assumed in advance to
belong to `G`: if its physical row is simple it joins that forest, while if
its row is repeated the incoming occurrence is boundary output and the
certificate stops there.

A **certificate tree** is a finite rooted tree whose vertices are labelled by
odd primes outside `B` and different from `s`. Its root is a selected
odd-prime occurrence in the successor of a physical row of `G`. At an
internal vertex labelled `p`, every
selected child occurrence labelled `q` satisfies

\[
 q\mid p+1,
\]

and its multiplicity is no greater than `v_q(p+1)`. Children not selected
for the certificate are discarded. At a leaf labelled `p`, require

\[
 \gcd\left(p+1,\prod_{b\in B}b\right)>1.             \tag{1}
\]

Thus a leaf cannot be simple: its successor would send another copy into an
already full column.

Different trees have distinct roots and distinct internal labels, and no
internal label occurs as a leaf. They may share leaf labels. Each selected
edge occurrence must be a distinct occurrence in a successor factorisation.
These conditions make the displayed branches coexist: before stopping they
use different physical simple rows, while a shared leaf records several
incoming occurrences to the same repeated column. They also exclude counting
an ancestor again as a descendant or counting source self-return as boundary
output.

Define the stopping charge recursively. For a leaf put `L(p)=p`. For an
internal vertex put

\[
 L(p)=\min\left(p,\prod_{q\text{ selected child}}
                         L(q)^{m_{pq}}\right),        \tag{2}
\]

where `m_pq` is the selected edge multiplicity. If the roots are `r_i`,
with selected direct multiplicities `a_i`, put

\[
 L(\mathcal F)=\prod_i L(r_i)^{a_i}.                 \tag{3}
\]

Then the selected transfers force

\[
 \boxed{O_G\ge L(\mathcal F).}                       \tag{4}
\]

To prove (4), start at every selected root occurrence. If its physical row is
repeated, stop there; its incoming occurrence contributes that prime to
`O_G`. If it is simple, follow all selected child occurrences. Continue until
a repeated vertex is reached. Every branch stops because a leaf is forced
repeated by (1). At any internal vertex the two possibilities give
respectively the two arguments of the minimum in (2). Induction from the
leaves bounds the product of stopping factors below by the root charge.

If two branches both reach the same leaf, that base receives two distinct
incoming copies from `G`. A simple column has capacity one, so the leaf is
repeated and `O_G` contains the prime with the sum of those transfer
multiplicities. If a branch stops earlier, its own stopping factor replaces
that leaf charge through the minimum in (2). Thus shared leaves are counted
with multiplicity rather than collapsed, without assuming that every branch
reaches them. The distinct-occurrence condition prevents counting one
physical transfer twice. Likewise, a root selected with multiplicity greater
than one is necessarily repeated and contributes its full selected
multiplicity.

More generally, suppose an already established part `O_0` of the group
output uses transfer occurrences disjoint from the certificate. The same
argument gives

\[
 O_G\ge O_0L(\mathcal F).                            \tag{5}
\]

This remains true if the two parts use the same repeated base, provided their
transfer occurrences are distinct: repeated-column valuations add.

## Exterior-input consequence

Let

\[
 H=e-V_{s,s}
\]

be the valuation entering the source column from outside its complete group.
The established size estimate is

\[
 e<3H\frac{s^H}{O_G}.                               \tag{6}
\]

For a stopping certificate define

\[
 H_0=\min\{H\ge1:eO_0L(\mathcal F)<3Hs^H\}.         \tag{7}
\]

Equations (5)--(6) imply

\[
 \boxed{H\ge H_0}.                                  \tag{8}
\]

This is the structural conclusion. Any finite collection of direct
recipient factors and compatible successor branches gives a certified input
charge; no choice between simple and repeated rows is required. Adding a
selected child to an internal certificate, or adding a transfer-disjoint
root, cannot decrease the charge after taking the minima in (2).

The theorem does not make `H_0` grow with `e` by itself. A uniform exponent
bound would require a family of certificates whose stopping charge grows
sufficiently with the source exponent, or a separate bound on the self-return
`V_{s,s}`.

### Direct collision-radical corollary

One useful special case needs no successor tree. Let `Q` be any finite set of
distinct prime divisors of `s^e+1`, excluding `s` and the bases in `B`, such
that

\[
 \gcd(q+1,\prod_{b\in B}b)>1\qquad(q\in Q).          \tag{9}
\]

Assume the selected direct occurrences and `O_0` occurrences are disjoint.
Each one-node tree is then a stopping certificate, so

\[
 O_G\ge O_0\prod_{q\in Q}q.                         \tag{10}
\]

Consequently `H` is at least the first positive integer satisfying

\[
 eO_0\prod_{q\in Q}q<3Hs^H.                         \tag{11}
\]

This isolates the missing asymptotic input: a sufficiently large
collision-radical among the prime factors of `s^e+1` would force large
exterior valuation. The present work certifies such radicals only at the two
explicit exponents; it does not prove their uniform growth.

## The two explicit Fermat paths

Take `B={3,5,17}` and `O_0=3^5*29=7047`, the output already sent into the
disjoint reciprocal component by the separate path row `225503`, since
`225503+1=2^5*3^5*29`. This application assumes the **exact all-simple
path** from the earlier certificate: the physical rows at
`58652428033,127,230915071,225503` have exponent one and are assigned to the
Fermat-source group. Under that hypothesis the `225503` transfer really is
part of `O_G`. If any of those rows is repeated, this particular application
of (5) does not apply; an earlier repeated stopping factor gives a different
alternative which is not claimed here.

The certificate roots are direct factors of the
Fermat-source successor, and every selected descendant edge has an origin
different from `225503`; hence these transfers are occurrence-disjoint from
the `O_0` transfer. The roots and selected successor trees in
[`erdos1052-fermat-path-omitted-factor-charge-new.md`](erdos1052-fermat-path-omitted-factor-charge-new.md)
form compatible stopping certificates. In particular, the two `257` branches
through distinct parents `23041` and `24882848257` share the leaf `41`. Their
two distinct incoming occurrences certify `41^2`, illustrating why shared
leaves retain multiplicity.

The generic replay computes the recursive charges and threshold (7), giving

\[
 H_{257}\ge27,
 \qquad
 H_{65537}\ge12.                                    \tag{12}
\]

These are arithmetic certificates conditional on a hypothetical unitary
perfect number containing that exact all-simple path. The displayed trees do
not construct such a number, and the theorem makes no claim for a completion
where an intermediate path row is repeated. It leaves the source self-return,
omitted seed factors and undisplayed successor factors unresolved.

[`erdos1052-successor-stopping-output-charge-replay.py`](erdos1052-successor-stopping-output-charge-replay.py)
checks the certificate-tree rules, all selected factorizations, direct
divisibilities, overlap restrictions, shared-leaf multiplicity and the exact
thresholds in (9).
