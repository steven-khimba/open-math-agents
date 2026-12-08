# Width-eight audit (2026-12-08)

Scope: the 24 `erdos1052-width8-*.md` notes and the four-repeat conclusion
`erdos1052-width8-four-repeats.md#consequence-for-width-eight`.  This is a
partial audit: it replays the executable computations, checks the external
citations and re-derives the elementary algebra.  It does **not** re-prove
the prose case analysis.

## What was checked

1. **Executable replays.**  All 36 Python blocks in the width-eight notes
   were extracted and run (per-note concatenation where a block depends on
   an earlier one, from the research directory so `run_path` of sibling
   scripts resolves).  Every block passes its own assertions except one
   count, see the finding below.

2. **Four-row transfer replay.**  The block in
   `erdos1052-width8-four-repeats.md` was run: every odd
   `3 <= D_S <= 61439` yields only tuples containing a simple row, over
   exactly 8,088,976 states -- matching the note.

3. **Bennett--Levin citation.**  `Proposition 1` of
   [arXiv:1312.4037v1](https://arxiv.org/html/1312.4037v1) says: for a
   solution of `(x^n-1)/(x-1) = y^q`, `n > 2`, not among the four known
   solutions `(3,11,5,2), (7,20,4,2), (18,7,3,3), (-19,7,3,3)`, one has
   `q >= 3` odd, least prime factor of `n` at least five, `|x| >= 10^4`, and
   `x` has a prime divisor `1 mod q`.  The note applies it to the negative
   base `-7` with even exponent `h >= 2`.  The first bullet alone excludes
   it (even `q`), and `-7` is not one of the four known bases.  The
   citation is correct.

4. **Elementary algebra in the four-repeat note.**
   - Mutual pair: `p^e+1 = 2q^h`, `q^f+1 = 2p^k`, `h = f` gives
     `p^e + 3 = 4p^k`; since `k <= e`, this forces `p^k = 3` and `q^f = 5`,
     a repeated value below `9`.  Correct.
   - Order-three deficit 7 or 15: `b^2-b+1 = 7` gives `b = 3`;
     `b^2+1 = 10` gives `b = 3`.  Correct.
   - One high row: with `c = C_S - 3 >= 13`, `z >= 2^13 - 1 = 8191`, and
     `32*2^c/(2^c-1)^2 < 1`.  `A_S <= (10/9)(26/25)(50/49)(122/121) < 8/5`
     gives `5 < D_S/z < 9`, hence `D_S = 7z`.  Correct.
   - `C_S >= 16`: `A_S > 1` gives odd `D_S <= 2^{C_S}`; the replay covers
     every odd `D_S <= 61439 >= 2^15`, so `C_S <= 15` is impossible.
     Correct.

5. **Case coverage.**  After strong connectivity and the all-high and
   three-high exclusions, the high-row count is 0..4.  Zero high has
   `C_S = 4 < 16`, excluded by the replay.  One, two and four high rows are
   in the linked sub-notes.  No width-eight note declares an open
   sub-case (checked by text search and by reading each conclusion).

## Finding: one stale count assertion

In `erdos1052-width8-three-repeats.md` the final replay asserts

```python
assert (primes, states) == (5234, 5731266)
```

Re-running it gives `primes = 5615`, `states = 5731266` (the exact state
count matches).  The mathematical content -- every residual tuple at a prime
transfer in `[4097, 61440)` contains a simple prime -- holds with zero
violations over all 5615 prime transfers.  The count 5234 appears to be a
bookkeeping error in the note (no nearby range `[lo, hi)` reproduces it),
not a gap in the exclusion.  Suggested fix for the upstream note: replace
`5234` by `5615` after re-confirming the range.

## Verdict

No gap was found in the width-eight chain by this audit.  The conclusion
"binary transfer is uniformly bounded through residual width eight" was not
re-proved; it was checked against its executable evidence, its external
citation and its elementary steps, and these are consistent.
