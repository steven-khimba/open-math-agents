# The two exact high-core targets at binary exponent 55

Work in the odd simple-five threshold-nine phase

\[
 R=\{3^2,5\},\qquad (I_R,O_R,C_R,A_R)=(3,1,2,4/3).
\]

Thus the binary origin supplies the unique exterior copy of 3, and no odd
row in the stopped system supplies either 3 or 5.  Assume in addition that
the seed-funded terminal block

\[
 K=\{11^2,61,31\}
\]

occurs as the displayed physical block: the exponent at base 11 is exactly
two, its two seed copies fill that column, and the rows at 61 and 31 are
simple.  It then has exterior input `11^2`, no odd output, cost seven, and
abundance `128/121`.  At binary exponent `a=55`, these hypotheses reduce
the entire remaining problem to two exact closed high-core targets.  The
occurrence of `11^2` is an assumption here, not a consequence merely of
the seed valuation `v_11(2^55+1)=2`; a completion could instead have a
larger physical exponent at base 11.

This is a finite-phase reduction. The later independently audited
[`a=55 residual-pair search`](erdos1052-x9-a55-residual-pair-exclusion-new.md)
excludes this subcase, and the entire `a=55` phase containing the exact
rows `3^2` and `5`, using an exact computational search. The final section
explains which parts persist for `a=55m`; the finite exclusion does not
extend automatically to that family.

## Only one seed prime can be simple

The exact seed factorisation is

\[
 2^{55}+1
 =3\cdot11^2\cdot683\cdot2971\cdot48{,}912{,}491.   \tag{1}
\]

Every physical row `x` in the stopped high system satisfies

\[
 x\equiv1\pmod3,
 \qquad x\not\equiv-1\pmod5,                         \tag{2}
\]

because otherwise `x+1` would supply a forbidden extra copy of 3 or 5.
In particular, a directly seeded simple prime must be `1 mod 3` and cannot
be `4 mod 5`.

The factor 3 enters the residual pair and, by the terminal-block hypothesis,
both copies of 11 fill the row at `11^2`.  Of the remaining seed primes,

\[
 683\equiv48{,}912{,}491\equiv2\pmod3,
 \qquad 2971\equiv1\pmod{15}.                         \tag{3}
\]

Consequently 683 and `48,912,491` must be repeated, while 2971 is the only
possible simple seed root.  If it is simple, its complete successor is

\[
 2971+1=2^2\cdot743,\qquad743\equiv2\pmod3,           \tag{4}
\]

so 743 is repeated and the complete binary simple forest is exactly the
single row `{2971}`.  If 2971 is repeated, the binary simple forest is
empty.  There is no third case.

## The two exact stopped targets

Let `U` be the threshold-nine stopped high system.  Its only exterior odd
input is the complete binary transfer above the residual copy of 3, and it
has no exterior odd output.  The total odd-row cost is `a+1=56`; after the
two residual units one has

\[
 C_U=54-C_{\rm bin}.                                  \tag{5}
\]

If 2971 is repeated, then `C_bin=0` and

\[
 \begin{aligned}
 D_U&=11^2\cdot683\cdot2971\cdot48{,}912{,}491
     =\frac{2^{55}+1}{3},\\
 C_U&=54,\\
 A_U&=\frac{2^{54}}{D_U}
     =\frac{3}{2}\frac1{1+2^{-55}}.                 \tag{6}
 \end{aligned}
\]

If 2971 is simple, (4) gives `C_bin=2` and

\[
 \begin{aligned}
 D_U&=11^2\cdot683\cdot743\cdot48{,}912{,}491
     =\frac{2^{55}+1}{3\cdot2971}\,743,\\
 C_U&=52,\\
 A_U&=\frac{2^{52}}{D_U}
     =\frac{3\cdot2971}{8\cdot743}
       \frac1{1+2^{-55}}.                            \tag{7}
 \end{aligned}
\]

These are identities, not asymptotic estimates.

The terminal block `K` is closed and its three receiving columns are
already filled exactly.  Hence no row of `U\setminus K` can supply a column
of `K`, and `K` has no output to `U\setminus K`.  Put `H=U\setminus K`.
Dividing its input and cost from (6)--(7) gives the sharper alternatives

\[
 \boxed{
 \begin{array}{c|c|c|c}
  \text{status of }2971&D_H&C_H&A_H\\ \hline
  \text{repeated}
    &683\cdot2971\cdot48{,}912{,}491
    &47
    &\displaystyle
       \frac{2^{47}}{683\cdot2971\cdot48{,}912{,}491}\\[6pt]
  \text{simple}
    &683\cdot743\cdot48{,}912{,}491
    &45
    &\displaystyle
       \frac{2^{45}}{683\cdot743\cdot48{,}912{,}491}.
 \end{array}}                                         \tag{8}
\]

Numerically these two abundance targets are about `1.41796875` and
`1.4174916407`, respectively.  Every compensation edge for the forced
repeated seed rows, and every recipient created by those rows, must fit
inside the corresponding closed system `H`.

## Exact row congruences in the remaining core

Every row value `x` in `H` is coprime to 15 and obeys (2), so

\[
 x\pmod{15}\in\{1,7,13\}.                            \tag{9}
\]

Let `n_r` count the rows congruent to `r mod 15`, and put
`n=n_1+n_7+n_{13}`.  Since `H` has no odd output, its exact cut identity is

\[
 D_H\prod_{x\in H}(x+1)=2^{C_H}\prod_{x\in H}x.      \tag{10}
\]

Reduction modulo 3 gives

\[
 \begin{array}{c|c}
  2971\text{ repeated}&n\text{ odd},\\
  2971\text{ simple}&n\text{ even}.
 \end{array}                                         \tag{11}
\]

There is a slightly sharper mod-15 signature.  For the three residues in
(9), the abundance factors are

\[
 \frac{x+1}{x}\equiv2,14,8\pmod{15},                 \tag{12}
\]

respectively.  In the repeated case `D_H=13 mod 15` and the right side of
the abundance identity is `11 mod 15`; in the simple case `D_H=14 mod 15`
and it is `13 mod 15`.  Since 14 is `-1 mod 15` while 2 and 8 belong to
the order-four subgroup generated by 2, one obtains

\[
 \boxed{
 \begin{array}{c|c|c}
  &n_7\pmod2&n_1+3n_{13}\pmod4\\ \hline
  2971\text{ repeated}&1&2\\
  2971\text{ simple}&1&1.
 \end{array}}                                        \tag{13}
\]

Thus both alternatives require an odd number of physical rows congruent to
7 modulo 15.  Equations (8), (11), and (13) are finite arithmetic targets
for any exact search or determinant argument at `a=55`.

## What survives for `a=55m`

Continue to assume the same physical terminal block `K`, and now take

\[
 a=55m,\qquad m\text{ odd},\qquad\gcd(m,33)=1.       \tag{14}
\]

The fixed factor `2^55+1` still divides the seed.  LTE still gives exactly
one seed copy of 3 and two copies of 11.  Moreover the physical row at 683
has exponent divisible by four: avoiding 3 first forces an even exponent,
and `683=3 mod 5` then excludes the class `2 mod 4`.  The physical row at
`48,912,491` has even exponent.  The factor 2971 remains the only one among
these three fixed primes which could be simple.

The valuations of 683, 2971, and `48,912,491` in the larger seed may lift
when `m` is divisible by one of those primes, and the other cyclotomic
layers of `2^{55m}+1` introduce new seed roots.  An extra directly seeded
prime can be simple only if its residue modulo 15 is one of `1,7,13`.
A seed prime `2 mod 3` must instead have even physical exponent; when its
seed valuation is odd it needs an odd positive amount of compensation from
odd rows.  If that prime is also `2` or `3 mod 5`, its physical exponent is
divisible by four.

These residue tests force additional repeated rows but do not prevent
several of them from sharing compensating suppliers or belonging to a
reciprocal strongly connected component.  Accordingly (6)--(13) are an
exact finite reduction at `a=55`, whereas for unbounded `55m` the missing
step is a global restriction on shared compensation.  Cost and congruence
alone do not currently provide that restriction, and no contradiction is
claimed for the family here.

[`erdos1052-x9-a55-high-core-targets-replay.py`](erdos1052-x9-a55-high-core-targets-replay.py)
checks the factorisation, both exact cuts, both target abundances, and the
mod-15 signatures.
