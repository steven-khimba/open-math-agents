# Binary defect bounds the leaves and the maximal unit runs

Let

\[
 S=2^a+1
\]

be the binary seed of a unitary perfect number, and let `F` be its finite
canonical simple binary forest, stopped at repeated odd bases.  Put

\[
 V=|F|,
 \qquad C=\sum_{p\in F}v_2(p+1),                    \tag{1}
\]

and let `D` be the complete odd transfer from the binary group to repeated
odd bases.  Write

\[
 b=\lceil\log_2D\rceil,
 \qquad J=\Omega(D),
 \qquad \Delta=a+1-V.                               \tag{2}
\]

The exact residual dyadic balance gives

\[
 a+1=C+b.
\]

Consequently, if

\[
 E=C-V=\sum_{p\in F}\bigl(v_2(p+1)-1\bigr),
\]

then

\[
 \boxed{\Delta=E+b.}                                \tag{3}
\]

This note proves two elementary consequences:

\[
 \boxed{W\le\Delta}                                 \tag{4}
\]

for the width `W` of `F`, and at most `2Delta` maximal runs on which every
row is cost-one, unary and uncharged.  No fixed-support theorem or
`S`-unit equation is used.

## Every leaf spends one unit of defect

The width of a finite rooted forest under ancestry equals its number of
leaves.  Indeed the leaves form an antichain, and incomparable vertices
have distinct leaf descendants.

Split the leaves of `F` into charged and uncharged leaves.  A charged leaf
supplies at least one repeated-prime valuation unit.  Hence the number of
charged leaves is at most `J`.  Since every prime factor of the odd integer
`D` is at least three,

\[
 J\log_2 3\le\log_2D\le b,
 \qquad J\le b,                                     \tag{5}
\]

where both sides are zero when `D=1`.

An uncharged leaf `p` has no odd factor in `p+1`, so

\[
 p+1=2^c.
\]

Here `c>=2`, since `c=1` would give `p=1`.  Thus this row contributes at
least one to `E`.  Distinct uncharged leaves are distinct rows, so their
number is at most `E`.  The total number of leaves is therefore at most

\[
 J+E\le b+E=\Delta,
\]

which proves (4).  In particular, if `F` is nonempty then `Delta>=1`.
If `F` is empty, then `V=0` and `Delta=a+1>=2`, so `Delta>=1` holds in all
cases with `a>=1`.

As a first consequence, the standard leaf path cover gives a directed path
of length at least

\[
 \frac{V}{W}\ge\frac{a+1-\Delta}{\Delta}             \tag{6}
\]

whenever `F` is nonempty.  This path need not be unary or uncharged.

## Exceptional rows are controlled by the defect

Call a row *unit ordinary* when it has dyadic cost one, exactly one simple
child, and no repeated odd output.  All other rows are called exceptional.

Let `M` be the number of uncharged Mersenne-prime leaves and let

\[
 B=\sum_{p\in F:\,\Omega_o(p+1)>0}
      \bigl(\Omega_o(p+1)-1\bigr)                   \tag{7}
\]

be the branching excess.  The exact Pratt identity gives

\[
 J=\Omega_o(S)-M+B,
 \qquad B\le J+M.                                   \tag{8}
\]

Every Mersenne-prime leaf has dyadic cost at least two, so

\[
 M\le E.                                             \tag{9}
\]

At most `J` rows have repeated output, at most `B` uncharged rows fork,
and the uncharged leaves are the `M` Mersenne rows.  Thus the number of
nonordinary rows is at most

\[
 J+B+M\le2J+2M.                                     \tag{10}
\]

Let `h` be the number of additional ordinary rows of cost greater than one.
The Mersenne leaves and these rows are disjoint, and each contributes at
least one unit to `E`; hence `M+h<=E`. Therefore the total number `H` of
exceptional rows satisfies

\[
 H\le J+B+M+h
 \le2J+2M+h
 \le2J+2E
 \le2\Delta.                                        \tag{11}
\]

The count allows overlaps in the first two bounds; these can only make the
upper bound safer.

## Sink injection for maximal unit runs

Delete the exceptional rows.  The remaining unit-ordinary rows form
vertex-disjoint directed paths.  Consider one maximal such path and its
bottom row `p`.  Because `p` is ordinary, it has a unique simple child
`q` in `F`.  Maximality says that `q` is exceptional.  Different paths
have different children `q`, since a simple prime column has a unique
physical supplier.  Consequently the map

\[
 \{\text{maximal unit runs}\}\longrightarrow
 \{\text{exceptional rows}\},
 \qquad \text{run}\longmapsto q,
\]

is injective.  The number of maximal unit runs is therefore at most

\[
 \boxed{H\le2\Delta.}                               \tag{12}
\]

At least

\[
 G=V-H\ge a+1-3\Delta                               \tag{13}
\]

unit-ordinary rows remain.  If the right side is positive, there is at
least one maximal unit run.  Since `Delta>=1`, averaging (12)--(13) gives
a run of length `L` satisfying

\[
 \boxed{
 L\ge\frac{a+1-3\Delta}{2\Delta}.
 }                                                     \tag{14}
\]

More precisely, one may take the ceiling of `G/H`; equation (14) is the
weaker real-valued form. When `a+1<=3Delta`, the displayed lower bound is
nonpositive and is only vacuous; it does not assert that a unit run exists.
When `Delta=o(a)`, it gives

\[
 L\gg\frac a\Delta\longrightarrow\infty.           \tag{15}
\]

The sink injection is the reason no separate `a/log a` seed-root term or
`sqrt(a)` Mersenne term appears in (12)--(15).  Endpoints of different
unit runs are distinct, but they need not be incomparable: several runs
may occur on one root-to-leaf branch, separated by exceptional rows.
Therefore a single global factorial product bound for all run endpoints
does not follow from distinctness alone.

