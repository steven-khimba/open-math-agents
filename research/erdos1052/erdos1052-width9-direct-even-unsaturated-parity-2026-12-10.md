# A restricted parity obstruction for an unsaturated direct even origin

Consider the remaining width-nine two-repeat core.  Let `p<q` be the
repeated bases, suppose that `p^e` supplies `q` directly, and write

\[
 e=2^t m,\qquad t\ge2,\quad m\text{ odd}.
\]

Suppose `p` also supplies exactly two of the three simple rows directly.
The statement below is deliberately restricted to the additional case

\[
 p\equiv1\pmod4. \tag{A}
\]

## Valid obstruction

Every odd prime factor of `p^e+1` has order `2^{t+1}d` for an odd
divisor `d` of `m`.  Hence the direct recipients `q,s,t` of `p^e` are
all `1\pmod8`.  Their rows, and the even-exponent row at `p`, have
dyadic cost one.  Under (A), if the remaining simple row `u` were also
low then all five fixed rows would have cost one, contradicting the
established `C_S\ge11`.  Thus `u` is high, so `u\equiv3\pmod4`.

The row `u` is reached from a repeated origin.  Its immediate supplier
cannot be `p`, since the only simple receiving capacities in `p^e+1`
are already `s,t`.  It is therefore one of `q,s,t`, possibly after
following the downstream path from `p`.

For each of these possible suppliers `x`, its odd output has residue
one modulo four:

- for `s,t\equiv1\pmod8`, `(s+1)/2` and `(t+1)/2` are `1\pmod4`;
- for `q\equiv1\pmod8`, `(q^f+1)/2` is `1\pmod4` for every exponent
  `f`;
- every other available fixed recipient is `p` or `q`, both
  `1\pmod4` under (A).

The single high base `u` can occur only to valuation one because it is a
simple row.  Thus an output containing `u` and only the available
`1\pmod4` recipients is `3\pmod4`, contradicting the preceding
`1\pmod4` residue.  We have proved:

**Proposition.**  There is no direct configuration with `4\mid e`,
`p\equiv1\pmod4`, and exactly two direct simple children of `p`.

## Scope and counterexamples

The argument does **not** say that an even exponent forces every
descendant low.  It only controls direct prime factors of its successor.
For example,

\[
 5^2+1=2\cdot13,\qquad 13+1=2\cdot7,
\]

so the low direct recipient `13` can supply the high simple base `7`.
Nor does an even exponent force its source base to be `1\pmod4`:
`3^2+1=2\cdot5`.  If `p\equiv3\pmod4`, a factor at `p` can reverse the
modulo-four sign and the proof above no longer applies.  No conclusion
is asserted here for `t=1`, for zero or one direct simple child, or for
`p\equiv3\pmod4`.

The cost input is [the width-nine fixed-core bound](erdos1052-width9-two-three-repeats.md#exact-deficit-and-forest-checks).  The order and
primitive-divisor input is the Bang--Zsigmondy allocation used in
`erdos1052-width9-even-origin-saturation-2026-12-10.md`.
