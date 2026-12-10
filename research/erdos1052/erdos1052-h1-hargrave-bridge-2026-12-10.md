# H1 Hargrave bridge: checked interface and replay boundary (2026-12-10)

## Result

The local Lean file
[`erdos1052-h1-hargrave-bridge.lean`](erdos1052-h1-hargrave-bridge.lean)
checks the exact factorisation step needed to connect the merged exponent-two
H1 predicate to the exceptional-square disjunct of Hargrave's `P2.ShapeP2`.
It also checks that Hargrave's four-value classification implies finiteness of
that H1 set.

The bridge is deliberately conditional on the classification theorem.  It is
not an independent replay of `Row6.theoremP2_unconditional` and therefore does
not yet close the OMA leaf.

The same proof is generalised to `PowerShape e n` for arbitrary `e >= 2`.
Its `e = 3` specialisation consumes the exact exponent-three subset used by
upstream H2:

```lean
theorem cubeShape_of_unique_repeated {n : ℕ}
    (hn : Erdos1052.IsUnitaryPerfect n)
    (hunique : ∃ z : ℕ, z < 1269 ∧
      (∀ p : ℕ, p.Prime ∧ p ≠ 2 ∧ p ^ 2 ∣ n ↔ p = z) ∧
      n.factorization z = 3) : PowerShape 3 n
```

Hargrave's `P2.ShapeP3` is `ShapeP2 n` or this cube shape, so the theorem
matches its repeated-cube component rather than claiming the whole disjunction.

## Local verification

Environment: formal-conjectures commit
`9097e2f90e66d2f6244209cb1c07f7120d17ec53`, Lean 4.33.1.

```text
lake env lean research/erdos1052/erdos1052-h1-hargrave-bridge.lean
exit: 0
wall: 124.34 s
maximum RSS: 4,635,410,432 bytes
```

The printed axiom sets for `powerShape_of_unique_repeated`, both cube
specialisations, `squareShape_of_mem_h1`, and
`h1_of_square_classification` are exactly:

```text
[propext, Classical.choice, Quot.sound]
```

The pinned checkout does not contain
`OMAReductions.R_Erdos1052_erdos_1052_R49_H2_R1_H4_R1`, which merged after
the pinned commit.  The bridge therefore imports the available ancestor and
restates the merged H1 set exactly.  The stock `tools/oma.sh check` cannot give
an exact leaf verdict until the target module is present and the external
classification is packaged inside the checker-permitted import closure.

## Archive identity

Zenodo record 24734755, `erdos1052-v6.zip`:

- size: 31,330,505 bytes;
- MD5: `ba167e3a7842dff30c00317a25669a14` (matches the Zenodo record);
- SHA-256: `2be3a82e92a8400b17bae8920a741c6c091601078104708dff36ee02428fa4d5`.

The archive uses the same Lean 4.33.1 and formal-conjectures commit as the
local environment.  Its cloud report says all 31 targets built with no errors,
and records `Row6.theoremP2_unconditional` with only `propext`,
`Classical.choice`, and `Quot.sound`.

## Exact resource blocker

The 546.3 GB number is **not** an aggregate build figure.  It is the peak RSS
of the single final module `Row6Cert52`, whose theorem is:

```lean
theorem cert_c5e2_ok : run Pc5e2 cert_c5e2 = true := by decide +kernel
```

The archive reports 2 h 41 min 52 s and 572,834,832 KiB peak RSS for that
module with `-D maxHeartbeats=0`.  By contrast, its 22 data-definition shards
`Row6Cert52_a` through `_v` each use 0.6--1.2 GB.  The final kernel reduction
normalises the assembled tree, so downloading the verified source and checking
the light bridge does not independently verify the 5-squared certificate on
this machine.  `Row6Cert112` and `Row6Cert1812` are also above the local memory
budget at 17.6 GB and 33.0 GB respectively, although neither is the extreme
bottleneck.

There is now independent computational replay evidence for the expensive
certificate.  [`experiments/verify_h1_row6_certificate.py`](../../experiments/verify_h1_row6_certificate.py)
implements the archived `Row6.check` state transitions and Boolean guards with
exact Python integers, independently enumerating the candidate values in each
range.  It accepted all 265,010 nodes of the 5-squared certificate locally.
This verifies the certificate data and checker computation by a second
implementation, but it is not a Lean kernel proof and cannot substitute for
the required OMA packaging verdict.

## Bounded recovery route

The practical local replacement is a compositional certificate proof, not a
retry of the monolithic `decide +kernel`:

1. Generate lemmas of the form
   `check Pc5e2 subcert rts c n d L = true` at every reached cut state.
2. Rewrite `check` one certificate constructor at a time.
3. Discharge each constructor's local Boolean guards and combine the child
   equalities, importing the existing shard definitions.
4. Assemble the root equality from those proved cut-state equalities without
   asking the kernel to reduce the entire 5-squared tree at once.

This is plausible because the shard definitions themselves fit locally, but
it needs a proof generator aware of the exact reached checker state.  The
archive shards are data only; they do not contain the cut-state equalities.
No such generator or root composition proof was completed in this stream, so
the route is a concrete next implementation task rather than verified relief.

## Status

- H1-to-square-shape bridge: **Lean checked**.
- Square classification-to-finiteness bridge: **Lean checked**.
- General exponent and exact H2 cube-subset bridge: **Lean checked**.
- Hargrave archive provenance and historical cloud build: **verified**.
- Independent exact-integer replay of all five square and cube certificate
  constructor trees: **passed**, outside Lean. The verifier expands the
  actual shipped Lean definitions, including the 5-squared data shards.
  The separately archived flat 5-squared text also passes but differs in
  some witness entries, so the verifier targets the Lean source directly.
  Run `python3 experiments/verify_h1_row6_certificate.py <v6-archive.zip>`.
  The principal 5-squared check traverses 265,010 constructors.
- Independent local replay of `Row6.theoremP2_unconditional`: **blocked by
  the 5-squared final certificate's 572,834,832 KiB per-module peak**.
- Exact OMA checker acceptance for the merged H1 leaf: **not obtained**.
