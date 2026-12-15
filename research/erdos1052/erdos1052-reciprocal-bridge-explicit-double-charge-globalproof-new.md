# Two explicit repeated factors sharpen the reciprocal bridge charge

The omitted cofactor of the exact bridge

\[
 13^{823}\longrightarrow225503
\]

has two explicit prime factors which are both `2 mod 3`:

\[
 \ell_1=52673,\qquad \ell_2=2337020429.
\]

The saturated `3`-column of the reciprocal block forces both physical rows
to be repeated.  Their product raises the previously established exterior
input bound at `13` from ten to eighteen.  Another saturated column forces
the first exponent to be divisible by `4`; the second is necessarily even
and satisfies two further odd-part congruence exclusions.  Keeping track
of possible extra copies supplied by the complete `13`-group gives the
two-level tradeoff

\[
 \boxed{H+d_1+d_2\ge22},
\]

where `H` is the input at `13` from outside its complete group and `d_i` is
the input at `ell_i` from outside that group.  Every occurrence counted here
comes from an odd row, not the binary origin.

This remains conditional on a hypothetical unitary perfect completion
containing the exact reciprocal bridge.  It is not an exclusion of that
completion and not a uniform bound for Erdős 1052.

More explicitly, the hypotheses are the fixed ten-row block of
[`erdos1052-reciprocal-scc-single-feeder-ancestry-new.md`](erdos1052-reciprocal-scc-single-feeder-ancestry-new.md),
with its displayed exponents and simple feeder `q=225503`, together with the
repeated row `13^823` supplying the feeder to exact valuation one.  The
corresponding block factorisations and exact column balances are replayed by
[`erdos1052-reciprocal-scc-single-feeder-replay.py`](erdos1052-reciprocal-scc-single-feeder-replay.py);
the bridge order and valuation are replayed again below.

## The explicit factors

Exact modular calculation gives

\[
 \operatorname{ord}_{\ell_i}(13)=1646,
 \qquad
 v_{\ell_i}(13^{823}+1)=1
 \quad(i=1,2).                                      \tag{1}
\]

Both numbers are prime, both are `2 mod 3`, and neither belongs to the
ten-row reciprocal block.  In particular they are two distinct factors of
the omitted cofactor

\[
 G={13^{823}+1\over2\cdot225503}.
\]

If either `ell_i` were a simple row, its successor would contain `3`,
because `3 | ell_i+1`.  The fixed feeder

\[
 225503+1=2^5 3^5 29
\]

already fills the reciprocal block's `3`-column exactly.  Hence both
`ell_i` are repeated rows.  An odd exponent would again make
`3 | ell_i^{e_i}+1`, so both exponents are even.

The fixed simple path through `225503` exports `3^5*29=7047` to the
reciprocal SCC.  Therefore, if `m_i>=1` is the total valuation supplied to
the `ell_i`-column by the complete `13`-group, its repeated output obeys

\[
 O_{13}\ge7047\ell_1^{m_1}\ell_2^{m_2}.             \tag{2}
\]

The direct source occurrences in (1) show `m_i>=1`; any additional
occurrences only strengthen (2).

## Eighteen exterior copies at `13`

Put `H=823-V_{13,13}`.  As in the original bridge charge, split according
to the physical status of the mandatory factor `7` of `13^823+1`.

If `7` is simple, the source, feeder and terminal `7` rows give group cost
at least `1+5+3=9`.  The exact group abundance, which is less than two,
and (2) with `m_1=m_2=1` imply

\[
 13^H>2^8\,7047\ell_1\ell_2.                        \tag{3}
\]

The right side is `222072509342383282944`; it lies strictly between
`13^18` and `13^19`.  Thus this case gives `H>=19`.

If `7` is repeated, it is another output of the group.  The complete-group
size estimate gives

\[
 823\cdot7\cdot7047\ell_1\ell_2<3H13^H.             \tag{4}
\]

The right side of (4) is strictly increasing with positive integral `H`.
At `H=17` the inequality fails, while at `H=18` it holds.  Hence this case
gives `H>=18`.  In all cases,

\[
 \boxed{H\ge18}.                                    \tag{5}
\]

The block phase has `v_2(a)>=3`, whereas

\[
 \operatorname{ord}_{13}(2)=12.
\]

Thus the binary row cannot supply `13`, and all copies in (5) come from odd
rows outside the complete `13`-group.

## Saturated phases at the two new repeated rows

The exact SCC ledger cited above fills the columns at `5`, `17`, `29`, and
`521`, as well as `3`.  These other full columns impose more than parity.

For `ell_1`, the exact orders

\[
 \operatorname{ord}_3(\ell_1)=2,
 \qquad
 \operatorname{ord}_5(\ell_1)=4
\]

exclude respectively `v_2(e_1)=0` and `v_2(e_1)=1`: either phase would put
another occurrence into a saturated column.  Therefore

\[
 4\mid e_1.                                         \tag{6}
\]

There is a further gap: `ord_17(ell_1)=16` excludes `v_2(e_1)=3`, so in
fact `v_2(e_1)=2` or `v_2(e_1)>=4`.  Only (6) is needed below.

For `ell_2`, parity is the uniform dyadic conclusion.  The exact orders

\[
 \operatorname{ord}_3(\ell_2)=2,
 \quad
 \operatorname{ord}_{29}(\ell_2)=28,
 \quad
 \operatorname{ord}_{521}(\ell_2)=520
\]

give

\[
 2\mid e_2,
 \qquad e_2\not\equiv14\pmod {28},
 \qquad e_2\not\equiv260\pmod {520}.                \tag{7}
\]

The two latter exclusions do **not** exclude an entire dyadic phase: their
orders have nontrivial odd parts.  Thus (7) only gives the uniform lower
bound `e_2>=2`.  This odd-part qualification is essential.

Neither new column can be supplied by the binary row in the compatible
block phase.  Indeed

\[
 \operatorname{ord}_{\ell_1}(2)=6584=2^3\cdot823,
 \qquad
 \operatorname{ord}_{\ell_2}(2)=2337020428,
 \quad v_2(2337020428)=2.
\]

Divisibility by `2^a+1` would require `v_2(a)=2` and `v_2(a)=1`,
respectively, both contrary to `v_2(a)>=3`.

## The two-level tradeoff

Let

\[
 d_i=e_i-m_i
\]

be the valuation entering the `ell_i`-column from outside the complete
`13`-group.  Column balance, (6), and (7) give

\[
 d_1\ge\max(0,4-m_1),
 \qquad
 d_2\ge\max(0,2-m_2).                               \tag{8}
\]

The binary phase calculation above shows that these are odd-row inputs.

For each fixed pair `m_1,m_2>=1`, retain their full powers in (2).  In the
simple-`7` case let `H_s(m_1,m_2)` be the least positive integer satisfying

\[
 13^{H_s}>2^8\,7047\ell_1^{m_1}\ell_2^{m_2};         \tag{9}
\]

in the repeated-`7` case let `H_r(m_1,m_2)` be the least positive integer
satisfying

\[
 823\cdot7\cdot7047\ell_1^{m_1}\ell_2^{m_2}
 <3H_r13^{H_r}.                                      \tag{10}
\]

Both functions are nondecreasing in each multiplicity.  Once `m_1>=4` or
`m_2>=2`, the corresponding lower bound in (8) is already zero, so replacing
that multiplicity by `4` or `2` cannot increase the proposed minimum of
`H+d_1+d_2`.  It is therefore enough to inspect the finite rectangle

\[
 1\le m_1\le4,
 \qquad
 1\le m_2\le2.                                      \tag{11}
\]

Exact integer evaluation over (11) gives

\[
 \min\left(\min(H_s,H_r)
       +\max(0,4-m_1)+\max(0,2-m_2)\right)=22,       \tag{12}
\]

attained at `m_1=m_2=1`, where

\[
 (H_s,H_r,d_1+d_2)=(19,18,4).
\]

Thus every completion of the exact bridge satisfies

\[
 \boxed{H+d_1+d_2\ge22}.                            \tag{13}
\]

This counts valuation occurrences in three distinct repeated columns.  It
does not say that they have distinct supplier rows: one odd row can carry
several occurrences.  Nor does it control the self-return within any of the
three repeated groups.  Its content is that using the complete `13`-group
to pay more of the two new columns increases its repeated output rapidly;
using only the displayed direct copies leaves at least four additional odd
input occurrences outside that group.

[`erdos1052-reciprocal-bridge-explicit-double-charge-globalproof-replay.py`](erdos1052-reciprocal-bridge-explicit-double-charge-globalproof-replay.py)
checks primality by exact trial division, the divisibilities, valuations,
orders, phase exclusions, threshold comparisons, and the finite tradeoff
rectangle.
