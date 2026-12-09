# Boundary-two audit (2026-12-09)

Scope: the `K = |R| + |T| = 2` argument and its immediate dependencies --
`erdos1052-boundary-two-fixed-source-exponent-new.md`,
`erdos1052-fixed-source-boundary-saving-new.md`, the boundary-three
restatement, and the local deep-chain note.  Method: run every executable
artifact and re-derive every concrete arithmetic claim exactly.

## Results

- **No Python blocks exist in the boundary-two notes themselves.**  The only
  executable artifact in the family is the replay linked from the local
  boundary-two note:
  `erdos1052-bounded-boundary-depth12-replay.py` -- **PASS**
  (`root_bits=199, cost=197, local_K=2, seed_valuation=1`).
- **Every numeric claim re-derived exactly** (fractions, exhaustive small
  checks, big-integer identities):
  - `(3/2)(10/9)(26/25) = 26/15 < 2` and the four-factor `260/147 < 2`;
  - `2^a + 1 = p^H` with `H > 1` forces only `(a,p,H) = (3,3,2)`
    (exhaustive `a <= 200`), hence `e < 3p` when `H = 1` and `e < 54` at
    `(3,3,2)`;
  - the `K=2` exponent shape (even exponent `2^s`, odd exponent prime);
  - the `K=3` eligible-index classification;
  - the depth-12 chain: `C = 197`, `prod (1+1/p_i) = 2^197 * 3 / p_11`,
    `p_11 = 5 mod 8`, `2^a0 = -1 mod p_11` but not mod `p_11^2`, all bases
    prime, and the Dickson-form admissibility witness.

## Verdict

The boundary-two evidence is internally consistent; nothing failed.  Caveats
acknowledged by the notes themselves: the argument depends on the
fixed-source injection and the compressed-group estimate
`e < 3H p^H / O_G` from other notes (not re-derived here), and the depth-12
replay is a local component interface, not a global `K=2` unitary perfect
number.

Cosmetic defect found: `erdos1052-boundary-three-layer-saturation-new.md`
uses the equation tag `(16)` twice.  No mathematical content depends on it.

## Boundary-depth-card companion (2026-12-09)

`erdos1052-boundary-depth-card.lean` (135 lines, no `sorry`) was compiled
against the pinned Mathlib v4.33.1 together with its dependency
`erdos1052-wiki-bounded-prime-components-validation.lean`.  Both compile, and
the axiom audit reports only `propext`, `Classical.choice`, `Quot.sound`
for:

- `Erdos1052BoundaryDepthCard.card_vertices_le_terminals_mul_depth`,
- `Erdos1052BoundaryDepthCard.padicValNat_two_le_of_boundary_depth_encoding`,
- `Erdos1052BoundaryDepthCard.padicValNat_two_le_of_boundary_width_and_depth`.

The file kernel-checks the finite boundary-depth counting step (a vertex is
determined by its terminal and level) and composes it with the independently
validated bounded-prime-support theorem.  No mismatch.
