# Erdős 1052 research handoff · 15 December 2026

**[19 December update on determinant bounds and open cases](../uniform1052/HANDOFF.md)** — includes the corrected singleton search and remaining determinant-three tasks.

**Open, partial research.** The [remaining Lean obligation](frontier-new/upstream.lean.txt) is a uniform bound on the binary exponent a for the remaining unitary perfect numbers. This branch is for collaboration. It contains working notes and earlier experiments at different stages of review. No completed proof or upstream acceptance is claimed.

Start with the [continuation summary](frontier-new/SUMMARY.md) and [timeline](frontier-new/PLAN.md). The [ten experiments](README.md) preceded the latest work.

## Where help would matter most

1. **Find an upper bound on the peak defect M.** The [two-radical argument](growth/two-radicals.md) conditionally gives a ≪ M^(32767/32768). A construction with M=O(a) would suffice under those inputs. The [greedy counterexample](greedy-new/README.md) defeats an unrestricted ordering argument. It is not a unitary perfect number.
2. **Audit the newest [height argument](growth/heights.md).** Check the compression of overlapping intervals, the sentinel and the transition to the next threshold. Independent review was unfinished when work paused. A donor can pay a later row beyond the next threshold. The separate [bounded-exponent exploration](peak-new/bounded-exponent-envelope.md) requires its own stronger ledger hypothesis. Do not assume it applies to the actual sorted cuts.
3. **Control repeated columns.** Start with [elementary repayment](growth/repayment.md), [supplier pruning](growth/pruning.md) and the [upper-cut review](audit-new/universal-cut-review.md). The same payment can cross many nested cuts. The [abstract flow example](mass-new/cut_expansion_countermodel.md) explains why capacity alone is insufficient. Its all-cuts hypothesis is stronger than the physical fixed-threshold hypothesis.
4. **Formalise or challenge the dependencies.** The abc input, the closed-run estimates and the graph-to-recurrence arguments are not assembled into a Lean proof. Check the exact accepted dependencies before using any external abc statement.

## Evidence and reproduction

[Frontier log](frontier-new/verify.log) and [growth log](growth/verified.log) cover individual declarations only. [Envelope.lean](growth/Envelope.lean) checks an induction under explicit hypotheses. Historical scripts assume a local sibling Lean toolchain and a sibling open-math-agents/.oma/formal-conjectures checkout. With the matching Mathlib environment available, run the Lean files individually via lake env lean -DautoImplicit=false using their absolute paths. For the arithmetic controls run `python3 -B ten/growth/audit.py` from the repository root.

[Cap 13 results](cap-new/RESULT.md) and [the order sieve](cap-new/order.md) concern only the sole repeated 3^19 branch. The [compact certificate](cap-new/cap13-counts.json.gz) contains per-request counts. The raw local checkpoint trees, prebuilt executables and caches are omitted. Historic launch scripts are retained for provenance. Do not restart them to inspect the results.
