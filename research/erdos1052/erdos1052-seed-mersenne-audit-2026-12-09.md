# Seed-and-Mersenne / k3-all-repeated audit (2026-12-09)

Scope: `erdos1052-seed-and-mersenne.md` and
`erdos1052-k3-all-repeated-exclusion.md`.  Method: re-derive every
concrete claim exactly.

## Results

- **No executable blocks** in either note.
- **Known solutions** verified exactly for all five UPNs: `sigma*(n) = 2n`,
  odd abundances `4/3, 8/5, 4/3, 128/65, 524288/262145`, and
  `odd abundance = 2^(a+1)/(2^a+1) in (1,2)` in every case.  The transfer-3
  description of 90 is correct.
- **Every re-derivable claim OK, no mismatch**, among them: the seed
  order `ord_p(2) = 2kd` structure and the reciprocal-seed bound
  `sum 1/p <= (1/2k) sum_{d|m} (1+log kd)/d` (worst ratio 0.667);
  `A_P = (1+2^-a)/(1+2^-b)` and its log bounds; the path bound
  `sum 1/p_i <= 2/(q-1)`; the Mersenne-tail sums; the congruence
  `a = 10 mod 12` cases; the negative-layer estimate
  `-g_d >= log(1+2^-kb) - 2*2^-3kb`; the high-row parity facts, donor
  reciprocity signs, Bang-Zsigmondy instances, Mersenne-arrow direction,
  the power identities, and the abundance comparisons `520/441 < 8/5`.
- **Delegated, not re-checked here:** the layer-budget identity, the
  pure-layer congruences, and the transfer/exact-search certificates in
  other notes.
- Wording nits: the "4/3 layer abundance" follows from the budget identity
  rather than from `exp(g_d)` alone; the final paragraph's "singleton
  cycle" for the excluded 3-cycle is loose (the argument itself is fine).

## Cross-audit item: the `g_d` sign

An earlier audit aside claimed the sign claim `g_d ~ (-1)^(omega d)` in
`erdos1052-compressed-suppliers.md` fails at `d = 135`.  That does not hold:
`omega(135) = 2`, not 3, and `g_d > 0` there.  An exact scan over odd
`d <= 299`, `q in {2,3,5,7,9}`, `k <= 3` (2,235 cases) found **zero**
mismatches.  The sign claim stands in the scanned range.

## Verdict

Both notes are arithmetically sound in everything checkable in isolation;
no mismatch was found.
