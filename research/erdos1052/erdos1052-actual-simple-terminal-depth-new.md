# Canonical simple-forest terminal and depth bridge

`erdos1052-actual-simple-terminal-depth.lean` constructs the concrete graph
data which the abstract boundary-depth cardinality theorem requires.

For the already checked actual simple-prime forest, it defines a terminal to
be a simple vertex with no simple child under the canonical `simpleSupplier`
map. Strong induction on the prime label proves that every simple vertex has
a terminal descendant: if a vertex is not terminal, it has a simple child,
and `simple_prime_lt_supplier_of_nonroot` makes that child strictly smaller.

The file then defines a total pair

```lean
simpleTerminalData h p : ℕ × ℕ
```

whose first coordinate is the chosen terminal and whose second coordinate is
the ancestry level. For every actual simple vertex it proves both

```lean
(simpleTerminalData h p).1 ∈ simpleTerminals h
```

and

```lean
((simpleSupplier h)^[(simpleTerminalData h p).2])
  (simpleTerminalData h p).1 = p.
```

Consequently, any strict level bound `d` gives the fully concrete count

\[
  |\operatorname{simpleVertices}(n)|
    \le |\operatorname{simpleTerminals}(n)|d.
\]

The proof uses the injective encoding by terminal and level and contains no
abstract forest hypothesis.

Run `research/erdos1052/check-actual-simple-terminal-depth-lean.sh`. The
checker rebuilds the four existing local forest modules in a temporary
directory, checks the new file and requires every new theorem to report
exactly `propext`, `Classical.choice`, and `Quot.sound`.

This completes the canonical terminal/level/recovery construction. A further
adapter can identify these supplier-terminals with the divisibility-terminal
set used by `CoreBoundary.shifts_bound`, and then combine this concrete count
with the separately checked bounded-prime-support theorem. No depth bound is
proved here.
