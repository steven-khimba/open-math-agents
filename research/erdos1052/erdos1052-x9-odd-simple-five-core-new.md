# Primitive seed propagation in the odd simple-five phase

Consider the second case of the exact threshold-nine classification:

\[
 R=\{3^2,5\},
 \qquad
 (I_R,O_R,C_R,A_R)=(3,1,2,4/3).
\]

Assume that the binary exponent `a` is odd.  The
[`target-ladder note`](erdos1052-x9-target-ladder-countermodel-new.md#a-genuine-restriction-in-the-actual-simple-five-case)
then gives

\[
 3\nmid a,
 \qquad
 v_3(2^a+1)=1,
\]

and no odd row in the selected system `G` supplies either 3 or 5.  If the
high stopped closure `U_9` is empty, the binary transfer is 3 and the
existing transfer-three classification gives 90.  Every new example in this
phase must therefore contain a nonempty binary-funded, downstream-closed
high core satisfying

\[
 D_{>9}A_{U_9}=2^{C_{U_9}}.                           \tag{1}
\]

This note gives two further necessary conditions.  Prime factors
`2\pmod3` in `a` propagate to distinct directly seeded even-exponent rows
which need odd compensating input.  Separately, the closed core contains
either a simple Mersenne terminal of odd prime index or a directed cycle
containing a repeated row.  Neither conclusion alone is a contradiction.

## Primitive seed factors with odd valuation

Suppose that `a` has a prime divisor congruent to `2\pmod3`.  Let `r` be
the largest such prime, and put

\[
 h=v_r(a)\ge1.
\]

Since `a` is odd and not divisible by 3, `r` is an odd prime at least 5.
For every `1\le j\le h`, there is a distinct odd prime `q_j` such that

\[
 \begin{aligned}
 &q_j\mid2^a+1,
 \qquad q_j\equiv1\pmod{2r^j},
 \qquad q_j\equiv2\pmod3,\\
 &v_{q_j}(2^a+1)\text{ is odd},
 \qquad q_j\ge2r^j+1.                                \tag{2}
 \end{aligned}
\]

Moreover the physical row at `q_j` has even exponent.  It is a directly
seeded repeated row in `U_9`, has dyadic cost one, and receives an odd
positive number of additional copies of `q_j` from odd-row suppliers.  If
`q_j\equiv2` or `3\pmod5`, that physical exponent is in fact divisible by
four.

For the proof, take

\[
 F_j=\Phi_{2r^j}(2)=\Phi_{r^j}(-2)
     =\frac{2^{r^j}+1}{2^{r^{j-1}}+1}.                \tag{3}
\]

The quotient is odd.  Since `-2\equiv1\pmod3`,

\[
 F_j\equiv\Phi_{r^j}(1)=r\equiv2\pmod3.              \tag{4}
\]

Hence some odd prime `q_j\equiv2\pmod3` occurs to odd valuation in
`F_j`.  Every prime divisor of `F_j` has exact order `2r^j` for base 2,
apart from the standard possible imprimitive divisor `r`.  If that
exception occurred, the cyclotomic divisor lemma would give

\[
 \operatorname{ord}_r(2)=2.
\]

Then `2\equiv-1\pmod r`, so `r\mid3`, contrary to `r\ge5`.  Thus

\[
 \operatorname{ord}_{q_j}(2)=2r^j.                   \tag{5}
\]

This proves the congruence and lower bound in (2), and makes the chosen
primes distinct as `j` varies.  In particular `q_j>r`.  By maximality of
`r` among the prime divisors of `a` congruent to `2\pmod3`, one has
`q_j\nmid a`.  Write `a=r^jm_j`; the quotient `m_j` is odd.  LTE and (5)
give

\[
 \begin{aligned}
 v_{q_j}(2^a+1)
 &=v_{q_j}(2^{r^j}+1)+v_{q_j}(m_j)\\
 &=v_{q_j}(F_j),                                      \tag{6}
 \end{aligned}
\]

which is odd.

Let `e_{q_j}` be the physical exponent at `q_j`.  The direct seed supplies
the odd positive number in (6) to that column.  If `e_{q_j}` were odd, then
`q_j^{e_{q_j}}+1` would be divisible by 3, contradicting the saturated
3-column.  Hence `e_{q_j}` is even.  Column capacity now implies

\[
 e_{q_j}-v_{q_j}(2^a+1)>0
\]

and this difference is odd.  It is supplied by odd rows, since (6) already
counts the whole contribution of the binary origin.  The physical row is
at least `q_j^2`, and

\[
 v_2(q_j^{e_{q_j}}+1)=1.                              \tag{7}
\]

Thus all `h` forced rows are distinct cost-one repeated seeds of `U_9`,
with

\[
 q_j^{e_{q_j}}\ge q_j^2\ge(2r^j+1)^2.                \tag{8}
\]

The absence of 5-output gives one more phase restriction.  When
`q_j\equiv\pm2\pmod5`, the even power `q_j^{e_{q_j}}` is `-1\pmod5`
exactly if `e_{q_j}\equiv2\pmod4`.  That would make the successor supply
5.  Hence

\[
 q_j\equiv2,3\pmod5\quad\Longrightarrow\quad
 4\mid e_{q_j}.                                       \tag{9}
\]

## The forced seed closure spends quadratic scale

Put

\[
 w_j=v_{q_j}(2^a+1),\qquad
 Q=\prod_{j=1}^h q_j^{w_j},\qquad
 W=\log_2Q,
\]

and

\[
 L(h,r)=\sum_{j=1}^h\log_2(2r^j+1).
\]

The odd positive valuations and the size bound in (2) give

\[
 W\ge L(h,r)>
 h+\frac{h(h+1)}2\log_2r.                             \tag{10}
\]

Start with the physical rows at the `q_j` and recursively include every
physical recipient of every included row.  Call the resulting finite forward
closure `K`.  It lies in `U_9` and has no exterior odd output.  Indeed, no row
of `G` supplies 3 or 5 in this phase; every other repeated recipient belongs
to the high stopped closure; and a simple row of the binary forest already
has its unique incoming copy, so it cannot also receive an edge from `K`.
The recursion includes every remaining recipient.

The binary origin lies outside `K` and directly supplies `q_j^{w_j}` for
each `j`.  Hence `Q` divides the complete exterior odd input `I_K`.  The
exact physical cut is

\[
 I_KA_K=2^{C_K}.                                      \tag{11}
\]

Since `K` is nonempty, `A_K>1`.  Let `C_{\rm bin}` be the cost of the
binary simple forest.  The set `K` lies in `U_9`, while the residual rows
`3^2,5` spend two of the total `a+1` odd-row dyadic units.  Therefore

\[
 \boxed{
 L(h,r)\le W\le\log_2 I_K
   =C_K-\log_2A_K<C_K
   \le C_{U_9}=a-1-C_{\rm bin}.
 }                                                     \tag{12}
\]

In particular,

\[
 h+\frac{h(h+1)}2\log_2r<a-1-C_{\rm bin},
\]

so `h=O(\sqrt{a/\log r})`.  Unlike the row-count estimate, (12) prices the
whole forward closure of the forced primitive layers and is unconditional:
there is no return-output alternative because the odd simple-five core is
already downstream closed.  As a bound on `h` alone this is weaker for large
`a` than the elementary divisibility bound `r^h\le a`; its content is the
allocation `C_{U_9}>L(h,r)`, which removes that cost from the binary forest.

If `a\equiv5\pmod6`, its prime factorisation necessarily contains a prime
`2\pmod3`, so at least one forced row occurs.  More generally, either the
propagation above occurs, or every prime divisor of `a` is `1\pmod3` and
hence `a\equiv1\pmod6`.

This differs from the earlier argument at binary transfer supported only on
5.  There a primitive seed prime `2\pmod3` had to be simple and immediately
gave a forbidden second supplier of 3.  Here it may be repeated with even
physical exponent; (6)--(12) record the compensation and closure cost which
that escape requires.

## A terminal-or-cycle dichotomy in the closed core

Assume `U_9` is nonempty.  Start at any repeated receiver directly funded
by `D_{>9}` and repeatedly choose an odd prime factor of the current row's
successor.  Equation (1) and the absence of 3- and 5-output imply that every
such factor is received by another row of `U_9`.  Because the core is
finite, either this walk reaches a row with no odd successor factor or it
enters a directed cycle.

In the first case, write the terminal physical row as `p^f`.  Then

\[
 p^f+1=2^c.                                           \tag{13}
\]

The exponent `f` must equal one.  If `f` were even, then
`v_2(p^f+1)=1`; equation (13) would force `c=1`, although
`p^f+1>2`.  If `f>1` were odd, the quotient

\[
 \frac{p^f+1}{p+1}=p^{f-1}-p^{f-2}+\cdots-p+1
\]

would be an odd integer greater than one, again contradicting (13).  Thus
the terminal is the simple Mersenne prime

\[
 p=2^c-1.                                             \tag{14}
\]

Primality of `p` makes `c` prime.  The index cannot be 2, because the row
at base 3 is the repeated residual row, not a row of `U_9`.  Consequently
`c` is an odd prime and the first eligible terminal is 7.

In the second case, the directed cycle contains a repeated row.  Indeed,
every row of `U_9` is reachable from a directly funded repeated seed.  If a
reachable cycle consisted entirely of simple rows, either its starting row
would already be repeated, or the first entry from outside the cycle would
give a simple cycle row a second incoming supplier in addition to its cycle
predecessor.  Both alternatives are impossible.

We have therefore proved the unconditional structural alternative

\[
 \boxed{
 U_9\text{ contains a simple }(2^c-1)\text{ terminal with odd prime }c,
 \quad\text{or a directed cycle containing a repeated row.}
 }                                                     \tag{15}
\]

## Scope

The primitive seed rows in (2) need not have distinct compensating
suppliers: one odd row may pay several of the required columns.  They also
spend only one dyadic unit each.  Alternative (15) is not an exclusion;
closed repeated cycles and arbitrarily many Mersenne terminals remain
possible in the current unrestricted-width theory.  A contradiction would
require a sharper use of the closed-cut gap in (12), a disjoint-support
estimate for the odd compensation in (6), or an abundance/cost theorem that
handles both branches of (15) uniformly.
