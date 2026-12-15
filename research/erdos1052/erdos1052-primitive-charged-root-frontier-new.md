# Prime-power coverage below the charged seed roots

Fix an odd binary transfer $D>1$, put $J=\Omega(D)$, and let
$B=B(D)$ be the fixed direct-layer term from
erdos1052-charged-layer-determination.md. For a binary exponent $a$,
define

\[
 H=\prod_{v_\ell(a)>v_\ell(B)}\ell^{v_\ell(a)}.          \tag{1}
\]

Thus a full prime-power block is retained when its exponent in $a$
exceeds the fixed exponent available in $B$. The complementary factor
$a/H$ divides $B$, and hence

\[
 H\ge \frac aB.                                         \tag{2}
\]

## Allocating all moving prime-power blocks

Let $U$ be the charged simple seed roots and put

\[
 t_z=\frac{\operatorname{ord}_z(2)}2\qquad(z\in U).
\]

Exact charged-layer recovery gives

\[
 a\mid\operatorname{lcm}\bigl(B,(t_z)_{z\in U}\bigr),
 \qquad |U|\le J.                                       \tag{3}
\]

For every prime $\ell$ occurring in (1), choose a root $z$ with
$v_\ell(t_z)=v_\ell(a)$. Such a root exists by (3), because $B$ does
not contain enough copies of $\ell$; equality follows from $t_z\mid a$.
Assign the block $\ell^{v_\ell(a)}$ to this root. Let $H_z$ be the
product of the blocks assigned to $z$, and discard roots with $H_z=1$.
Then

\[
 \prod_zH_z=H,\qquad H_z\mid t_z,\qquad
 s:=\#\{z:H_z>1\}\le J.                                 \tag{4}
\]

This retains the aggregate information lost by selecting only one root
with $t_z\ge(a/B)^{1/J}$.

## Aggregate first-generation mass

For a selected root write

\[
 z+1=2^{c_z}M_zQ_z,
\]

where $M_z\mid D$ is the repeated output at the root and $Q_z$ is the
product of its immediate simple children. The order congruence in
erdos1052-charged-root-global-new.md, (9a)--(9b), gives, before
replacing the actual $M_z$ by a divisor bound,

\[
 Q_z\ge
 \begin{cases}
 (t_z+1)/M_z,&2\mid t_z,\\
 (t_z+1)/(2M_z),&2\nmid t_z.
 \end{cases}                                            \tag{5}
\]

The selected roots are distinct physical rows. Their root-level
repeated outputs are disjoint parts of the physical binary transfer,
including multiplicity, so

\[
 \prod_zM_z\mid D.                                      \tag{6}
\]

Let $o$ be the number of selected roots for which $t_z$ is odd.
Multiplying (5), using (2), (4), and (6), gives

\[
 \boxed{\quad
 \prod_{H_z>1}Q_z
 \ge \frac{H}{2^o\prod_zM_z}
 \ge \frac{H}{2^oD}
 \ge \frac{a}{B2^oD}
 \ge \frac{a}{B2^JD}.
 \quad}                                                  \tag{7}
\]

Only odd half-orders incur the factor two, so $2^J$ may be replaced by
$2^o$ in the final denominator. The empty selected set causes no
problem: then $H=1$, $a\mid B$, and (7) is the corresponding trivial
empty-product inequality. All children counted in (7) lie
immediately below at most $J$ charged roots, and children of distinct
roots are distinct by the unique-supplier property. Let $N$ be their
total number. If

\[
 a>B2^JD,
\]

then (7) makes their product greater than one, so $N>0$ and some child
is at least

\[
 \left(\frac{a}{B2^JD}\right)^{1/N}.                    \tag{8}
\]

Equivalently, if all these children are at most $Y>1$, then

\[
 N\ge\frac{\log(a/[B2^JD])}{\log Y}                     \tag{9}
\]

whenever the numerator is positive.

There is also a placement restriction. If an odd prime
$\ell\mid H_z$, then $\ell\mid t_z$, so $\ell\nmid M_zQ_z$. The root
cannot directly supply $\ell$. If its complete component supplies a
repeated factor $\ell\mid D$, that payment occurs at a strict
descendant. This is conditional on that component actually supplying
$\ell$: (3) does not allocate the receiving factors of $D$ to the
roots carrying the corresponding exponent blocks.

## Exact limitation

Equation (7) controls a product, not the number of its prime factors,
their individual sizes, or the lengths of the pure paths below them.
The dyadic budget permits $N$ to grow with $a$, in which case (8) can
remain bounded. A large child is no better by itself: its abundance
contribution $1+1/q$ decreases as it grows, and it may begin a long
pure tail before any fixed repeated output is paid.

The fixed-transfer escape dichotomy therefore survives (7). An
unbounded family may have infinitely many limiting Mersenne terminals,
or at least two disjoint infinite pure tails with unbounded shorter
length. The two-chain recurrence model in
erdos1052-fixed-transfer-upper-seed.md likewise shows that abundance
convergence can accommodate two pure tails with the required rational
product. It is not a prime or unitary-perfect-number construction; it
identifies the missing arithmetic implication.

Thus prime-power allocation and exact order recovery yield the linear
localised mass (7), but a global exponent bound still needs a uniform
bound on this first-generation width, a collision or return theorem
for the resulting simple Pratt trees, or a nonvanishing abundance gap
at the strict descendant which pays a fixed repeated factor.
