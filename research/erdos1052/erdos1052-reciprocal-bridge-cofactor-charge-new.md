# A cofactor charge on the reciprocal bridge

The exact row

\[
 13^{823}\longrightarrow225503
\]

can pay the unique open column of the ten-row reciprocal block.  Its omitted
cofactor, however, cannot consist entirely of simple descendants.  At least
one of its prime factors is forced to be a new repeated output, and elementary
order and residue information makes that output at least `8231`.  Splitting
according to whether the mandatory factor `7` is simple or repeated, and then
using respectively the exact group abundance or the compressed-group size
estimate, forces at least ten copies of the `13`-column to enter from outside
the complete `13`-group.

This is a conditional global charge on the audited partial bridge, not an
exclusion of the bridge and not a unitary-perfect-number bound.

## The omitted cofactor contains a large `2 mod 3` prime

Put

\[
 q=225503,
 \qquad
 G={13^{823}+1\over2q}.
\]

The bridge calculation gives

\[
 \operatorname{ord}_q(13)=1646=2\cdot823,
 \qquad v_q(13^{823}+1)=1.                         \tag{1}
\]

Since `13=1 mod 3` and `q=2 mod 3`,

\[
 G\equiv2\pmod3.                                   \tag{2}
\]

Also `v_2(13^823+1)=v_2(13+1)=1`, so `G` is odd.  Consequently
some odd prime `l | G` satisfies

\[
 \ell\equiv2\pmod3.                                \tag{3}
\]

The factorisation

\[
 13^{823}+1=(13+1)\Phi_{1646}(13)
\]

has coprime factors, because
`gcd(13+1,823)=1`.  The only odd prime in `13+1` is `7`, which is
`1 mod 3`.  Thus the prime in (3) divides `Phi_1646(13)`.  It is not a
second copy of `q`, because (1) gives exact `q`-valuation one and that copy
was divided out in the definition of `G`.  It is also not a divisor of
`1646`: it is odd, and `823` does not divide `13^823+1` because Fermat's
theorem gives `13^823+1=14 mod 823`.  The cyclotomic order
criterion therefore gives

\[
 \operatorname{ord}_{\ell}(13)=1646,
 \qquad \ell\equiv1\pmod{1646}.                    \tag{4}
\]

Write `l=1+1646k`.  Equations (3)--(4) imply `k=2 mod 3`.  The first
positive possibility is

\[
 1+2\cdot1646=3293=37\cdot89,
\]

which is not prime.  The next is `1+5*1646=8231`.  Hence

\[
 \boxed{\ell\ge8231.}                              \tag{5}
\]

This lower bound does not require factoring `G` or identifying `l`.
It also makes `l` distinct from every block base except possibly `16493`
and `q`; the first has `ord_16493(13)=217`, incompatible with (4), and the
second was removed from `G` to exact valuation one.  Thus `l` is a genuinely
new column rather than an extra payment to an existing block column.

## The factor must be a repeated row

The ten-row block consists of the established nine-row SCC together with
its simple feeder `q`.  The feeder supplies the SCC's exact missing input

\[
 q+1=2^5\,3^5\,29,
\]

so in the ten-row block the `3`-column is already filled exactly.

The row `13^823` supplies the `l`-column.  If that column belonged to a
simple row, its successor would contain `3`, because `l=2 mod 3` gives

\[
 3\mid \ell+1.
\]

That would overfill the saturated `3`-column.  Therefore every hypothetical
unitary perfect completion containing this exact bridge must assign `l` a
repeated exponent.  In fact that exponent must be even: every odd exponent
would again give `3 | l^e_l+1`.  In the complete compressed group rooted at
`13`, the edge to `l` consequently stops at a repeated even-exponent output.

The same group contains the simple path through `q`, which exports
`3^5*29=7047` to the repeated rows of the reciprocal SCC.  Since `l` is
distinct from those bases, its total repeated output satisfies

\[
 O_{13}\ge7047\ell
       \ge7047\cdot8231
       =58003857.                                   \tag{6}
\]

## The mandatory factor 7 gives ten exterior copies at `13`

Let `V_{13,13}` be the total return valuation supplied to `13` from inside
its complete compressed group, and put

\[
 d_{13}=823-V_{13,13}.
\]

Thus `d_13` is exactly the input valuation at `13` from outside the group.
The source successor has the mandatory factor

\[
 v_7(13^{823}+1)=v_7(13+1)=1.                      \tag{7}
\]

The base `7` is not in the reciprocal block and is distinct from `l`.
There are two exhaustive cases.

If the `7`-row is simple, it belongs to the complete `13`-group and has

\[
 7+1=2^3.
\]

The same group already contains the source row `13^823`, of dyadic cost
one, and the simple feeder `q`, of cost five.  Hence its total dyadic cost
satisfies

\[
 C_{13}\ge1+5+3=9.                                 \tag{8}
\]

Its exact abundance is `2^C_13 O_13/13^d_13`.  It is a proper subproduct
of the full odd abundance and is therefore less than two.  Equations (6)
and (8) give

\[
 13^{d_{13}}>2^{C_{13}-1}O_{13}
             \ge2^8\cdot58003857.                  \tag{9}
\]

But exact comparison gives

\[
 13^9=10604499373
 <2^8\cdot58003857=14848987392.                    \tag{10}
\]

Thus the simple-7 case forces `d_13>=10`.

If instead the `7`-row is repeated, the source edge stops at a second
repeated output.  Equation (6) strengthens to

\[
 O_{13}\ge7\cdot58003857=406026999.                \tag{11}
\]

The established compressed-group size estimate is

\[
 823<3d_{13}{13^{d_{13}}\over O_{13}}.             \tag{12}
\]

The right side is increasing for nonnegative integral `d_13`.  For every
`d_13<=9`, (11) makes it at most its value with `d_13=9` and
`O_13=406026999`.  Exact integer comparison gives

\[
 3\cdot9\cdot13^9
 =286321483071
 <823\cdot406026999
 =334160220177,                                     \tag{13}
\]

contradicting (12).  The repeated-7 case also forces `d_13>=10`.
Therefore in all cases

\[
 \boxed{d_{13}\ge10.}                              \tag{14}
\]

There is no direct binary contribution to this column in a compatible
phase.  Saturation of the block's columns at `3`, `5`, and `17` forces
`v_2(a)>=3`, whereas `ord_13(2)=12` would require `v_2(a)=1` for
`13 | 2^a+1`.  Thus all ten copies in (14) must be supplied by odd rows
outside the complete `13`-group.

## Scope

The conclusion applies only to a hypothetical unitary perfect number
containing the exact `13^823 -> 225503` bridge and the fixed reciprocal
block.  It neither constructs nor excludes such a completion.  In
particular, it does not control which exterior rows supply the ten copies,
the remaining prime factors of `G`, or the self-return inside the `13`-group.
It does show that the 3027-bit omitted cofactor imposes a rigorous global
repeated-output charge rather than being a harmless unprocessed factor.

[`erdos1052-reciprocal-bridge-cofactor-charge-replay.py`](erdos1052-reciprocal-bridge-cofactor-charge-replay.py)
checks the exact order, valuation, residues, first admissible prime lower
bound, output floor, and integer threshold used above.
