# Charged family audit (2026-12-09)

Scope: the 11 `erdos1052-charged-*.md` notes and the companion
`erdos1052-charged-two-root-prefix.py`.

## Executable evidence

No Python fences in the notes.  The companion replay runs from the research
directory: **exit 0**, with zero survivors reported:

    Seed 5,  odd step budget 5:    zero survivors at 49 bits (peak 122)
    Seed 5,  odd step budget 25:   zero survivors at 64 bits (peak 1516)
    Seed 5,  odd step budget 125:  zero survivors at 77 bits (peak 11882)
    Seed 17, odd step budget 17:   zero survivors at 72 bits (peak 294)
    Seed 17, odd step budget 289:  zero survivors at 72 bits (peak 1300)

## Exact claims re-derived

- `charged-layer-determination`: `F_9 = 4^6 - 4^3 + 1 = 4033 = 37 * 109`
  verified exactly.
- The setting's hypothesis "nonempty repeated odd core" holds exactly for
  `90` (repeated 3) and Wall's number (repeated 5) among the five known
  solutions; for these the binary transfer `D` is `3` and `125`, both `> 1`,
  consistent with the `D > 1` sentence that is currently a local
  uncommitted edit in that note (kept untouched).

## Verdict

The one executable artifact passes and the concrete arithmetic is exact.
The structural claims (charged-layer pruning, pure-path counts, negative
layer sieves) were not re-proved; no mismatch found.
