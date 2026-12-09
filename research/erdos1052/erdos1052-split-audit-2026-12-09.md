# Split family audit (2026-12-09)

Scope: the seven `erdos1052-split-*` files (`split-supplier-tails`,
`split-layer-dyadic-offset`, `split-layer-paired-ratio`, `split-transfer-layers`
plus the scripts `split-layer-paired-ratio-replay.py`, `split-transfer-125.py`,
`split-transfer-125.gp`).

## Executable evidence

No Python fences in the notes.  Both companion replays run from the research
directory:

- `split-layer-paired-ratio-replay.py`: **exit 0**.  Seed index `<= 61`
  filter counts `{'initial simple 5 conflict': 2, 'Pratt multiplicity': 15}`,
  "Unexcluded by these filters: []", Vieta descent minima
  `[(1, 1, 18), (1, 13, 18)]`.
- `split-transfer-125.py`: **exit 0**.  "Transfer 125: all phases close;
  sole solution 146361946186458562560000."  This agrees with the
  four-row-transfer range table (`125` -> `79,157,313,625` -> Wall's number).

## Exact claims re-derived

- `split-supplier-tails`: at `a = k = 2^t` the seed-assignment sum is at most
  `H_{a+1}^2/(4k)`.  Since `H_n <= ln n + 1`, `H_{2^t+1} <= t*ln2 + 2 <= t+2`,
  so it is at most `(t+2)^2/2^(t+2)`.  For `t >= 56`,
  `(t+2)^2 < 2^(t-40)` (at `t = 56`, `3364 < 65536`, and the ratio
  `2^(t-40)/(t+2)^2` increases from there), so the bound is below `2^-42`.
  Checked numerically at `t = 56, 60, 100`: `1.17e-14, 8.3e-16, 2.1e-27`,
  all below `2^-42 = 2.27e-13`.
- `split-layer-paired-ratio`: `(4/3)(6/5) = 8/5` exactly.

## Verdict

Both replays pass and the concrete inequalities are correct.  The structural
arguments were not re-proved; no mismatch found.
