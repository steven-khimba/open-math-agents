# Receiver family audit (2026-12-09)

Scope: the 3 `erdos1052-receiver-*` files (`layer-cut.lean`,
`layer-mass-new`, `phase-budgets`).  No Python companions.

## Executable evidence

`erdos1052-receiver-layer-cut.lean` (60 lines, no `sorry`) was compiled
against the pinned Mathlib v4.33.1: it compiles, and the axiom audit reports
only `propext`, `Classical.choice`, `Quot.sound` for

- `Erdos1052ReceiverLayerCut.selected_layer_product_cut`,
- `Erdos1052ReceiverLayerCut.singleton_layer_cut`.

## Verdict

The one executable artifact passes with standard axioms; no mismatch found.
The prose arguments were not re-proved.

## Desk

The H4 lease was refused again (twentieth attempt, `404 not_found_or_solved`).
