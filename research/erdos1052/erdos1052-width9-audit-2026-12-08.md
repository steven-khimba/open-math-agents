# Width-nine audit (2026-12-08)

Scope: the seven `erdos1052-width9-*.md` notes.  Same method as the
[width-eight audit](erdos1052-width8-audit-2026-12-08.md): replay the
executable computations, nothing more.  Width nine is **not closed** by
these notes; this audit only checks what they do assert.

## Executable replays

All nine Python blocks in the seven notes were extracted (per-note
concatenation, run from the research directory) and pass their own
assertions:

| Note | Blocks | Result |
|---|---|---|
| `width9-anchor-nonreturning-fork` | 1 | pass |
| `width9-anchor-odd-repeats` | 2 | pass |
| `width9-many-repeats` | 1 | pass |
| `width9-one-repeat-star` | 1 | pass; prints `[(8, 2640, 1856), (35, 5775, 2345), (63, 2835, 693), (61, 549, 61)]` |
| `width9-three-singleton-arithmetic` | 1 | pass |
| `width9-two-three-repeats` | 3 | pass |

No block failed and no count assertion was stale (unlike the width-eight
`three-repeats` count noted in the width-eight audit).

## Key arithmetic re-checked

`width9-fixed-frontier`: with `Y = 10^13` and at most 49 fixed repeated
bases,

    (1 - 1/(Y+1))^-49 < 1 + 1/(2*10^11)

by exact integer comparison `(Y+1)^49 * 2*10^11 < (2*10^11+1) * Y^49`
(also in `experiments/audit_inequalities.py`).

## Status

The width-nine notes reduce an unbounded-transfer sequence to five fixed
rows and four growing rows and exclude several fixed-set shapes.  The
unrestricted width-nine case remains open, so this audit checks evidence
for partial exclusions only; it proves nothing new about the frontier.

A survey on 2026-12-09 found no width-ten material at all: no note, replay
script or README entry mentions residual width ten except one forward-looking
sentence in the experiment plan.  Width ten is therefore not auditable yet;
width nine is still the active frontier.
