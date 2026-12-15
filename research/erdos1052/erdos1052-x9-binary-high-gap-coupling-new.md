# Coupled binary and high-core gaps in the odd simple-five phase

Consider the odd simple-five case of the exact threshold-nine
classification:

\[
 R=\{3^2,5\},\qquad (I_R,O_R,C_R,A_R)=(3,1,2,4/3),
\]

with odd binary exponent `a`.  Then `3` is the direct residual seed
factor, no odd row outside `R` supplies `3` or `5`, and the remaining
stopped system is a downstream-closed high core.  This note couples the
integer gaps on the two sides of that core.

If the high core is nonempty, its dyadic cost is at least seven.  More
precisely, if `B` is the cost of the binary simple forest and `U` is the
cost of the high core, then

\[
 \boxed{B+U=a-1,\qquad U\ge7.}                       \tag{1}
\]

The gap coupling also forces a quantitatively small row in the binary
forest whenever `B>0`.  This does not bound `a`: the resulting row bound
is exponential in `a-B`, and the high core may still contain an
unrestricted repeated cycle.

## The exact coupled-gap identity

Put

\[
 S=\frac{2^a+1}{3}.
\]

Let `D` be the complete transfer from the binary origin and its simple
forest to repeated rows of the high core, after removing the direct copy
of `3`.  Let `A_F,A_U` be the abundances of the binary simple forest and
the high core.  Their exact cuts are

\[
 SA_F=2^B D,
 \qquad
 DA_U=2^U.                                            \tag{2}
\]

The second cut has no odd exterior output.  The two residual rows spend
two of the `a+1` odd-row dyadic units, proving `B+U=a-1`.

Define the nonnegative binary gap and the positive high-core gap by

\[
 \delta=2^B D-S=S(A_F-1),
 \qquad
 \varepsilon=2^U-D=D(A_U-1).                         \tag{3}
\]

When the binary forest is empty, `B=0` and `delta=0`.  When it is
nonempty, `B>0` and `delta>0`.  Direct substitution into (3) gives the
exact identity

\[
 \boxed{
  2^B\varepsilon+\delta
   =2^{a-1}-S
   =\frac{2^{a-1}-1}{3}.}
                                                               \tag{4}
\]

For `B>0`, reduction of the first equation in (3) modulo `2^B` gives

\[
 \delta\equiv-3^{-1}\pmod {2^B},                    \tag{5}
\]

because `B<a` and `3S=2^a+1`.  The least positive residue is explicit:

\[
 r_B=
 \begin{cases}
  (2^B-1)/3,&B\text{ even},\\[3pt]
  (2^{B+1}-1)/3,&B\text{ odd}.
 \end{cases}                                         \tag{6}
\]

Thus `delta>=r_B`.  Since `U=a-1-B`, equations (4)--(6) imply

\[
 \varepsilon\le
 \begin{cases}
  (2^U-1)/3,&B\text{ even},\\[3pt]
  (2^U-2)/3,&B\text{ odd}.
 \end{cases}                                         \tag{7}
\]

These are restrictions on the actual integer cut gaps, not just on the
real abundances.

## A low binary row when the forest is present

Assume `B>0`, and let `x_0` be the least physical row in the binary
simple forest.  The forest has at most `B` rows.  Also

\[
 \frac{A_F-1}{A_F}
 =1-\prod_{x\in F}\frac{x}{x+1}
 <\sum_{x\in F}\frac1x
 \le\frac{B}{x_0}.                                   \tag{8}
\]

Since `A_F<2`, equations (3), (6), and (8) give

\[
 x_0<\frac{2BS}{\delta}\le\frac{2BS}{r_B}.
\]

Equivalently,

\[
 \boxed{
 x_0<
 \begin{cases}
  \displaystyle\frac{2B(2^a+1)}{2^B-1},&B\text{ even},\\[8pt]
  \displaystyle\frac{2B(2^a+1)}{2^{B+1}-1},&B\text{ odd}.
 \end{cases}}                                        \tag{9}
\]

Thus a near-saturated binary forest cannot consist entirely of enormous
rows.  The estimate is only `O(B 2^(a-B))`, so it is not a uniform bound
when `a-B` grows.

## The closed high core costs at least seven

The high core is a nonempty finite set of genuine odd prime-power rows.
It has no odd output, and its exterior input `D` is supported on repeated
bases in the core.  Moreover none of its physical bases is `3` or `5`:
those bases already occur in the residual pair.

For a fixed core cost `C`, its exact cut has the form

\[
 D\prod_{x\in U}(x+1)=2^C\prod_{x\in U}x,
 \qquad 2^{C-1}<D<2^C.                               \tag{10}
\]

The exact row recursion in
[`erdos1052-scc-cost-search.py`](erdos1052-scc-cost-search.py) enumerates
every prime-power row set satisfying (10), while already requiring every
prime factor of `D` to be the base of a repeated row.  This necessary
input-support condition is imposed before any strong-connectivity test.
For costs one through six, the respective numbers of exact row sets are

\[
 0,1,2,3,6,1.                                        \tag{11}
\]

None of the thirteen resulting candidates avoids both bases `3` and `5`.
Consequently the stopped high core cannot have cost at most six, proving
the second assertion in (1).

This finite step does not assume that the core is strongly connected.
The input-support test and (10) already give exact balance at every simple
column; the enumeration is over the whole closed row set.  Factorisation
and primality checks are fail-closed below `2^64`.

## Scope

The argument applies to the odd `R={3^2,5}` phase.  If the high core is
empty, the existing transfer-three classification gives `90`; the gap
`epsilon` is then zero and the lower-cost conclusion is not invoked.

The constant saving `U>=7`, the residue gap (6), and the low-row bound
(9) do not yield a uniform bound on `a`.  A high core of cost at least
seven may contain arbitrarily complicated condensation and repeated-cycle
structure in the present theory.  The result instead removes every
low-cost closed-core escape and ties any surviving core to the exact
binary gap through (4).

[`erdos1052-x9-binary-high-gap-coupling-replay.py`](erdos1052-x9-binary-high-gap-coupling-replay.py)
checks the complete cost-at-most-six enumeration and its input-support and
base-avoidance tests.
