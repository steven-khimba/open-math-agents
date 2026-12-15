# A Fermat origin can reach the reciprocal block along genuine prime rows

The intersection alternative in the forward-closure abundance theorem
survives the local order, parity, occupied-column, and dyadic-budget tests
along one exact path.  There is a path from a repeated `257` row, and
another from a repeated `65537` row, to the unique open column of the
ten-row reciprocal block.  Every intermediate row is a genuine prime row,
the path hits none of the block's already filled columns, and it can be put
in a binary phase with enough dyadic budget for all displayed rows.

This is a compatible **partial path**, not a unitary perfect number.  The
Fermat column is almost entirely unfunded and the first row's successor has
unprocessed odd cofactors.

## The exact path

Put

\[
 q=225503,\qquad p=230915071,\qquad r=58652428033.
\]

All three numbers, and `127`, are prime.  They satisfy

\[
 r+1=2\cdot127\cdot p,\qquad
 p+1=2^{10}q,\qquad
 127+1=2^7.                                      \tag{1}
\]

The order of `257` modulo `r` is

\[
 \operatorname{ord}_r(257)
   =19550809344
   =2^8\cdot3\cdot11\cdot2314253.
\]

Consequently, for

\[
 e=9775404672
   =2^7\cdot3\cdot11\cdot2314253,                 \tag{2}
\]

we have

\[
 r\mid257^e+1,\qquad v_r(257^e+1)=1.              \tag{3}
\]

Equations (1)--(3) give the physical successor path

\[
 257^e\longrightarrow r
 \longrightarrow\{127,p\}
 \longrightarrow q
 \longrightarrow\mathcal B,                       \tag{4}
\]

where `mathcal B` is the established nine-row reciprocal SCC.  The branch
at `127` terminates immediately.  The row at `q` supplies exactly the
remaining `3^5\cdot29` input of `mathcal B`. Throughout this displayed
path, `r`, `127`, `p`, and `q` are physical rows with exponent exactly one.
In a hypothetical completion containing these rows, they belong to the
Fermat origin's complete simple-descendant group.

The row `257^e` has dyadic cost one.  A modular check against

\[
 \{3,5,29,271,16493,17,2749,11,521,225503,127,p\}
\]

finds no further divisor of `257^e+1`.  Thus the first row of (4) neither
overfills a column of the reciprocal block nor collides with a later column
of the displayed path.

The same terminal tree also works from the other prime Fermat origin.  In
that case

\[
 \operatorname{ord}_r(65537)=29326214016,
 \qquad e'=14663107008,
 \qquad v_r(65537^{e'}+1)=1.                        \tag{5}
\]

Here `v_2(e')=6`, and `65537^{e'}+1` again hits none of the occupied block
or later path columns.  Thus both prime Fermat origins occurring in the
first two surviving reciprocal phases admit the same exact local route to
the block.

## A compatible binary phase and the dyadic ledger

Take the concrete binary exponent

\[
 a=8200=2^3\cdot5^2\cdot41.                        \tag{6}
\]

Then

\[
 v_{257}(2^a+1)=1.                                 \tag{7}
\]

The binary row pays none of the columns at `r,127,p,q`, none of the nine
columns already filled inside the reciprocal SCC, and no extra copy at the
now path-filled `q` column.  In particular, (6) is a
genuine surviving Fermat phase rather than the incompatible `a=8` shortcut.

The displayed odd rows consume the following dyadic costs:

\[
 \begin{array}{c|c}
 \text{rows}&\text{cost}\\ \hline
 257^e&1\\
 r,127,p,q&1+7+10+5=23\\
 \mathcal B&13
 \end{array}
\]

Their total is `37`, well below the global odd-row budget `a+1=8201`.
This budget check is necessary: the smaller phase `a=8` supplies `257`, but
cannot contain the displayed rows because it has only nine dyadic units.

For the `65537` version, the analogous concrete phase is
`a'=8208=2^4\cdot3^3\cdot19`.  It supplies `65537` to valuation one, pays
none of the downstream occupied columns, and again leaves far more than the
37 displayed dyadic units.

## The path forces some non-self input at the Fermat column

In any hypothetical UPN containing the displayed path, the path gives a
small input charge even though it does not fund the full Fermat exponent.
Let `s` be `257` or `65537`, let `V_{ss}`
be the return valuation supplied to `s` by its own complete compressed
group, and put

\[
 d_s=e_s-V_{ss}.                                   \tag{8}
\]

The displayed rows `s^{e_s},r,127,p,q` all belong to that group.  They
contribute 24 dyadic units, and their displayed repeated output into
`mathcal B` contains `3^5\cdot29=7047`.  Any additional branches only add
positive dyadic cost or odd output.  The exact group cut identity therefore
gives

\[
 A_s\ge \frac{2^{24}\,7047}{s^{d_s}}.              \tag{9}
\]

The nine-row SCC is disjoint from this source group and has exact abundance

\[
 A_{\mathcal B}=\frac{2^{13}}{7047}.
\]

Their product is a proper subproduct of the full odd abundance and hence is
strictly below two.  Combining this with (9) yields

\[
 \frac{2^{37}}{s^{d_s}}<2,
 \qquad s^{d_s}>2^{36}.                            \tag{10}
\]

Thus

\[
 d_{257}\ge5,
 \qquad d_{65537}\ge3.                             \tag{11}
\]

The established
[compressed-group size estimate](erdos1052-compressed-suppliers.md#size-of-a-repeated-component-at-fixed-external-valuation)
sharpens the first value.  If `O_s` is the output to repeated bases other
than `s`, that estimate is

\[
 e_s<3d_s\frac{s^{d_s}}{O_s}.
\]

Here `O_s\ge7047`.  At `s=257`, the right side is still smaller than the
displayed exponent `e=9775404672` when `d_s\le5`.  At `s=65537`, it is
smaller than `e'=14663107008` when `d_s\le2`.  Hence the combined bounds are

\[
 \boxed{d_{257}\ge6,\qquad d_{65537}\ge3.}          \tag{12}
\]

Column balance identifies `d_s` with all input to `s` from outside its own
group.  In the concrete phases above the binary row supplies exactly one
copy.  Therefore the displayed `257` path needs at least five additional
copies from other odd physical rows outside the source group, and the
`65537` path needs at least two. These can include simple descendants of the
binary seed. This
does not scale with the enormous physical exponent because self-return in
the omitted branches remains uncontrolled.

## What the certificate proves, and what it does not

The certificate proves that the displayed local successor path is not
forbidden by its order, Fermat-exponent parity, occupied block columns,
intermediate primality, or dyadic budget.  All those tests survive
simultaneously along (4).

In the `257` version it does not fill the source column: the binary row
supplies one of the `e` required copies, leaving `e-1` copies to odd rows.
It also does not process the other odd factors of `257^e+1` or of
`2^a+1`.  In the `65537` version, the analogous omissions are the remaining
`e'-1` source inputs and the other factors of `65537^{e'}+1` and
`2^{a'}+1`.  Those unresolved inputs and outputs may still make every
global completion impossible.  Therefore (4) is not a unitary perfect
number, a complete compressed group, or an example satisfying the full
abundance identity.

The remaining route to an exclusion must charge the enormous Fermat-column
input deficit, control the omitted successor cofactors, or combine both with
the global abundance equation.  The displayed collision-free path alone
cannot close the intersection branch.

[`erdos1052-fermat-reciprocal-explicit-path-replay.py`](erdos1052-fermat-reciprocal-explicit-path-replay.py)
checks every primality, factorisation, order, valuation, collision and
dyadic-budget statement above, including the integer thresholds in
(11)--(12).
