# Two-repeated-primes evidence (2026-12-09)

Context: strategy A in `erdos1052-strategy-analysis-2026-12-09.md` asks
whether one can prove

  (A) every unitary perfect number has at most one repeated odd prime.

If (A) holds, `R49.H3` becomes vacuous and Erdős 1052 reduces to
`R49.H2`, hence to `R49.H2.R1.H4` and the split `H4.R1` by the exponent of
`z`.

## What `R49.H3` actually is (from the wiki)

* `R49.H3`: `{n | UPN n and there exist distinct odd primes p, q with
  p^2 | n and q^2 | n}.Finite` - open.
* `R49.H3.R1` splits it into three open leaves:
  * `H1`: exactly two repeated odd primes, both of exponent 2;
  * `H2`: exactly two repeated odd primes, not both of exponent 2;
  * `H3`: at least three repeated odd primes.
  `R49.H3.R1.main` is proved, so those three leaves are the whole content.

No work on any of the three exists in this workspace.

## Box evidence

Exact ILP, box `B = 10^6`, `a = 1..40`, `repeated_count` fixed at 0, 1, 2, 3
(160 cases):

| repeated odd bases | statuses | solutions |
|---|---|---|
| 0 | 3 OPTIMAL, 29 INFEASIBLE, 8 IMMEDIATE_EXCLUSION | 6, 60, 87360 |
| 1 | 2 OPTIMAL, 30 INFEASIBLE, 8 IMMEDIATE_EXCLUSION | 90, Wall's number |
| 2 | 32 INFEASIBLE, 8 IMMEDIATE_EXCLUSION | none |
| 3 | 32 INFEASIBLE, 8 IMMEDIATE_EXCLUSION | none |

Every solution was re-verified by `sigma*(n) = 2n`.  **No unitary perfect
number in the box has two or more repeated odd primes**, and the solver
certified infeasibility (or the sound seed-prime box exclusion) in every
such case.

This is consistent with (A) and with the fact that all five known unitary
perfect numbers have at most one repeated odd prime.  It is bounded
evidence, not a proof: the box truncates the components at `10^6`.

## Next step for strategy A

The three leaves of `R49.H3.R1` are the concrete targets.  The most
tractable is probably `H1` (two repeated odd primes, both of exponent two),
where every repeated component has dyadic cost exactly one and the two
squares' successors can be analysed directly.
