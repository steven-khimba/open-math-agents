# External work check: 5 December 2026

This is a source and scope check, not an independent verification of the
external calculations or complete proofs.

## Restricted 19423 branch

[Blankenship, Research review v2, pages 12–14](https://rossblankenship.com/research/downloads/research-review-v2.pdf)
reports `a < 2^133`, `a < 2^443`, and `a < 2^2873` for respectively
three, four, and five extra simple primes in a particular 19423-core
branch. The hypotheses include an even `a >= 48`, all ten specified core
primes, restrictions on small simple and repeated primes, and two strong
repeated-support product inequalities. They are not established for a
general unitary perfect number. The report states that the unrestricted
case remains open. Its six checked Lean inequalities are not an end-to-end
formalisation of the classification; the reported source package has not
been retrieved and independently replayed here.

## Component box

The [Erdős Problem a Day working report](https://www.erdosproblemaday.com/report/1052)
reports an exact-integer CP-SAT computation for all selected prime-power
components up to `10^7`, returning the five known examples. It labels the
result computational-only and explicitly notes that a larger finite box
does not prove a global bound. We have not independently replayed the
solver or checked its complete encoding and therefore do not use the
reported result as a theorem.

## Unsafe general 3-Higgs bridge

The same working report identifies a flaw in
[Maciejewski, arXiv:2605.20475v2, Proposition 1](https://arxiv.org/html/2605.20475v2):
its proof asserts `p-1 | p^e+1` for odd `e`, whereas
`p^e+1 = 2 (mod p-1)`. Our earlier
[`erdos1052-phase-safe-propagation.md`](erdos1052-phase-safe-propagation.md)
independently records this error and a false-overshoot example for the
floor-propagation update described in that preprint. The proposition's
proof does not establish that all UPN prime factors are 3-Higgs, and
the preprint's separately defined auxiliary-set calculations must not be
used to exclude arbitrary UPNs without a valid replacement bridge. This
does not assert that every other claim or computation in the paper fails.
