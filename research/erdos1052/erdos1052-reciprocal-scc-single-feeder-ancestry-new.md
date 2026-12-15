# A single nonseed feeder and a short unary seed ancestry

The nine-row reciprocal terminal component has exact exterior demand

\[
 I_{\mathcal B}=3^5\cdot29=7047,
\]

dyadic cost `13`, no odd outflow, and abundance `2^{13}/7047`.
The previously recorded feeders split this demand between separate rows.
In fact one prime row can supply the whole demand:

\[
 q=225503,
 \qquad
 q+1=2^5\cdot3^5\cdot29.                             \tag{1}
\]

Adjoining the simple row `q` produces a ten-row forward-closed physical
block. This makes the exterior interface smaller, but not easier to
terminate at the binary origin: `q` has odd order for base two, and every
possible one-row pure feeder of the original SCC is likewise ineligible as
a binary seed row.

This gives an exact local interface calculation, not an ancestry obstruction,
a unitary perfect number, or a uniform bound on the binary exponent. In fact
the feeder has a short pure-unary ancestry ending at a binary-eligible prime;
that counterexample and its incompatible seed phase are recorded below.

## The exact ten-row cut

Let `\mathcal B` be the nine rows from
[`erdos1052-reciprocal-scc-feeders-new.md`](erdos1052-reciprocal-scc-feeders-new.md):

\[
 \{3^{14},29^3,5^5,271,16493,17,2749,11,521\}.
\]

Its internal successors supply `3^9` and `29^2`, so (1) supplies exactly
the remaining `3^5` and `29`. It has no other odd output. Therefore

\[
 \mathcal H=\mathcal B\cup\{225503\}
\]

has

\[
 C_{\mathcal H}=13+5=18,
 \qquad
 I_{\mathcal H}=225503,
 \qquad
 O_{\mathcal H}=1,                                   \tag{2}
\]

and the exact cut abundance

\[
 A_{\mathcal H}
 =\frac{2^{18}}{225503}
 =\frac{262144}{225503},
 \qquad
 2^{18}-225503=36641.                                \tag{3}
\]

The new row is simple, so any unitary-perfect completion must supply its
column exactly once from outside `\mathcal H`.

## No pure one-row feeder can be a binary seed row

The displayed row itself cannot be supplied directly by the binary origin:

\[
 \operatorname{ord}_{225503}(2)=112751
\]

is odd. There is also a uniform statement for any physical row which alone
supplies the whole demand of `\mathcal B`.

Suppose an odd prime power `x=p^e` satisfies

\[
 x+1=2^c\,3^5\,29.                                   \tag{4}
\]

For `c=1,2`, the two possibilities are not prime powers:

\[
 \begin{aligned}
 2\cdot7047-1&=14093=17\cdot829,\\
 4\cdot7047-1&=28187=71\cdot397.
 \end{aligned}                                       \tag{5}
\]

For every `c\ge3`, equation (4) gives `x\equiv7\pmod8`. Hence `e` is
odd and `p\equiv7\pmod8`. Quadratic reciprocity gives `(2/p)=1`, so

\[
 \operatorname{ord}_p(2)\mid\frac{p-1}{2},           \tag{6}
\]

and the right side is odd. Thus the prime base `p` cannot divide any
binary seed `2^a+1`.

Consequently no single pure physical feeder satisfying (4) can itself be
a directly seeded row. The row in (1) is the first such prime feeder: the
values at `c=3,4` are also composite, while `c=5` gives `225503`.

## The first ancestry step is forced away from the seed

Because the row `225503` is simple and is not directly seeded, it has a
unique odd-row supplier outside `\mathcal H`. If that supplier is a
repeated row, the completion already has another repeated origin upstream
of the terminal SCC. If it is simple, its successor either has additional
odd output, or it is a pure unary parent

\[
 y+1=2^c\cdot225503.                                  \tag{7}
\]

The cost-one and cost-two candidates in (7) are not prime powers:

\[
 \begin{aligned}
 2\cdot225503-1
   &=3\cdot5\cdot107\cdot281,\\
 4\cdot225503-1
   &=11\cdot43\cdot1907.
 \end{aligned}                                       \tag{8}
\]

For `c\ge3`, the same `7\pmod8` argument as above makes the base of any
prime-power parent seed-ineligible. For example,

\[
 2^{10}\cdot225503-1=230915071
\]

is prime, but

\[
 \operatorname{ord}_{230915071}(2)=115457535
\]

is odd.

Thus the immediate ancestry has the following rigorous alternatives:

1. it reaches a repeated supplier;
2. it reaches a branching or charged simple supplier; or
3. it continues through a pure simple parent which itself still cannot be
   the binary seed root.

The third alternative can repeat. More strongly, for this exact feeder it
can reach a binary-eligible prime after only two unary steps. Set

\[
 p=2^{20}q-1=236457033727,
 \qquad
 r=2p-1=472914067453.                               \tag{9}
\]

Both `p` and `r` are prime, and

\[
 p+1=2^{20}q,
 \qquad
 r+1=2p.                                            \tag{10}
\]

Thus `r\to p\to q` is a pure unary simple chain. Moreover

\[
 \operatorname{ord}_r(2)=157638022484,
 \qquad
 r\mid 2^{78819011242}+1.                           \tag{11}
\]

So `r` is locally eligible to receive its unit column directly from the
binary origin. This does **not** make the chain globally compatible with the
nine-row SCC. Every exponent with `r\mid2^a+1` satisfies

\[
 a\equiv78819011242\pmod{157638022484},
 \qquad a\equiv2\pmod4.
\]

Consequently `5\mid2^a+1`, but the SCC's `5`-column is already saturated by
its internal odd-row inputs. The chain is therefore a counterexample to
propagating the local mod-8 obstruction, not a possible completion of this
block. Any viable ancestry must also satisfy the phases of every saturated
column.

## Why the determinant and prime-adic cuts do not yet close it

Compress the nine-row component into its repeated origins `3,29,5`. In
that order its internal valuation matrix and group cost vector are

\[
 M=
 \begin{pmatrix}
 12&-1&-4\\
 -4&3&-1\\
 -3&-1&5
 \end{pmatrix},
 \qquad
 c=
 \begin{pmatrix}5\\6\\2\end{pmatrix}.               \tag{12}
\]

Exact calculation gives

\[
 \det M=93,
 \qquad
 \operatorname{adj}(M)c=
 \begin{pmatrix}150\\459\\219\end{pmatrix}.        \tag{13}
\]

The three reduced determinant denominators in the terminal-component
two-logarithm theorem are all `31`. This correctly constrains the already
fixed internal component, but the exterior simple feeder does not enter
`M`. Adding the row `225503` therefore supplies no new determinant bound
on its unknown ancestry.

The prime-adic cut-gap theorem is also consistent with both exact cuts.
For `\mathcal B` the parameters are

\[
 (C,I,G,P)=(13,7047,1145,29),
\]

while for `\mathcal H` they are

\[
 (C,I,G,P)=(18,225503,36641,225503).                 \tag{14}
\]

The second cut has a very large input prime, precisely the escape allowed
by the `P^2` denominator in the general prime-adic estimate.

Nor is the complementary global cut near the dyadic ceiling. If a unitary
perfect number with binary exponent `a` contained `\mathcal H`, the odd
rows outside `\mathcal H` would have cost `a-17` and abundance `A_E`
satisfying

\[
 (2^a+1)A_E=2^{a-17}\cdot225503.                    \tag{15}
\]

Its limiting target is `225503/2^{17}`, about `1.72`, rather than one of
the small-gap regimes where the existing prime-adic frontier is strongest.

## Scope

The single feeder makes the outside interface of the reciprocal SCC one
simple column and proves that neither that column nor any one-row pure
feeder of the original demand can terminate directly at the binary seed.
The explicit chain (9)--(11) shows that the local obstruction alone does not
survive two more unary rows; the saturated `5`-column phase then excludes
that particular chain globally. It also identifies exactly why the present
determinant and prime-adic theorems do not propagate through this interface.

It does not exclude a different pure unary ancestry, a branch, or an upstream
repeated component. Any unrestricted exclusion must control one of those
three alternatives together with all seed phases; no uniform bound on `a` is
claimed here.

[`erdos1052-reciprocal-scc-single-feeder-replay.py`](erdos1052-reciprocal-scc-single-feeder-replay.py)
checks every factorisation, primality, order, column balance, cut identity,
and matrix calculation used above.
