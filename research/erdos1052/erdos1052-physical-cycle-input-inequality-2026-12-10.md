# A width-independent input inequality for physical cycles

This note isolates a graph inequality that does not use a fixed-width
enumeration.  It applies directly to the open width-nine branch in which the
least repeated origin reaches the other repeated origin, provided the latter
also returns, and it gives a general obstruction to long unary strongly
connected components.

## The physical-cycle inequality

Let a simple directed cycle in the actual odd-payment graph pass through
repeated rows

\[
 p_1^{e_1},\ldots,p_r^{e_r}.
\]

Between consecutive repeated rows it may pass through simple prime rows.  If
the last supplier before the row at `p_i` pays `p_i^{h_i}`, retain the whole
valuation from that supplier, so `1 <= h_i <= e_i`.  Let `C` be the set of
physical source rows on the cycle, put `c_x=v_2(x+1)`, and write
`L=|C|`, `K_C=sum c_x`, and `A_C=prod(1+1/x)`.  Then

\[
 \boxed{
 \prod_{i=1}^r p_i^{e_i-h_i}
 \ \ge\ \frac{2^{K_C}}{A_C}
 \ \ge\ \prod_{x\in C}\frac{2x}{x+1}
 \ \ge\ \left(\frac32\right)^L . }
 \tag{1}
\]

Indeed, if an odd row `x` supplies the next simple row `y`, then

\[
 2^{c_x}y\le x+1,
\]

and if it is the terminal supplier of `p_i^{h_i}`, then

\[
 2^{c_x}p_i^{h_i}\le x+1.
\]

Multiply these inequalities around the cycle.  Every intermediate simple
prime cancels, leaving the first inequality in (1).  The next uses
`c_x >= 1`, and the last uses `x >= 3`.  Branching in `x+1` only makes the
inequalities stricter.

The same multiplication before closing the cycle gives the useful one-way
form.  If a path of `ell` physical edges starts at `p^e`, has simple internal
rows `x_1,...,x_{ell-1}`, total dyadic cost `K_P`, path abundance `A_P`, and
its last row supplies `q^h`, then

\[
 q^h\le p^e A_P2^{-K_P}
      \le (2/3)^\ell p^e.                         \tag{2}
\]

Thus the least-origin-reaches-other branch always has an exact height loss,
even when there is no return path.  In particular a full-column path has
`f log q <= e log p - ell log(3/2)`.  This alone does not bound `q`, because
the exponent `e` at the bounded least base may grow.

The left side is the **cycle-complement product**: it is the part of the
repeated-column demand not paid by the selected cycle edges.  Other internal
suppliers may pay it, so it must not be called exterior input without an
extra hypothesis.

## Unary SCC consequence

Suppose a terminal strongly connected component of the physical graph has
exactly one odd recipient base from every row.  Its internal graph is a
single directed cycle.  Simple columns are paid in full internally, while
the deficits `e_i-h_i` at the repeated columns must all enter from outside
the component.  If `I` is its exterior odd input product, (1) gives

\[
 I\ge \prod_{x\in C}\frac{2x}{x+1}
   \ge (3/2)^L,
 \qquad
 L\le \frac{\log I}{\log(3/2)}.                 \tag{3}
\]

Thus an unbounded unary SCC needs exponentially growing exterior odd input.
Equivalently, if the exterior input is bounded, its physical width is bounded
without fixing that width in advance.  This does not control components with
chords or branching, and it does not bound a binary transfer that is itself
allowed to grow.

In fact unary means equality in the stronger part of (1):

\[
 I=2^{K_C}/A_C.
\]

The exponential statement is its cost-free consequence.

The constant is attained by genuine local prime-power ledgers.  The familiar
cycle

\[
 9\longrightarrow5\longrightarrow3
\]

has exterior input `3` and

\[
 \frac{18}{10}\frac{10}{6}=3.
\]

The two-repeat local component

\[
 25\longrightarrow13\longrightarrow7^2
 \longrightarrow5^2
\]

means `25+1=2*13`, `13+1=2*7`, and `49+1=2*5^2`.
It needs one exterior copy of 7, and again equality holds:

\[
 \frac{50}{26}\frac{26}{14}\frac{98}{50}=7.
\]

These are local arithmetic components, not asserted unitary-perfect
completions.

## The two-repeat width-nine branch

Assume the least repeated origin reaches the other repeated origin and that
the other returns.  Choose a simple physical cycle through the two repeated
rows.  Such a cycle exists here because the internal vertices of the two
opposing paths are simple: their unique-supplier property prevents the paths
from merging before an endpoint.  If the cycle contains `k` simple rows,
then `0 <= k <= 3`.  Distinct physical rows have distinct prime bases.  Since
`2x/(x+1)` increases with `x`, and the extra ratio

\[
 \frac{2p^2/(p^2+1)}{2p/(p+1)}
   =\frac{p(p+1)}{p^2+1}
\]

decreases for `p >= 3`, the smallest product is obtained by taking the first
`k+2` odd primes, making the largest two bases repeated squares, and making
the remaining bases simple.  Consequently:

| simple rows `k` | exact lower bound before integrality | cycle-complement product |
|---:|---:|---:|
| 0 | `45/13` | at least `5` |
| 1 | `147/26` | at least `7` |
| 2 | `5929/610` | at least `11` |
| 3 | `143143/8296` | at least `19` |

The last column uses that the complement product is an odd integer.  The
`k=1` bound is sharp in the `25,13,49` component above.

This gives a precise dichotomy for the unresolved mutual-reach branch.  A
cycle using all three simple fixed rows either has another internal supplier
into one of its repeated columns, or its exterior odd input product is at
least 19.  For shorter cycles the corresponding thresholds are in the table.
It does not exclude the branch: the existing width-nine replay already forces
a much larger total fixed input in surviving cases, and additional internal
edges can pay the complement.  Its useful content is that every escape is now
explicitly a branching/chord escape or an exponentially funded unary cycle,
rather than an unconstrained SCC.

If the selected cycle uses all five fixed rows, the stronger inequality also
gives `J >= 2^{C_S}/A_S = D_S`.  Equality holds precisely when there is no
unselected internal odd output.  This is consistent with, but weaker than,
the existing exact exclusion `D_S <= 1023`; it is not a new numerical
exclusion of the surviving fixed sets.

The companion replay
[`erdos1052-physical-cycle-input-inequality-replay.py`](erdos1052-physical-cycle-input-inequality-replay.py)
checks the exact controls and exhaustively recovers the four sharp universal
minima over a larger finite prime range.
