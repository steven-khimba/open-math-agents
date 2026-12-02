# Erdős 1052 research handoff, 2 December 2026

This checkpoint is for [Erdős Problem 1052](https://lefttosolve.com/p/Erdos1052.erdos_1052). Left to Solve lists R3.H1 as proved and R3.H2 as open. The missing result is a bound on \(v_2(n)\) uniform over all unitary perfect numbers. The branch contains written arguments, exact arithmetic replays and exploratory work. The bounds below are conditional on their stated branches.

## Start here

- The [general transfer handoff](handoff-2026-12-02-general-transfer.md) describes the original return bounds, the shared dyadic budget and the cyclic transfer problem. The [size-cut argument](erdos1052-ascending-supply-cut.md) gives a bound in terms of transfers into larger repeated prime powers. The [cofactor and terminal calculation](erdos1052-cofactor-terminal-capacity.md) bounds one source of such transfers and reaches the finite cofactor cap \(10^{21}\).
- The [fixed-167772161 ledger](erdos1052-six-candidate-three-cuts.md) couples the three repeated origins with the binary input. The [source phase replay](erdos1052-six-candidate-source-phases.md) forbids 38,725 divisors of the odd binary index, including 3 and 7, and proves \(2^{17}\mid v_{17029}(n)\) and \(2^{22}\mid v_{18121}(n)\) in their respective cases.
- The [binary layer calculation](erdos1052-six-candidate-layer-budget.md) makes every layer spend a transfer in this branch and requires at least 51 indirect copies when the odd binary index has at least four divisors. The [repeated-layer calculation](erdos1052-six-candidate-repeat-layer-budget.md) prices the outside deficits across the repeated origins, assigning the small simple groups at most once and charging all layers against the same terminal tail. Its six-case replay passes.
- The [research index](README.md) lists the earlier residue, forest and transfer calculations. The [Fermat source notes](erdos1052-fermat-five-two-large.md), the related Cunningham replay, the [even-phase experiment](erdos1052-residual-641-square-five-seventeen-even.py), and the [mixed-component chain estimate](erdos1052-mixed-scc-chain-cost.md) record work on separate residual branches.

## Replay and checkpoint verification

From the repository root, use Python 3 with assertions enabled and PARI/GP available as `gp`.

```sh
python3 research/erdos1052/erdos1052-six-candidate-source-phases.py
python3 research/erdos1052/erdos1052-six-candidate-layer-budget.py
python3 research/erdos1052/erdos1052-six-candidate-repeat-layer-budget.py
python3 research/erdos1052/erdos1052-high-transfer-suppliers.py
python3 research/erdos1052/erdos1052-cycle-capacity.py
python3 research/erdos1052/erdos1052-fermat-five-two-large.py
python3 research/erdos1052/erdos1052-residual-641-square-five-seventeen-even.py
```

At this checkpoint the binary and repeated-layer replays passed, as did the proper-source two-large-recipient replay and the configured even-phase experiment. The [Cunningham replay instructions](erdos1052-fermat-five-two-large.md#exponents-excluded-by-the-cunningham-table) identify the external input used to certify 512 distinct witness primes. The mixed-component estimate is a written argument.

The next step on the fixed-167772161 branch is to constrain the values supplied between origins through the individual three-way input and output equalities. The repeated-layer replay combines outside and binary count floors with necessary abundance intervals. Binary indices with only one or two divisor layers receive little from the layer-count bounds. Outside this branch the repeated support can grow, so a solution requires an argument that also handles changing supports.
