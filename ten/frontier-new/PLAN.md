# 15 December continuation

The [live frontier](frontier.txt) and [declaration](decl.txt) isolate H2. The root asks for finiteness. The latest desk note 2508586 concerns external copies at repeated primes. The targeted GitHub snapshot contains open work on other branches. No submission is intended. The local root is FormalConjectures/ErdosProblems/1052.lean in the pinned project.

Prioritise reverse ordering, direct cut bounds and improving the reduction from M. Independently examine weighted transfers, limiting arms and adversarial models. Audit the existing cap replay without replacing its processes. Each lane keeps its evidence in a sibling directory. Test the phase improvement first on the original cycle controls and check the arithmetic lemmas with pinned Lean. Next determine whether the improved threshold can be reached uniformly.

## Results and dependencies

Read [linear.md](linear.md) after the [base argument](README.md) and [binary counting](entropy.md). The eight local Lean lemmas are listed in check.log. No global proof is claimed.

The [greedy counterexample](../greedy-new/README.md) is independently reproduced by [queue_order.py](queue_order.py). The corrected rule keeps all exposed subsets in a min-heap by current defect, expanding the smallest until the empty set is popped. Record a parent on first exposure. At each new record peak, every path must leave the set expanded before that pop. All exits are on the heap and cost at least the new peak, or the root itself sets the peak. The parent path attains it. This gives an exact ordering and a lower-bound cut without a full upfront lattice evaluation, though worst-case space is exponential. The [run](queue.log) expands 11 nonempty subsets for the largest known solution and the certificate cut has just two vertices.

See also [critical cuts](../peak-new/README.md), [weighted closure](../mass-new/README.md), [interval limitations](../arms-new/README.md), [adversarial review](../audit-new/README.md) and [cap audit](../cap-new/2026-12-15-live-audit.md). The remaining task is to exploit global balance to force a sublinear defect, or bypass it, and independently finish the finite replay.

Independent review of the final bound is in [linear-review.md](../audit-new/linear-review.md). The cycle test covers 80 coprime prime, 33 shared prime and 14 composite cases plus seven R=1 cases with repetitions. The pinned project checks all eight printed declarations without sorryAx. The current cap-13 progress check validated 42,575 prefixes, 1,605,302,875 visits, zero unresolved, and both driver and chain waiter live. This is an intermediate snapshot.

Two further Lean files check all six deletion orders and a general cut certificate (Ordering.lean), then the explicit grouped-entry induction (Entry.lean). All 13 declarations passed Lean 4.33.1. The postcheck.py waiter in ../cap-new is attached to the existing chain PID 41080. Partial dry run regenerated the same 82,478 prefixes from both directions, independently serialised all requests and validated 1,852 completed chunks. The final pass also checks aggregate counts and samples a rebuilt binary. It does not duplicate the whole native search independently.

## Later refinements

The [spacing estimate](spacing.md) gives a two-thirds bound for the cost of a closed run after threshold entry. The [four-terminal result](four.md) gives upper box dimension below one for the full moving-fork spectrum with four terminals. Its exact word counts use ./verify-language.sh. The [transfer count](transfers.md) covers unrestricted branching and all charge patterns in its indicated growth regimes. See [independent four-terminal review](../audit-new/four-terminal-review.md). Spacing.lean and Transfer.lean add four checked arithmetic lemmas, bringing the current total to 17. Run ./verify.sh and ./verify-language.sh for the complete local checks in this folder.

Language.lean adds the three ratio-propagation and arithmetic declarations for 20 checked declarations across six files. The finite ratio windows are external integer computations.

Final cap status supersedes the earlier snapshots. The original chain and the independent postcheck both finished successfully. See [final report](../cap-new/RESULT.md). Order checks through t=188 leave 105 indices in the 3^19 branch, and no active replay is needed.

The two-radical method supersedes the width-restricted growth estimate. Independent review checked the improved exponent 32767/32768. The next target is a construction of a final closed suffix with predecessor and suffix defects O(a), or a proof bypassing that construction. The size estimate alone leaves support unbounded.

[Ordered outside exponents](../growth/escape.md) and [supplier pruning](../growth/pruning.md) quantify the cost of repeated external columns and of large internal suppliers. The chain argument excludes external payment via the predecessor denominator. A long cost-one ancestry is compatible with local congruences, so a contradiction still needs global constraints.

The next obstruction is the logarithmic length of the union of high-exponent receiver intervals in [height compression](../growth/heights.md). Widely separated heights can defeat a pure count of distinct receivers. Investigate the cost of actual incoming packets over those intervals. The abstract unary cut model cannot replace the physical input conditions.
