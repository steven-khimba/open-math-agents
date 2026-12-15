# A branchwise defect tower for the binary forest

Let

\[
 S=2^a+1
\]

be the binary seed of a unitary perfect number, and let `F` be its finite
canonical simple binary forest, stopped at repeated odd bases.  Write

\[
 V=|F|,
 \qquad C=\sum_{p\in F}v_2(p+1),                    \tag{1}
\]

and let `D=D_0D_1` be the complete odd transfer to repeated bases, split
into its direct seed part and the part supplied by simple rows.  Put

\[
 b=\lceil\log_2D\rceil,
 \qquad E=C-V,
 \qquad \Delta=a+1-V.                               \tag{2}
\]

The exact residual dyadic balance gives

\[
 \boxed{\Delta=E+b.}                                \tag{3}
\]

This note proves an explicit elementary bound for `a` in terms of its
binary-forest defect `Delta`.  No fixed-support theorem or `S`-unit equation
is used.

Define the iterated logarithm by

\[
 \log_2^*x=\min\{n\ge0:\log_2^{\circ n}x\le1\}.
\]

Then

\[
 \boxed{
 \log_2^*a
 \le \Delta+1+\log_2^*\!\bigl(4(\Delta+1)\bigr).
 }                                                     \tag{4}
\]

The main point is that the number of exceptional rows on one branch is at
most `Delta`, even though the total number of exceptional rows in the whole
forest can be larger.

## Leaves and local multipliers

Call a row *unit ordinary* when it has dyadic cost one, exactly one simple
child, and no repeated odd output.  All other rows are exceptional.

Let

\[
 J_1=\Omega(D_1)
\]

be the number of indirect repeated-prime valuation units.  Since every
odd prime is at least three,

\[
 J_1\le\frac{\log_2D_1}{\log_2 3}\le b.             \tag{5}
\]

Every leaf of `F` either has repeated output, consuming at least one of
these `J_1` units, or is uncharged.  An uncharged leaf `p` satisfies
`p+1=2^c` with `c>=2`, and hence consumes at least one of the `E` dyadic
excess units.  Distinct leaves consume distinct physical units.  Therefore
the width `W`, which equals the number of leaves, satisfies

\[
 W\le E+J_1\le\Delta.                               \tag{6}
\]

Thus `Delta>=1` whenever `F` is nonempty.  The empty forest is treated
separately below.

In particular every row has at most `Delta` simple children; the weaker
bound `Delta+1` will be used below.

For a simple row `p`, write

\[
 p+1=A_p\prod_{w\text{ simple child}}w,
 \qquad
 A_p=2^{c_p}m_p,                                    \tag{7}
\]

where `m_p` is its repeated-prime output, including multiplicity.  Since
`m_p|D`,

\[
 \log_2A_p
 =1+(c_p-1)+\log_2m_p
 \le1+E+b=\Delta+1.
\]

Thus every local multiplier satisfies

\[
 \boxed{A_p\le2^{\Delta+1}.}                        \tag{8}
\]

The combined use of `E+b=Delta` in (8) is important: separately maximizing
the dyadic and odd parts would give a weaker estimate.

## At most `Delta` exceptional rows on one branch

Fix a root-to-leaf path in `F`.  We assign a distinct physical defect unit
to every exceptional row on this path.

* If the row has dyadic cost greater than one, assign one of its own
  `c_p-1` contributions to `E`.
* If it has cost one and repeated output, assign one of its own valuation
  units in `D_1`.
* The remaining possibility is a cost-one, uncharged fork.  A cost-one,
  uncharged leaf would give `p+1=2` and is impossible.  At the fork, choose
  a child not belonging to the fixed path and then choose a leaf in that
  child's finite subtree.  If this leaf is charged, assign one of its own
  indirect repeated valuation units.  If it is uncharged, it has dyadic
  cost at least two, so assign one of its own excess-cost units.

The off-path subtrees chosen at different forks on the fixed path are
pairwise disjoint: the later fork lies in the continuing path-child
subtree of every earlier fork.  They are also disjoint from the path
itself.  Hence all selected leaf rows are distinct, and none coincides with
a row already charged on the path.  Choosing one actual unit at each row
makes the assignment injective even when several rows pay the same repeated
prime.  It follows that the number of exceptional rows on any root-to-leaf
path is at most

\[
 E+J_1\le\Delta.                                    \tag{9}
\]

This branchwise injection is stronger for the height calculation than a
bound on the total number of exceptional rows.

## Compressing the unit runs

A run of `L` unit-ordinary rows ending at a simple prime `z` has successive
ancestors

\[
 u_k=2^k(z-1)+1\qquad(1\le k\le L).
\]

At `k=ord_z(2)`, this is a larger multiple of `z`, and therefore cannot be
prime.  Consequently

\[
 L<\operatorname{ord}_z(2)\le z-1,
 \qquad u_L<2^{2z}.                                  \tag{10}
\]

Contract every maximal unit run.  The remaining vertices are the
exceptional rows.  A compressed edge from an exceptional parent `p` to an
exceptional descendant `z` means that the corresponding immediate simple
child of `p` is either `z` itself or is the top of a unit run ending at
`z`.  Every branch ends at an exceptional row, because a unit-ordinary row
is not a leaf.  By (9), the compressed forest has height at most

\[
 K=\Delta.                                           \tag{11}
\]

Define

\[
 X_0=2^{\Delta+1},
 \qquad
 X_{i+1}=2^{\Delta+1+2(\Delta+1)X_i}.                \tag{12}
\]

An exceptional compressed leaf has no simple children, so it equals
`A_p-1<X_0`.  Suppose every exceptional compressed child `z` of `p` is at
most `X_i`.  By (10), the actual immediate child of `p` on that compressed
edge is less than `2^{2X_i}`.  Equation (7), the degree bound and (8) then
give

\[
 p<2^{\Delta+1}\bigl(2^{2X_i}\bigr)^{\Delta+1}
   =X_{i+1}.                                         \tag{13}
\]

Bottom-up induction over at most `K` exceptional levels shows that every
exceptional row is at most `X_K`.  A simple seed root which is not
exceptional lies at the top of a unit run ending at an exceptional row, so
every simple seed root is less than

\[
 2^{2X_K}.                                           \tag{14}
\]

## Scaling away the polynomial factors

Set

\[
 Z_i=6(\Delta+1)X_i.
\]

Because `X_i>=1`,

\[
 \Delta+1+2(\Delta+1)X_i
 \le3(\Delta+1)X_i=\frac{Z_i}{2}.
\]

Also `3(Delta+1)>=log_2(6(Delta+1))` for `Delta>=1`.  Therefore

\[
 Z_{i+1}
 \le6(\Delta+1)2^{Z_i/2}
 \le2^{Z_i}.                                         \tag{15}
\]

The number of simple seed roots is at most the number of leaves, hence at
most `Delta`.  The direct repeated seed factor `D_0` has logarithmic size
at most `b<=Delta`.  Using (14) in

\[
 2^a+1=D_0\prod_{p\text{ simple seed root}}p
\]

gives, when `F` is nonempty,

\[
 a<\log_2(2^a+1)
 <\Delta+2\Delta X_K
 <Z_K.                                                \tag{16}
\]

If `F` is empty, the same seed identity is `2^a+1=D_0`, so

\[
 a<\log_2D_0\le b=\Delta;                            \tag{17}
\]

this case is already stronger than the claimed result and does not use the
recursion.  Thus there is no empty-forest edge case hidden in (16).

For nonempty `F`, equations (11), (15)--(16) give

\[
 \log_2^*a\le\log_2^*Z_K
 \le K+\log_2^*Z_0.
\]

Finally,

\[
 \log_2Z_0
 =\Delta+1+\log_2\bigl(6(\Delta+1)\bigr)
 \le4(\Delta+1),
\]

so

\[
 \log_2^*Z_0
 \le1+\log_2^*\!\bigl(4(\Delta+1)\bigr).
\]

Substitution of `K=Delta` proves (4).

## Scope

Equation (4) is a finite elementary bound for `a` once `Delta` is fixed.
Equivalently it forces

\[
 \Delta\ge\log_2^*a-O(\log_2^*\log_2^*a)
\]

along any sequence with `a` unbounded.  It does **not** give an absolute
bound on `Delta`, nor does it bound the ratio `Delta/a`; both parameters
may grow.  The result narrows the near-saturated escape but does not by
itself solve the remaining unitary-perfect-number branch.

