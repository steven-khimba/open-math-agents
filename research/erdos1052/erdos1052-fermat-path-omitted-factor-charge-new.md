# Omitted factors strengthen both explicit Fermat-path charges

The explicit paths from repeated `257` and `65537` rows to the reciprocal
block leave their other successor factors untreated. Several direct factors
cannot be simple because their successors would overfill the reciprocal
block. A further `257` factor forces four disjoint successor branches. The
complete source groups must therefore export a substantial additional
product to repeated columns. This raises the path bounds to

\[
 \boxed{d_{257}\ge27,\qquad d_{65537}\ge12}.
\]

These are necessary conditions for hypothetical unitary perfect numbers
containing the respective displayed paths, in which `r`, `127`, `p`, and
`q` are physical rows with exponent exactly one. They are not completions or
exclusions of the intersection branch.

## A branching factor for the 257 path

Keep the exponent and first path recipient from the audited certificate:

\[
 e=9775404672,
 \qquad r=58652428033.
\]

There is a second prime

\[
 t=14643556198657
\]

with

\[
 \operatorname{ord}_t(257)=2e,
 \qquad v_t(257^e+1)=1.                    \tag{1}
\]

It is distinct from `r`, so a physical row at base `t` is forced. If that
row is repeated, the source group's exterior repeated output contains `t`.
Suppose instead that it is simple. Its exact factorisation is

\[
 t+1=2\cdot211\cdot1321\cdot2719\cdot9661. \tag{2}
\]

The four branches in (2) are disjoint through the displayed chains

\[
\begin{array}{rcl}
211&\longrightarrow&53,\\
1321&\longrightarrow&661\longrightarrow331\longrightarrow83,\\
2719&\longrightarrow&\varnothing,\\
9661&\longrightarrow&4831\longrightarrow151\longrightarrow19.
\end{array}                                             \tag{3}
\]

An arrow records the unique odd prime factor of the predecessor's successor.
The final row in each chain cannot be simple, because

\[
\begin{array}{rcl}
53+1&=&2\cdot3^3,\\
83+1&=&2^2\cdot3\cdot7,\\
2719+1&=&2^5\cdot5\cdot17,\\
19+1&=&2^2\cdot5.
\end{array}                                             \tag{4}
\]

The reciprocal block already fills the columns at `3`, `5`, and `17`.
Consequently each chain stops at a repeated row no later than its last
displayed base. The four possible endpoint sets are disjoint, so the
exterior repeated output contains four distinct factors whose product is at
least

\[
 53\cdot83\cdot2719\cdot19=227256739.       \tag{5}
\]

This is below `t`, making (5) a uniform lower bound whether `t` is repeated
or simple.

## Direct factors forced to be repeated

There are four further distinct direct prime factors in each source
successor. For `257^e+1` they are

\[
 14081,\quad19978241,\quad25724161,\quad65410049,    \tag{6}
\]

and for `65537^{e'}+1`, where `e'=14663107008`, they are

\[
 641,\quad2689,\quad21377,\quad11582209.             \tag{7}
\]

Every prime in (6)--(7) must be repeated: its successor contains at least
one already saturated base among `3`, `5`, and `17`. The relevant factors
are

\[
\begin{array}{c|c@{\qquad}c|c}
q&\text{saturated factor}&q&\text{saturated factor}\\ \hline
14081&3&641&3\\
19978241&3&2689&5\\
25724161&17&21377&3\\
65410049&3,5,17&11582209&5.
\end{array}                                           \tag{8}
\]

If any listed row were simple, it would add a copy to a column filled
exactly by the reciprocal block. Thus all eight bases are repeated boundary
recipients of their respective source groups.

## Further direct factors with forced repeated branches

Seven more direct prime factors give uniform output even though their own
rows need not be repeated.  For the `257` source they give the alternatives

\[
\begin{array}{c|c|c}
q&q+1&\text{repeated-output floor}\\ \hline
7681&2\cdot23\cdot167&23\cdot167,\\
23041&2\cdot41\cdot281&41\cdot281,\\
24882848257&2\cdot41\cdot303449369&41\cdot303449369.
\end{array}                                           \tag{9}
\]

For example, if the `7681` row is repeated it exports `7681`; if it is
simple, the rows at `23` and `167` must both be repeated because their
successors contain the saturated base `3`.  Since `7681>23*167`, the last
column in (9) is a lower bound in either case.  The other two rows have the
same dichotomy: `41` and `281` hit `3`, while `41` and `303449369` hit `3`
(the latter also hits `5`).  The two branches which reach `41` contribute
two separate incoming copies to the repeated `41` column, so their output
multiplicity preserves the product of the two floors.

For the `65537` source the corresponding alternatives are

\[
\begin{array}{c|c|c}
q&q+1&\text{repeated-output floor}\\ \hline
291457&2\cdot61\cdot2389&2389,\\
6700417&2\cdot3350209&3350209,\\
9775404673&2\cdot7\cdot1279\cdot545929&1279,\\
1182823965313&2\cdot73\cdot17321\cdot467729&17321\cdot467729.
\end{array}                                           \tag{10}
\]

Here `2389`, `3350209`, and `1279` have successors divisible by saturated
`5`; `17321` hits saturated `3`, and `467729` hits both `3` and `5`.
Branches not needed for the displayed lower bounds are simply discarded.

## The improved exterior-input charges

The original path already exports `3^5*29=7047` to the disjoint reciprocal
SCC. Combining this with (5)--(10), the complete source-group outputs obey

\[
\begin{split}
 O_{257}\ge{}&7047\cdot227256739\cdot14081\cdot19978241
 \cdot25724161\cdot65410049\\
 &\cdot(23\cdot167)(41\cdot281)(41\cdot303449369),\\
 O_{65537}\ge{}&7047\cdot641\cdot2689\cdot21377\cdot11582209\\
 &\cdot2389\cdot3350209\cdot1279\cdot(17321\cdot467729).
\end{split}                                           \tag{11}
\]

Put

\[
 d_s=e_s-V_{s,s},
\]

the total input valuation to source column `s` from outside its complete
group. The established compressed-group size estimate gives

\[
 e_s<3d_s\frac{s^{d_s}}{O_s}.               \tag{12}
\]

The right side increases with positive `d`. Exact integer comparison using
(11) gives

\[
 3\cdot26\cdot257^{26}<e\,O_{257},
 \qquad
 3\cdot11\cdot65537^{11}<e'\,O_{65537}.      \tag{13}
\]

Thus (12) is impossible for every `d_{257}\le26` and every
`d_{65537}\le11`, proving

\[
 \boxed{d_{257}\ge27,\qquad d_{65537}\ge12}.\tag{14}
\]

The concrete seed rows supply one direct copy of the corresponding Fermat
prime. Hence at least twenty-six and eleven further external copies respectively
must be supplied by other odd physical rows outside the source group. Those
rows may include unresolved simple descendants of the binary seed group;
the argument does not prove that the copies come from non-binary groups.

## Scope

This result is conditional on a hypothetical unitary perfect number
containing one of the audited explicit paths. It does not control which
external rows supply the remaining copies, the factors beyond those
displayed, or the remaining seed factors. The physical exponents are still
much larger than the proved exterior inputs because self-return inside the
omitted source groups remains uncontrolled. The result nevertheless shows
that omitted successor factors impose a genuine additional global charge
rather than merely creating unprocessed cofactors.

[`erdos1052-fermat-path-omitted-factor-charge-replay.py`](erdos1052-fermat-path-omitted-factor-charge-replay.py)
checks every primality, divisibility, order, valuation, factorisation and
exact threshold used above.
