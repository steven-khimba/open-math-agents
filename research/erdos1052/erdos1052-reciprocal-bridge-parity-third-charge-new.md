# Cofactor parity forces a third repeated bridge factor

The exact reciprocal bridge

\[
 13^{823}\longrightarrow225503
\]

forces a third repeated prime base beyond the two explicit bases

\[
 \ell _1=52673,\qquad \ell _2=2337020429.
\]

This does not require factoring the remaining 3027-bit cofactor.  Reduction
modulo `3` proves that its cyclotomic residue contains another prime
`ell_3 = 2 mod 3` to odd multiplicity.  The saturated `3`-column of the
reciprocal block then forces the `ell_3` row to be repeated.  Its order and
primality give the unconditional lower bound

\[
 \ell _3\ge8231.
\]

and a bounded exhaustive modular replay sharpens this to

\[
 \ell _3>3292000001.
\]

In every hypothetical unitary-perfect completion containing the exact block,
the exterior input at `13` consequently satisfies

\[
 \boxed{H\ge27},
\]

improving the explicit-double-charge bound `H >= 18`.  The elementary
congruence argument with only the tiny first-candidate checks below already
gives `H >= 22`.  If `d_i` is the input to the `ell_i`-column from outside the
complete `13`-group, the corresponding three-level tradeoff is

\[
 \boxed{H+d_1+d_2+d_3\ge32}.
\]

This is a new conditional obstruction for the exact bridge.  It neither
excludes that bridge nor supplies the unrestricted uniform bound required for
Erdos 1052.

The hypotheses and complete-group inequalities are those of
[`erdos1052-reciprocal-bridge-explicit-double-charge-globalproof-new.md`](erdos1052-reciprocal-bridge-explicit-double-charge-globalproof-new.md):
the exact ten-row reciprocal block, its simple feeder `q=225503`, and the
repeated row `13^823` supplying that feeder exactly once.

## The unfactored residual has a `2 mod 3` prime

Put

\[
 F={13^{823}+1\over13+1}=\Phi_{1646}(13).
\]

The exact bridge calculations give

\[
 v_q(F)=v_{\ell _1}(F)=v_{\ell _2}(F)=1.             \tag{1}
\]

Since `13 = 1 mod 3` and `14 = 2 mod 3`, modular division gives

\[
 F\equiv {2\over2}\equiv1\pmod3.                    \tag{2}
\]

All three displayed prime factors are `2 mod 3`.  Hence the integer

\[
 R={F\over q\ell _1\ell _2}
\]

satisfies

\[
 R\equiv {1\over(-1)^3}\equiv-1\pmod3.              \tag{3}
\]

In the prime factorisation of `R`, the total valuation of primes congruent to
`2 mod 3` is therefore odd.  Select one such prime and call it `ell_3`.
Equation (1) shows that it is distinct from `q, ell_1, ell_2`.

Also, `v_2(13^823+1)=v_2(13+1)=1`, so `F`, `R`, and every prime factor of
`R` are odd.  Hence `ell_3` is not `2`.  Since `823 = 1 mod 3` and
`13 = 1 mod 3`, the selected prime divides neither `2*823` nor `13`.  The
standard cyclotomic order property therefore gives

\[
 \operatorname{ord}_{\ell _3}(13)=1646.             \tag{4}
\]

In particular `ell_3 = 1646k+1`.  Reducing this expression modulo `3`
shows `k = 2 mod 3`, so `k >= 2`.  The first numerical candidate is not
prime:

\[
 2\cdot1646+1=3293=37\cdot89.
\]

The next possible `k` is `5`, and therefore

\[
 \ell _3\ge5\cdot1646+1=8231.                       \tag{5}
\]

For completeness, the only base of the fixed reciprocal block not already
excluded by this size bound or by (1) is `16493`.  Direct calculation gives
`ord_16493(13)=217`, so it cannot satisfy (4).  Thus the selected prime is a
new physical base even without the longer bounded replay.

No factorisation of `R` is used here.

There is also a short, exhaustive way to strengthen (5).  Any selected
`ell_3` must have the form

\[
 \ell _3=1646k+1,\qquad k\equiv2\pmod3,
\]

and must satisfy

\[
 13^{823}\equiv-1\pmod{1646k+1}.                    \tag{6}
\]

Exact modular powering for every `k=2 mod 3` with `2 <= k <= 2000000`
finds only

\[
 (k,1646k+1)=(32,52673),(137,225503),
              (1419818,2337020429).                 \tag{7}
\]

These are precisely the three factors already removed from `R`, each to its
full valuation one.  Therefore

\[
 \ell _3>1646\cdot2000000+1=3292000001.             \tag{8}
\]

This is a finite 666,667-case modular check, not a factor search.  It takes
under a second in the companion replay and has no probabilistic primality
dependency: every possible prime `ell_3` in the interval would necessarily
appear among the checked congruence solutions.

## Physical status of the third factor

The `13^823` row supplies at least one occurrence to the `ell_3` column.
If the physical `ell_3` row were simple, then

\[
 3\mid \ell _3+1.
\]

But the exact reciprocal block already fills its `3`-column.  Thus `ell_3`
is repeated.  If its exponent `e_3` were odd, the same congruence would put
another occurrence into that full column.  Consequently

\[
 2\mid e_3.                                          \tag{9}
\]

Let `m_i >= 1` be the total input to the `ell_i`-column from the complete
`13`-group.  The group output now obeys

\[
 O_{13}\ge7047\ell _1^{m_1}\ell _2^{m_2}
                    \ell _3^{m_3}.                  \tag{10}
\]

The bound remains valid if the selected prime occurs more than once in `R`;
that only raises `m_3`.

## Twenty-seven exterior copies at `13`

Put `H=823-V_{13,13}` as before.  Split according to the physical status of
the mandatory factor `7` of `13^823+1`.

If `7` is simple, the exact complete-group abundance and cost give

\[
 13^H>2^8\,7047\ell _1\ell _2\ell _3.
\]

Using the replayed bound (8), the conservative right side is greater than

\[
 2^8\,7047\cdot52673\cdot2337020429\cdot3292000001.
\]

The displayed lower-bound quantity lies strictly between `13^26` and
`13^27`.  In particular the actual right side exceeds `13^26`, so `H >= 27`.

If `7` is repeated, the compressed complete-group size estimate gives

\[
 823\cdot7\cdot7047\ell _1\ell _2\ell _3
 <3H13^H.                                            \tag{11}
\]

At the conservative integral value `ell_3=3292000002`, inequality (11) fails
for `H=26` and holds for `H=27`; its right side is strictly increasing for
positive integral `H`.  This case also gives `H >= 27`.  Therefore

\[
 \boxed{H\ge27}.                                    \tag{12}
\]

As in the two-factor argument, the compatible binary phase cannot supply
`13`, so all `H` occurrences come from odd rows outside the complete
`13`-group.

## The three-level tradeoff

Let

\[
 d_i=e_i-m_i
\]

be the remaining input at `ell_i`.  The previously proved phase bounds for
the two explicit factors, together with (9), give

\[
 \begin{aligned}
 d_1&\ge\max(0,4-m_1),\\
 d_2&\ge\max(0,2-m_2),\\
 d_3&\ge\max(0,2-m_3).                              \tag{13}
 \end{aligned}
\]

For fixed multiplicities define `H_s` and `H_r` by the strict inequalities

\[
 13^{H_s}>2^8\,7047\ell _1^{m_1}\ell _2^{m_2}
                        3292000002^{m_3},             \tag{14}
\]

and

\[
 823\cdot7\cdot7047\ell _1^{m_1}\ell _2^{m_2}
                        3292000002^{m_3}
 <3H_r13^{H_r}.                                      \tag{15}
\]

Replacing the actual `ell_3` by the conservative lower bound only weakens these
inequalities.  The threshold functions are nondecreasing in every
multiplicity.  Once `m_1 >= 4`, `m_2 >= 2`, or `m_3 >= 2`, the corresponding
term of (13) is zero.  Hence the minimum of

\[
 \min(H_s,H_r)+\max(0,4-m_1)+\max(0,2-m_2)
                  +\max(0,2-m_3)                    \tag{16}
\]

is attained in the finite box

\[
 1\le m_1\le4,\qquad1\le m_2\le2,\qquad1\le m_3\le2.
\]

Exact evaluation gives the minimum `32`, attained at
`m_1=m_2=m_3=1`, where

\[
 (H_s,H_r,d_1+d_2+d_3)=(27,27,5).
\]

Thus

\[
 \boxed{H+d_1+d_2+d_3\ge32}.                        \tag{17}
\]

Unlike `H,d_1,d_2`, the quantity `d_3` has not been proved to exclude a
binary contribution, because the order of `2` modulo the unidentified
`ell_3` is unknown.  Formula (17) is a valuation-input tradeoff, not a claim
of 32 distinct supplier rows or 32 odd-row occurrences.

[`erdos1052-reciprocal-bridge-parity-third-charge-replay.py`](erdos1052-reciprocal-bridge-parity-third-charge-replay.py)
checks the exact modular residues, known valuations and orders, all 666,667
bounded candidate congruences, conservative threshold comparisons, and the
complete finite tradeoff box.  The existence of `ell_3` is the elementary
factorisation-parity argument above; the replay does not attempt to factor
`R`.
