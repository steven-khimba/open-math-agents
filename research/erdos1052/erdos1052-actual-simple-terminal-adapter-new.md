# Concrete supplier/divisibility terminal adapter

`erdos1052-actual-simple-terminal-adapter.lean` connects the canonical
simple-supplier forest to the terminal definition used in the checked
`CoreBoundary` development.

For actual simple vertices `c` and `p`, Lean proves

```lean
simpleSupplier h c = p ↔ c ∣ p + 1.
```

The forward direction specialises the checked supplier factorisation to the
simple row `p`. The reverse direction uses the exact total incoming valuation
one at `c`: divisibility makes the `p`-row contribution positive, hence
exactly one, and unique supply identifies `p` with the canonical supplier.

Consequently, the canonical `simpleTerminals h` Finset is exactly

```lean
(simpleVertices n).filter
  (fun p => ∀ c ∈ simpleVertices n, ¬ c ∣ p + 1)
```

which is the divisibility-terminal set in the boundary proof.

The file also partitions prime support into `2`, repeated odd rows, and
simple odd rows, then combines that support decomposition with the canonical
terminal-depth count. If every selected ancestry level is below `d`, Lean
proves

\[
 |n.\mathrm{primeFactors}|
 \le 1+|R|+|T|d.
\]

Run `research/erdos1052/check-actual-simple-terminal-adapter-lean.sh`. It
rebuilds the existing forest and terminal modules in a temporary directory,
checks the adapter, and requires all four new declarations to use exactly the
standard axioms `propext`, `Classical.choice`, and `Quot.sound`.

This closes the concrete graph and support adapter. The accepted
bounded-prime-support theorem is already composed with precisely this
cardinality interface in `erdos1052-boundary-depth-card.lean`. The two
validation stacks currently use separate local copies of the upstream
`Erdos1052` definitions, so they are intentionally checked separately rather
than imported together. No uniform boundary-width or depth bound is proved.
