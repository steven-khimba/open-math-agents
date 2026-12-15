# Kernel-checked seed-free reduction to the four known examples

The threshold-nine ancestry theorem now connects directly to the checked
Graham classification.  The companion Lean file proves, without `sorry`,
that if the high-transfer seed set and the remaining complement are both
empty, then every odd prime divisor has exponent one.  Hence the odd part is
squarefree and Graham's theorem gives

\[
  n\in\{6,60,87360\}.
\]

It also proves that an empty high-transfer seed set leaves only two
complement cases:

1. the remaining complement is empty; or
2. it is exactly `\{3,5\}`, with exponents `e_3=2` and `e_5=1`.

The repeated-five alternative in the threshold-nine trichotomy is eliminated
inside Lean because it puts `5` in the stopped closure, while an empty seed
set makes the stopped closure empty.

## Reused squarefree classification

The proof reuses `graham_H1` from
[lefttosolve2/open-math-agents PR 664](https://github.com/lefttosolve2/open-math-agents/pull/664),
commit `5f38d07d59c21a6d6ad7c3a884a3715392e1a16c`.  The exact source has
SHA-256

```
a7c572d07e9f9a7b2778e9669f8f355665ae1cb950d57b59750c9fd796827cba
```

and exports

```lean
graham_H1 : ∀ n : ℕ, Erdos1052.IsUnitaryPerfect n →
  Squarefree (n / 2 ^ padicValNat 2 n) →
  n = 6 ∨ n = 60 ∨ n = 87360
```

The pinned checker downloads or accepts a local copy of that exact source,
verifies its hash, and compiles all 1,287 lines unchanged against the pinned
R1 source with SHA-256
`d32512613466869404a92c13482c3df7e30637e52f843218c38d5f8631c901d0`.
Thus the upstream result is compatible with the present dependency graph.

The previously suggested DeepMind `formal-papers-2023` directory for
arXiv 2301.00032 is unrelated: it formalises *Bayesian Learning for Dynamic
Inference*, not unitary perfect numbers.  It supplies no theorem used here.

## Formalised replacement branch

For the second complement case, the mathematical replacement is

\[
  3^2\cdot5=45 \quad\longmapsto\quad 3,
  \qquad
  \frac{10}{9}\frac65=\frac43.
\]

The replacement branch is now formalised end to end using the already proved
unitary-divisor product formula in Graham's source.  From `e_3=2` and
`e_5=1`, Lean proves that `15 | n`, compares the prime-factor products for
`n` and `n/15`, and uses

\[
  (3^2+1)(5+1)=60=15(3+1)
\]

to show that `n/15` is unitary perfect.  It separately proves that the odd
part of `n/15` is squarefree: away from `3`, every repeated odd vertex would
lie in the stopped closure, while the seed-free hypothesis makes that closure
empty; division by `15` lowers the exponent at `3` from two to one.  Graham
then gives `n/15` equal to `6`, `60`, or `87360`; the last two would force
`5^2 | n`, contradicting `e_5=1`.  Therefore the branch gives `n=90`.

The final theorem is fully unconditional under the seed-free hypothesis:

```lean
seedfree_four_example_classification
    (h : Erdos1052.IsUnitaryPerfect n)
    (hseeds : highTransferSeeds h 9 = ∅) :
    n = 6 ∨ n = 60 ∨ n = 90 ∨ n = 87360
```

## Reproduction

```sh
research/erdos1052/check-x9-seedfree-four.sh
```

The checker pins both local upstream inputs and the external Graham source,
rejects `sorryAx`, rejects non-whitelisted axioms, and checks eleven theorem
reports.  The observed result is `x9 seed-free four-example check passed`.
