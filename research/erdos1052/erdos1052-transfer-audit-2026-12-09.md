# Transfer family audit (2026-12-09)

Scope: the 22 `erdos1052-transfer-*` files.  Eight companion replays were run
with a 600 s cap each (log: `experiments/reports/transfer-audit-2026-12-09.log`).

## Executable evidence (all exit 0)

| script | key output |
|---|---|
| `transfer-decomposition-replay.py` | Wall `D=125, J=3, seed_width=4, ...`; "Verified five finite ledgers; no general theorem follows from this replay." |
| `transfer-density-convolution.py` | "Exactly two factors of 3: 0.1922% (formerly 0.1858%)"; certified combined density 33.5665% |
| `transfer15-replay.py` | `D=15`: uncapped gap in 75 states, `a<=7`, no Pratt candidates |
| `transfer243-exponent-shapes.py` | 65 and 18 states in the two abundance intervals |
| `transfer243-localisation.py` | 3,973 states (unsupplied 7), 30,472 states (unsupplied 31) |
| `transfer243-terminal-gap.py` | exact minimum gap (rational), binary exponent `a<=50` |
| `transfer243-uncapped-gap.py` | uncapped `D=243` gap of `1e-18` verified |
| `transfer441-7203-replay.py` | `D=441`: gap `1/100` in 721 states; `D=7203`: in 95 states |

The density value `0.1922` in the script matches the note
`erdos1052-composite-transfer-spectrum.md` (line 513), so no stale count.

## Verdict

All eight executable artifacts pass and the quoted density is current.  The
prose arguments were not re-proved.

## Desk

The H4 lease was refused again (twenty-third attempt, `404 not_found_or_solved`).
