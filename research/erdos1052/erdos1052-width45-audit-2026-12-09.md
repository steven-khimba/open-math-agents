# Width-4 / width-5 audit (2026-12-09)

Scope: the 12 `erdos1052-width4-*.md` / `erdos1052-width5-*.md` notes and the
companion `erdos1052-width4-limit-forest-probes.py`.

## Executable evidence

- No Python fences in any of the 12 notes.
- Companion probe script run from the research directory: **exit 0**.
  It verifies the gap `[2 - 2^-100, 2)` for the limit forests at
  `65537` (6,489 states), `131071` (223), `524287` (444), `6700417` (679),
  `167772161` (494) and `2147483647` (458).

## Prose claims

The notes carry no explicit numeric inequalities of the kind re-derived
mechanically in the other audits (the fraction-like hits are prose, e.g.
`q = (a^n+1)/C`).  Their arguments are structural case analyses; they were
not re-proved here.  The transfer-bound and four/two/three-repeated-odd
conclusions are used downstream by the width-8 closure (audited
separately).

## Verdict

The only executable evidence passes.  No mismatch found; no new exact claim
to check.
