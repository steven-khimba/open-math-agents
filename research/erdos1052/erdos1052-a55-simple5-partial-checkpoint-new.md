# Partial checkpoint for the exponent-55 simple-5 phase

**Update:** The exact frontier recorded here is now excluded by the stronger
pairwise-coprime support certificate in
[`erdos1052-a55-simple5-support-exclusion-new.md`](erdos1052-a55-simple5-support-exclusion-new.md).
The sixteen-base bound and local column example below are retained as a
weaker intermediate analysis; they do not exhaust the phase.

The scoped PARI search for the `a=55` phase with a simple row at 5 and a
repeated row at 3 reaches a second hard factorisation frontier.  This note
records that frontier so the expensive prefix need not be replayed.  It is not
an exclusion of the phase.

The companion replay
[`erdos1052-a55-simple5-partial-checkpoint.py`](erdos1052-a55-simple5-partial-checkpoint.py)
reconstructs the exact residual from the fixed row 5 and nineteen accepted
tail rows.  The remaining dyadic budget is 18 and the reduced denominator is
the 261-digit integer stored in the replay.

The read-only FactorDB API returned the partial factorisation

\[
3^{11}29\,59^2 227\,233\,331\,683\,2971\,4999\,5393\,7321\,13241\,
25391\,49391\,C,
\]

where `C` is the displayed 213-digit cofactor in the replay.  Exact
recomposition is checked locally.  PARI proves all fourteen displayed bases
prime and reports `ispseudoprime(C)=0` and `ispower(C)=0`.  Thus `C` has at
least two distinct prime divisors, coprime to the fourteen known bases.

The final physical prefix row is

\[
11^{116},
\]

as checked by exact exponentiation, and PARI proves all prefix bases prime.
It therefore already discharges the phase minimum at base 11; base 11 must
not be counted as an additional future row.  The replay also verifies that
the residual denominator is coprime to the product of all prefix bases.

Consequently at least

\[
14+2=16
\]

future rows are required, but the remaining budget is 18.  The certified
partial support therefore does not prune the branch by row count or minimum
dyadic cost.

The outstanding 3- and 11-columns also do not provide a local extra-cost
prune.  The exact residual numerator contains `11^112`.  A collision-free
cost-one row at base 3 is `3^256`, so its successors must return
`256-11=245` copies of 3.  Base 13241 is already compulsory, and the cost-one
row

\[
13241^{5\cdot3^{244}\cdot11^{111}}
\]

avoids all six saturated prefix bases `5,7,13,17,19,31`.  Two applications
of LTE give

\[
v_3\left(13241^{5\cdot3^{244}\cdot11^{111}}+1\right)
=v_3(13242)+244=245
\]

and

\[
v_{11}\left(13241^{5\cdot3^{244}\cdot11^{111}}+1\right)
=v_{11}(13241^5+1)+111=112.
\]

An exact modular check over every prefix base shows that the `3^256`
successor hits none of them and the 13241-row successor hits only bases 61
and 11.  A third LTE calculation gives exactly one copy of 61, matching
`v_61` of the residual numerator, while the calculation above exactly matches
its 112 copies of 11.  Thus the 3-, 11- and 61-columns can be balanced locally
by an already-counted row without spending an extra dyadic unit.  This is only
a local obstruction check: the
enormous supplier's own input deficit, its other successor factors, and the
exact abundance equation remain to be controlled.

The full denominator factorisation was stopped after more than a
minute at this exact state; no search completion, phase exclusion, `a=55`
exclusion, or unitary-perfect-number conclusion is claimed.
