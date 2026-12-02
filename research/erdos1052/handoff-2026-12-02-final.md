# Erdős 1052 research handoff

The goal is the uniform bound on the binary exponent in [Left to Solve R3.H2](https://lefttosolve.com/p/Erdos1052.erdos_1052.R3.H2). The finiteness of the bounded-exponent fibres is already established in R3.H1. The proof search is paused. The [research index](README.md) links the checked steps, partial arguments and reproducible searches.

## Growing binary transfer

- Binary transfer is uniformly bounded through [eight residual rows](erdos1052-width8-four-repeats.md#consequence-for-width-eight). An unbounded sequence of any fixed width needs at least five fixed rows and four growing rows. At width nine it has exactly five fixed rows and four growing rows, with [fixed input greater than 1023](erdos1052-width9-two-three-repeats.md).
- At width nine with two fixed repeats, if the least cannot reach the other, the surviving configuration consists of a two-row anchor and a [nonreturning fork](erdos1052-width9-anchor-nonreturning-fork.md) with prime exponent. The [odd chain and returning forks](erdos1052-width9-anchor-odd-repeats.md) are excluded. The all-high three-singleton graph has [further arithmetic restrictions](erdos1052-width9-three-singleton-arithmetic.md). These are partial width-nine results.
- For a growing group with one repeated origin and fixed exterior factors, [every fixed odd exponent is excluded](erdos1052-growing-tree-odd-factor-baseline.md) at arbitrary branching. The same note gives conditions for fixed even exponents with an odd factor.
- The [uniform binary-forest tail](erdos1052-squarefree-binary-uniform-tail.md) bounds log abundance above $T$ by $O(1/\log T)$ at squarefree transfer or bounded transfer multiplicities. Approaching the next power-of-two ceiling forces an absolutely bounded receiving base with a growing exponent. Unrestricted multiplicities and the corresponding general transfer bound remain open.

## Bounded binary transfer

- [Charged seed roots determine the binary exponent](erdos1052-charged-layer-determination.md). At fixed transfer, bounding their sizes would bound the binary exponent without a bound on uncharged roots.
- Where two fixed pure prime paths give exact seed matches, [inverse binary digits](erdos1052-exact-roots-inverse-digits.md) force both paths to advance by arbitrarily many steps as the matched roots grow. This leaves sparse matches and arbitrary branching open.
- For sole repeated $3^{11}$, the exact [odd $5\bmod6$ search](erdos1052-three-v11-odd-five-phase.md) exhausted 175,832,115 states. Only the odd-prime $1\bmod6$ and power-of-two exponent phases remain. An additional [charged-child tail bound](erdos1052-three-v11-odd-one-seed-tail.md) helps the odd search. The [Fermat large-fork replay](erdos1052-three-v11-charged-fermat-large-fork.md) forces two children above 31 below a row above $3\cdot2^{81}$ in the charged seed subtree for $a=2^t$, $t\ge170$. A `LIMIT` output records an unclosed search. Previously running handles are specific to their originating session.

The narrative proofs and exact replays in this directory are research artefacts. The Lean files identified in the index are the machine-checked parts. There is no completed proof of R3.H2 here.
