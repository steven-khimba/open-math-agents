# Phase family audit (2026-12-09)

Scope: the 4 `erdos1052-phase-*` files (`cycle-model`,
`minimum-cycle-linear`, `safe-propagation`).  No embedded Python in the notes.

## Executable evidence

`erdos1052-phase-safe-propagation.py`: **exit 0**.  Its own output states the
honest limitation and the positive result:

    The seed-floor cascade falsely rejects Wall's number in both variants.
    With the known phases as input, the guaranteed-factor replay recovers Wall's rows.

So the seed-floor cascade is deliberately conservative (it rejects a real
solution), while the guaranteed-factor replay, given the true phases,
recovers Wall's rows exactly.  No claim is overstated.

## Verdict

The one executable artifact passes and reports its limits explicitly; no
mismatch found.  The prose arguments were not re-proved.

## Desk

The H4 lease was refused again (sixteenth attempt).
