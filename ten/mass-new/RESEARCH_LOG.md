# Research log

## Question

Can the experiment 1 shared-capacity identity, experiment 9 collision bound,
and the abc exact-once mass estimate force a universal bound on the binary
exponent?

## Approaches checked

1. Counting exact-once receivers does not work.  Their product has
   logarithmic mass `a-o(a)`, but one prime can carry almost all of it.
2. Repayment of a repeated exact-once receiver does not by itself amplify an
   independent resource.  One outside successor may supply an arbitrarily
   high valuation, and the shared-capacity identity then only redistributes
   physical exponent capacity.
3. The full-successor low-multiplicity theorem gives a Hall-type receiver
   constraint, but a certified witness can remain inside a repeated strongly
   connected component.  Its target may also be 2 for an odd source.
4. Following the repayment recursively is useful after stopping at low
   repeated rows.  Shared low-column capacity then prevents different
   branches from charging the same exponent more than once.  This yields the
   high-closure saturation theorem in `README.md`.

## Finding

The exact-once seed mass above
`Y=2^sqrt(log2 a)` has logarithmic size `a-o(a)`.  Its selected simple forest
and stopped high repeated closure spend `a-o(a)` dyadic units.  The remaining
odd rows have total dyadic cost `o(a)`.

This is a localisation theorem, not a bound on `a`.  The surviving obstruction
is internal circulation in the saturated closure together with unbounded
exponent capacity on repeated receivers.

## Verification

`exact_once_high_closure.py` reconstructs all five known unitary-perfect
successor graphs and checks the cut as an exact integer inequality.  It also
checks disjointness of the selected forest and closure, shared low-column
capacity, and total odd-row dyadic cost `a+1`.  Python byte compilation and
the full audit both passed on 15 December 2026.  Extra `X=9` and `X=625`
controls exercise a nonempty low set and a genuinely shared low column,
respectively.  At the latter threshold, the binary row and selected forest
jointly use three of the repeated 5-column's four valuation units.

The finite audit does not verify the abc theorem or its asymptotic exact-once
mass consequence.  Those remain imported mathematical inputs.

## Dominant-simple follow-up

The dominant simple closer with `t=a-o(a)` and polynomial odd output cannot
belong to the selected simple binary forest, by the binary path-cost cap.  It
must lie in the stopped repeated closure.  Its odd repeated supplier needs at
least `(1/2-o(1))a` bits of internal repayment after binary input and the
closer's polynomial return are removed.  The remaining `c=a+1-t` cost units
therefore include a row of logarithmic size at least
`(1/2-o(1))a/c`.

Removing the dominant row from the abundance identity also shows that its
complement contains at least `log_2 a-O(log log log a)` rows.  When
`c log(c+2)=o(a)`, these split into a low abundance core and a distinct
exponentially larger circulation donor.  The alternative
`c log(c+2)=Omega(a)` is still sublinear and remains possible.  These results
are proved in `dominant_simple_circulation.md`; they localise but do not
exclude the surviving repeated circulation.

## Universal-cut follow-up

The universal incoming-mass condition for every supplier-containing cut
implies rooted pairwise flow after reversing the successor graph.  It does
not imply branching because the same capacity can serve every terminal and
every nested cut.  An explicit weighted unary path satisfies all such cuts,
and the known Dirichlet supplier-chain construction realises the same local
arithmetic pattern with cost-one rows.

The resulting serial chain does increase the global row size.  Combining
that lower bound with the current abc upper bound for `log n` yields only
`K >= (log_2 a + log_2(d+3)-O(1))/(1-2^-15)`, hence only logarithmic pressure
on the complementary cost.  The proof, countermodel, caveats, and exhaustive
finite check are in `cut_expansion_countermodel.md` and
`cut_expansion_countermodel.py`.
