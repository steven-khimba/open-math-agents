# Erdős 1052 • continuation index

**Open.** [The upstream H2 statement](upstream.lean.txt) still requires a uniform upper bound for a. All results here are local. No submission or external acceptance is claimed.

**Latest conditional reduction.** The [uniform power saving](../growth/two-radicals.md) gives a ≪ M^(32767/32768), so even M=O(a) would suffice. The missing step is an upper bound on M. See the [size](../growth/size.md) and [weighted cut](../growth/boundary.md) consequences, [independent review](../audit-new/two-radicals-review.md) and [constant checks](../peak-new/two-radicals-review.md). Run ../growth/verify.sh for the [39 additional local declarations](../growth/verified.log), bringing the two runs to 59. These checks cover parts of the argument only.

1. [Linear peak reduction](linear.md) and [closed runs](spacing.md). With the previous abc-based inputs, a=O(M) for any order. Increasing orders require M=Ω(a^(8/5)) on the final closed suffix, using the stronger finite counting certificate. An upper bound M=o(a) for some choice of ordering would suffice. No such bound was found. [Independent review](../audit-new/linear-review.md).
2. [Greedy failure](../greedy-new/README.md) on (7,41,81), peak 20 versus 17. This refutes the broad conjecture only. [Exact corrected search](queue_order.py) with [cut certificate](Ordering.lean). [Peak structure](../peak-new/README.md) and [overlap limits](../peak-new/overlap-ledger.md).
3. [Four-terminal spectrum](four.md) and [unrestricted counts](transfers.md). Uniform sparsity under the stated growth hypotheses does not exclude every transfer. [Four-terminal review](../audit-new/four-terminal-review.md) and [counting review](../audit-new/transfer-count-review.md).
4. [High-closure saturation](../mass-new/README.md), [fixed-depth obstruction](../arms-new/README.md), [countermodels](../audit-new/README.md).
5. [Cap-13 result](../cap-new/RESULT.md), [order sieve](../cap-new/order.md), [independent review](../audit-new/cap-order-review.md). All 82,478 prefixes closed. The resulting branch bound is 2^187 and 105 indices remain.

The [plan and timeline](PLAN.md) distinguish intermediate results from later improvements. Run ./verify.sh and ./verify-language.sh here. [Lean output](verify.log) lists 20 individual declarations. The global reductions and analytic estimates have not been formalised end to end. The ABC input is not imported by the local arithmetic lemmas.

[Elementary repayment](../growth/repayment.md) forces almost a bits of incoming valuation at a repeated supplier in the dominant regime. [Pruning](../growth/pruning.md) prices the supplier chain and [ordered outside exponents](../growth/escape.md) constrain cuts with many external primes. These necessary conditions leave internal circulation unresolved.

[Height compression](../growth/heights.md) uses [repayment across every upper cut](../audit-new/universal-cut-review.md). Under the earlier closed-run inputs it gives a≪M^(5/8) whenever the predecessor has only simple, square and cube rows, and a quantitative penalty for the union of higher-exponent intervals in general. The [real recurrence induction](../growth/Envelope.lean) is checked under its explicit hypotheses.
