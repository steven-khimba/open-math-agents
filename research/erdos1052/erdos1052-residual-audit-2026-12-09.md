# Residual family audit (2026-12-09)

Scope: the 16 `erdos1052-residual-*.md` notes and their 101 companion
scripts.  The scripts were already swept by the full-tree campaign; this
audit targets the notes' exact claims and the one replay that certifies the
primorial bound.

## Executable evidence

`erdos1052-residual-primorial-bound.py` (the replay named by
`residual-primorial-bound.md`): **exit 0** --

    The residual cost cap excludes exactly u=2 and u=7 for powers of three.
    Fourth-power primorial family: explicit residual cap below 16/9 for x >= 2^40.

## Exact claims re-derived

- `residual-parity.md`: `sum_{s>=6} (1+s/4)/4^(s+2) = 31/(9*4^8)` verified
  exactly (partial sums plus a rigorous geometric tail bound of order
  `4e-36`).
- `residual-primorial-bound.md`: `699795210240/345759596039 = 2.02393... > 2`
  exactly.

## Not re-derived

The mantissa covering `W(T_x) <= 9/8` for one of `j = 0..6` at every prime
`x >= 2^40` (the replay checks the finite inequalities; `P_x` itself is far
too large to compute directly), and the structural width arguments.

## Verdict

The certifying replay passes and the concrete arithmetic is exact; no
mismatch found.
