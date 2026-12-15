# Primitive-cofactor rigidity closes the saved a55 parent

The aggregate certificate left 180 unresolved cyclotomic components in the
closest saved `a=55` parent.  None can occur in a completing saturated child.
The obstruction does not factor those components: after conservative stripping,
each would have to be a power of the one new parent base, while an exact
compositeness and perfect-power certificate proves that all 180 stripped
integers are not prime powers.

This closes the one exact saved `candidate_continuation` analysed by the
uniform multilayer sieve, whose state ID begins `b721430b` and whose pinned
cursor digest begins `e4416f70`.  It removes one logical work item from the
193-item saved frontier; the other 192 saved work items remain.  It does
**not** close those other saved work items, all of `a=55`, the unrestricted
binary-exponent problem, or Erdos 1052.

## The necessary prime-power condition

Let the optional parent row be

\[
 y=b^f,
\]

where `b` is the one new odd prime base and `f>=1`.  The uniform sieve proves
that every accepted such row has a saturated child: its remaining dyadic
budget is 18, its denominator has exactly the 18 fixed support bases `S`, and
every completion has exactly those future bases, all at cost one.  The child's
odd numerator support is contained in the old used bases together with `b`.

For one of the remaining possible least future rows `s^e`, the unique missing
primitive layer is the top layer `e`.  Put

\[
 C=\Phi_{2e}(s).
\]

This component divides `s^e+1`.  From `C`, strip powers of 2, every old used or
fixed support base, and every prime dividing the index `2e`; call the result
`M`.  The replay verifies `M>1` in every record.

If `r|M`, then `r` does not divide `2e`.  The standard cyclotomic-divisor lemma
therefore gives

\[
 \operatorname{ord}_r(s)=2e.
\]

In particular `r` is a divisor of the missing top layer.  It cannot be one of
the old used or fixed future bases: those were stripped, and the missing-layer
test also verifies that no fixed base has this exact order.  After accepting
the row `s^e`, saturation leaves no slot for a new physical base.  Thus `r`
must cancel against the only new numerator base, namely `b`.

Every prime divisor of `M` must consequently equal `b`, so a necessary
condition for completion is

\[
 \boxed{M=b^k\text{ for some }k>=1.}
\]

There is deliberately no assertion that `k=f`, or even that `k<=f`.
Ignoring the valuation capacity of `b^f` only weakens the obstruction.  The
fixed-factor stripping is also a relaxation, and stripping primes dividing
`2e` conservatively discards all possible imprimitive cyclotomic divisors.
Neither operation can create a false exclusion.

## Exact rejection of all 180 cofactors

The replay proves that every one of the 180 values `M` is composite with the
same small strong probable-prime witness, base 2.  For each `M`, writing

\[
 M-1=2^t u\quad(u\text{ odd}),
\]

the exact modular chain starts neither at 1 nor reaches -1 in the positions
required of an odd prime.  This is an integer-arithmetic compositeness
certificate and finds no factor.

Compositeness alone is not enough because `M` could be a nontrivial prime
power.  The replay also considers every prime exponent

\[
 p\leq \lfloor\log_2 M\rfloor
\]

and computes the exact integer floor `p`-th root, checking

\[
 r^p<M<(r+1)^p
\]

with the appropriate weak inequality on the left before rejecting equality.
If a composite integer were `q^k`, some prime `p|k` would make it an exact
`p`-th power.  The exhaustive root checks therefore prove that each `M` is not
a prime power.  This contradicts the boxed necessary condition for all 180
records.

## Exhaustive coverage and replay

The pinned uniform sieve starts with all 634 possible least future cost-one
support rows.  It excludes 432 with at least two missing primitive layers and
six with no missing layer, leaving 196 one-missing-layer records.  The pinned
small, representative, prime-cofactor and bounded-tranche certificates remove
16 distinct records in total.  Their audited union leaves exactly 180 unique
keys, all with the top layer missing; this replay rejects every one.

The saved cursor is already in its `smooth1` suffix: its required phase has
been consumed, it is not a repeated-only cursor, and both its spare dyadic
budget and optional-row limit are one.  Thus direct and repeated phases are
not pending, `smooth2` is unavailable, and a terminal `smooth1` vector returns
no successor.  The driver places any accepted optional candidate's child in
front of the successor continuation.  The uniform sieve and rigidity theorem
exclude the whole such child subtree for every possible `b^f`; rejected
candidates simply advance the same suffix.  Exhausting that suffix therefore
removes this one parent work item.

[`erdos1052-a55-primitive-cofactor-rigidity-replay.py`](erdos1052-a55-primitive-cofactor-rigidity-replay.py)
hash-pins and executes the uniform, small-component, representative-factor and
aggregate-union predecessor replays.  It reconstructs the same saved head and
180 unique records, checks the exact cursor coverage, cyclotomic and stripping
identities, and verifies all compositeness and exact-root certificates.  It refuses
optimised Python so its assertions cannot be disabled.  The inherited PARI
primality subprocesses are bounded by the pinned certificates; the new
prime-power rejection itself uses only bounded Python integer arithmetic.
The full saved branch bundle, source pins and cache hash are snapshotted before
and after the calculation.

Recorded command:

```bash
python3 research/erdos1052/erdos1052-a55-primitive-cofactor-rigidity-replay.py
```

On the audited machine the self-contained composed replay completed in about
91 seconds and reported 180 non-prime-powers, 180 base-2 strong compositeness
witnesses, and maximum witness base 2.  No saved cursor, event log,
classification cache, branch descriptor or production source was modified.
