# A fixed residue-seven seed fork in both forced odd phases

In the threshold-nine odd simple-five branch, the global mod-15 signature
forces a physical row congruent to `7 mod 15` when

\[
 a\equiv5,7\pmod {12}.
\]

That forced row need not grow with `a`, even if it is a directly seeded
simple root and its entire descendant component remains simple.  The fixed
physical fork

\[
 1777+1=2\cdot7\cdot127,
 \qquad 7+1=2^3,
 \qquad 127+1=2^7                                      \tag{1}
\]

is an exact counterexample to such a growth inference.  All three primes
are `7 mod 15`, none of their successors is divisible by 3 or 5, and the
component has total dyadic cost

\[
 C=1+3+7=11=\lceil\log_2 1777\rceil.                  \tag{2}
\]

Thus it realises the pure-descendant equality from the mod-15 note, rather
than merely satisfying its congruence conditions.

## The fork occurs in infinitely many forced phases

Direct calculation gives

\[
 2^{37}+1=3\cdot1777\cdot25{,}781{,}083,
 \qquad \operatorname{ord}_{1777}(2)=74,
 \qquad v_{1777}(2^{37}+1)=1.                         \tag{3}
\]

For every positive odd `m`, LTE therefore gives

\[
 v_{1777}(2^{37m}+1)=1+v_{1777}(m).                  \tag{4}
\]

In particular, if `1777` does not divide `m`, the binary seed at
`a=37m` supplies exactly one copy of 1777, as required for the physical row
at 1777 to be simple.  Since `37=1 mod 12`, the two progressions

\[
 m\equiv5\pmod {12},\qquad m\equiv7\pmod {12},       \tag{5}
\]

give respectively `a=5 mod 12` and `a=7 mod 12`.  Removing the single
residue class `m=0 mod 1777` leaves infinitely many values in each
progression.  The first examples are `a=185` and `a=259`.

The exact component cut is

\[
 1777
 \left(\frac{1778}{1777}\right)
 \left(\frac87\right)
 \left(\frac{128}{127}\right)=2^{11}.                \tag{6}
\]

Consequently this is a complete uncharged simple component: after its one
seed input at 1777, it has no odd exterior output.  Its contribution to the
global mod-15 signature is

\[
 n_7=3=1\pmod2,
 \qquad n_1+3n_{13}=0\pmod4.                          \tag{7}
\]

It therefore pays the forced odd parity of residue-seven rows in both
phases.  It does **not** by itself pay the second signature coordinate,
which must be supplied by the rest of the system.

## Scope

This fork is not a unitary perfect number and does not prove that the fixed
component can coexist with an arbitrary nonempty high stopped core.  In a
completion, its simple columns must remain free of collisions and all other
columns, abundance and dyadic cost must still balance.  The result is only
a physical local obstruction to one proposed global strategy:

> the forced `7 mod 15` row, even together with a direct seed occurrence and
> the exact all-simple descendant cost, does not have to grow with `a`.

Any global use of the mod-15 signature must therefore charge the remaining
signature, collisions with this component, or the genuinely repeated
high-seed compensation.  It cannot obtain a uniform exponent bound from the
size of the forced residue-seven anchor alone.

[`erdos1052-x9-fixed-residue-seven-fork-replay.py`](erdos1052-x9-fixed-residue-seven-fork-replay.py)
checks primality by trial division, the seed factorisation, exact order,
base seed valuation, LTE valuations at representative lifted exponents, the
two phase progressions, all successor factorizations, the exact cut, and the
mod-15 signature.  The progression argument itself is the elementary CRT
and LTE proof above; the finite replay is arithmetic evidence.
