# An explicit tower bound from the binary-forest row defect

Let

\[
 N=2^a\prod_{p\text{ odd}}p^{e_p}
\]

be unitary perfect with \(a\ge1\), and let \(F\) be its actual simple binary forest,
stopped at repeated odd bases. Put

\[
 V=|F|,
 \qquad
 \Delta=a+1-V.                                       \tag{1}
\]

This note gives an elementary explicit upper bound for \(a\) in terms of
\(\Delta\). In particular, with base-two iterated logarithm as defined
below,

\[
 \boxed{\log_2^*a\le5\Delta+3.}                     \tag{2}
\]

Equivalently,

\[
 \boxed{\Delta\ge\frac{\log_2^*a-3}{5}.}            \tag{3}
\]

The bound is extremely weak numerically, but it is uniform in the repeated
support, exterior width, and full forest topology. It does not prove a
uniform bound for \(a\), because its right side permits \(\Delta\) to grow.
The later `erdos1052-defect-branchwise-tower-new.md` improves (2) by
charging exceptional rows along each branch instead of counting them
globally.

## The exact defect budget

Let \(D\) be the total odd transfer from the binary group to repeated odd
bases. Write

\[
 C=\sum_{x\in F}v_2(x+1),
 \qquad
 E=C-V,
 \qquad
 b=\lceil\log_2D\rceil,                              \tag{4}
\]

where \(b=0\) when \(D=1\). The exact binary dyadic balance gives

\[
 a+1=C+b,
 \qquad
 \boxed{\Delta=E+b.}                                 \tag{5}
\]

Let \(J=\Omega(D)\), let \(M\) be the number of Mersenne-prime rows in
\(F\), and let \(B\) be the odd branching excess of the forest. Since
\(D\ge3^J\),

\[
 J\le b.                                             \tag{6}
\]

Every Mersenne row has dyadic cost at least two, and therefore contributes
at least one to \(E\). If \(h\) is the number of ordinary rows of dyadic
cost at least two, these rows are disjoint from the Mersenne rows and

\[
 M+h\le E.                                           \tag{7}
\]

The exact Pratt identity gives

\[
 B=J+M-\Omega_o(2^a+1)\le J+M.                      \tag{8}
\]

Call a row *ordinary* when it has exactly one simple child and no repeated
odd output. The nonordinary rows consist of charged rows, uncharged forks,
and uncharged leaves. There are at most \(J\) charged rows, at most \(B\)
uncharged forks, and exactly \(M\) uncharged leaves. After also including
the \(h\) high-cost ordinary rows, the number \(H\) of exceptional rows
satisfies

\[
 \begin{aligned}
 H&\le J+B+M+h\\
  &\le2J+2M+h\\
  &\le2b+2E
   =2\Delta.                                         \tag{9}
 \end{aligned}
\]

In the last line, use \(J\le b\), \(M\le E\), and \(M+h\le E\).

Every leaf is either charged or Mersenne, so the number \(W\) of leaves
and the number \(r\) of simple seed roots satisfy

\[
 r\le W\le J+M\le\Delta.                            \tag{10}
\]

The empty forest is treated separately below. For a nonempty forest,
\(\Delta\ge1\): if \(\Delta=0\), then \(E=b=0\), so \(D=1\) and every
row has cost one, but a finite forest must have a leaf, which would then
satisfy \(x+1=2\), impossible for an odd prime row.

## Local size and the free-run bound

For a row \(y\), let \(s_y\) be its number of simple children, and write

\[
 y+1=A_y\prod_{z\text{ simple child}}z,
 \qquad
 A_y=2^{c_y}M_y,                                     \tag{11}
\]

where \(c_y=v_2(y+1)\) and \(M_y\) is the full repeated-output packet at
that row. Since \(c_y-1\le E\), \(M_y\mid D\), and \(D\le2^b\),

\[
 \boxed{A_y\le2^{E+1}D\le2^{\Delta+1}.}             \tag{12}
\]

The maximum simple-child outdegree is at most \(\Delta+1\). Indeed, at a
charged row the local contribution to \(B\) is at least \(s_y\), while at
an uncharged fork it is \(s_y-1\). Equations (5)--(8) give

\[
 \boxed{s_y\le\Delta+1.}                            \tag{13}
\]

Deleting the exceptional rows leaves cost-one ordinary paths. Consider
one such run above an odd prime \(z\). Its successive rows are

\[
 x_i=1+2^i(z-1),
 \qquad 1\le i\le L.                                \tag{14}
\]

Modulo \(z\), one has \(x_i\equiv1-2^i\). At
\(i=\operatorname{ord}_z(2)\), the integer \(x_i>z\) is divisible by
\(z\), and hence is composite. Therefore a prime run must satisfy

\[
 \boxed{L<\operatorname{ord}_z(2)\le z-1.}           \tag{15}
\]

Its top is consequently bounded by

\[
 x_L=1+2^L(z-1)<2^{2z}.                              \tag{16}
\]

This periodic composite marker is the elementary replacement for any
qualitative fixed-support argument.

## The explicit tower

For \(\Delta\ge1\), define

\[
 X_0=2^{2\Delta+1},
 \qquad
 X_{i+1}=2^{\Delta+1+2(\Delta+1)X_i},               \tag{17}
\]

and put

\[
 K=2\Delta.                                          \tag{18}
\]

We claim that every exceptional row at compressed height at most \(i\)
above the leaves is smaller than \(X_i\). An exceptional leaf has no
simple children, so (11)--(12) give
\(y+1=A_y\le2^{\Delta+1}<X_0\). For the induction step, suppose the lower
exceptional children are below \(X_i\). By (16), the top of every
intervening cost-one ordinary run is below \(2^{2X_i}\). Equations
(11)--(13) then give

\[
 y+1
 \le2^{\Delta+1}\bigl(2^{2X_i}\bigr)^{\Delta+1}
 =X_{i+1}.                                           \tag{19}
\]

There are at most \(H\le K\) exceptional rows in the whole forest, so
every exceptional row is below \(X_K\). A simple seed root is either
exceptional or lies atop one final cost-one ordinary run. Hence (16)
gives the uniform root bound

\[
 \boxed{z<2^{2X_K}\quad\text{for every simple seed root }z.} \tag{20}
\]

Let \(D_0\) be the direct repeated portion of \(2^a+1\). The exact seed
factorisation, (10), and \(D_0\le D\le2^\Delta\) now yield

\[
 2^a+1
 =D_0\prod_{z\text{ simple seed root}}z
 <2^\Delta\bigl(2^{2X_K}\bigr)^r
 \le2^{\Delta+2\Delta X_K}.
\]

Thus

\[
 \boxed{a<\Delta+2\Delta X_{2\Delta}.}              \tag{21}
\]

This is the promised completely explicit tower bound.
The companion `erdos1052-transfer-decomposition-replay.py` checks the
defect, leaf count and exceptional-row count on the five known examples.
That finite replay is not a proof of the bound.

## Inverting the tower

For \(x>0\), define

\[
 \log_2^*x
 =\min\{m\ge0:\log_2^{\circ m}(x)\le1\}.          \tag{22}
\]

For \(\Delta\ge1\),

\[
 X_i\ge X_0=2^{2\Delta+1}\ge4(\Delta+1).
\]

Consequently the exponent in (17) satisfies

\[
 \Delta+1+2(\Delta+1)X_i\le X_i^2.                 \tag{23}
\]

For \(x\ge4\), one has
\(\log_2^*(x^2)\le\log_2^*x+1\). Equations (17) and (23) therefore give

\[
 \log_2^*X_{i+1}\le\log_2^*X_i+2.                  \tag{24}
\]

Since

\[
 \log_2^*X_0=1+\log_2^*(2\Delta+1),
\]

iteration through \(K=2\Delta\) stages gives

\[
 \log_2^*X_K
 \le4\Delta+1+\log_2^*(2\Delta+1).                \tag{25}
\]

Also \(X_K\ge4\Delta\), so (21) gives
\(a<X_K^2\). Therefore

\[
 \begin{aligned}
 \log_2^*a
 &\le\log_2^*X_K+1\\
 &\le4\Delta+2+\log_2^*(2\Delta+1)\\
 &\le5\Delta+3,
 \end{aligned}                                      \tag{26}
\]

where the last elementary inequality holds for every integer
\(\Delta\ge1\). This proves (2)--(3).

If \(F\) is empty, then \(r=V=0\) and
\(\Delta=a+1\ge2\), so (2)--(3) hold trivially; none of the recursive
construction is needed. If \(F\) is nonempty, the argument after (10)
shows explicitly that \(\Delta\ge1\). Thus every case used in the
log-star inversion has been covered.

## Scope

The estimate proves that \(\Delta\to\infty\) along every sequence with
\(a\to\infty\), and quantifies that divergence by an iterated logarithm.
It does **not** bound \(\Delta\), so it is not a proof of the uniform
binary-exponent target `Erdos1052.erdos_1052.R3.H2`. Its role is to rule
out bounded or excessively slowly growing binary-forest defect by an
elementary finite-state size argument.
