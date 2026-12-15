# End-to-end actual boundary-depth composition

`erdos1052-actual-boundary-depth-composition.lean` joins the checked actual
simple-prime forest, the canonical terminal/depth adapter, and the accepted
bounded-prime-support theorem.

For a unitary perfect number `n`, if every selected canonical simple ancestry
level is below `d`, Lean proves, with

\[
 H=1+|R|+|T|d,
\]

that

\[
 v_2(n)\le(2^H)^{2^H}.
\]

Here `R` is the actual repeated-odd-row Finset and `T` is the actual simple
divisibility-terminal Finset. The graph adapter proves the required support
bound; it is not supplied as a theorem hypothesis.

The file also proves the boundary-width form. If `|R|+|T|≤K` and
`D=max(1,d)`, then

\[
 v_2(n)\le\left(2^{1+KD}\right)^{2^{1+KD}}.
\]

## Checked import compatibility

The standalone wiki validation file repeats the two upstream `Erdos1052`
definitions, while the actual-forest stack uses the byte-matched local
restatement. Importing both standalone modules directly is rejected by Lean
because the environment would contain duplicate declaration names.

`check-actual-boundary-depth-composition-lean.sh` resolves this without adding
an assumption. It pins the independently audited standalone validation file
by SHA-256, mechanically replaces only its repeated-definition preamble with
`import Erdos1052UnitaryGlobalIdentity`, and leaves accepted proof-source
lines 21–240 unchanged. It then builds the actual forest stack and checks the
combined module in one Lean environment.

Both composition theorems report exactly `propext`, `Classical.choice`, and
`Quot.sound`. There is no `sorryAx` or use of the open Erdős conjecture.

This completes the formal composition claimed by the boundary-depth synthesis.
It remains conditional on numerical bounds for actual boundary width and
canonical simple depth; neither uniform bound is proved here.
