# Bounded-denominator-finiteness audit (2026-12-09)

Scope: `erdos1052-bounded-denominator-finiteness.md`.  Method: re-derive the
elementary steps exactly; the note has no executable blocks (prose only).

## Re-derived exactly

- **Odd prime factor of `p^e+1`** (`p` odd): for even `e`, `v2(p^e+1) = 1`
  so the odd part is `(p^e+1)/2 > 1`; for odd `e >= 3`,
  `(p^e+1)/(p+1)` is an odd integer `> 1`.  Both differ from `p`.
- **Two repeated rows impossible.**  From `p^e+1 = 2^c q^h`,
  `q^f+1 = 2^d p^j` (`h <= f`, `j <= e`) reciprocity gives `c = d = 1`.
  If both receiving inequalities are strict,
  `p^(e-j) q^(f-h) < 4` (from `p^e < 2q^h` and `p^j > q^f/2`), impossible
  for odd primes.  If `h = f`, substitution gives `p^e + 3 = 4 p^j`, so
  `p^j | 3`, and `q^f = 2p^j - 1 = 5`, not a repeated prime power.
- **A return forces `(p^e, q) = (9, 5)`.**  `p | 2^c+1` (reduce both
  equations mod `p`).  If `c >= 2` then `e` is odd and `2^c | p+1`, so
  `p <= 2^c+1 <= p+2`, forcing `2^c = p-1` and then `2^c | 2`, contradiction.
  Hence `c = 1`, `p = 3`, `e` even, and `3^(e-1)+1 = 2^(d+1)` forces
  `e = 2` (the quotient by 4 is odd) and `q = 5`.
- **No return forces Mersenne bases.**  `q + 1 = 2^d`, so `q = 2^d - 1`.
- **Exact enumeration of the two-row system** with the context hypothesis
  `e >= 2` (the base `p` is repeated), `p <= 60`, `q <= 200`, `e <= 12`:
  - with a return (`u > 0`): exactly `(p^e, q) = (9, 5)`;
  - without: exactly `(p^e, q) = (27, 7)`.
  This matches the note exactly.  (Without `e >= 2` one also gets `e = 1`
  pairs such as `(5, 3)`, which the context excludes since a repeated row
  has exponent at least two.)
- **The induction.**  `y_{j+1} <= D * prod_{i<=j} y_i` gives
  `y_i <= D^(2^(i-1))` (base `y_1 <= D`, step
  `prod_{i<=j} y_i <= D^(2^j - 1)`), hence `T <= D^(2^(k-1))`; and
  `T^(1/d)/log(2T)` is eventually increasing for `d = 2^(k-1)`, so `T` is
  bounded effectively.

## External inputs (not re-proved)

Ridout's restricted-denominator approximation theorem (1957), Schlickewei's
`S`-adic Subspace Theorem (1977), Matveev's rational linear-forms bound.
The constant `B = (2k(1+T))^(k+2)` is a definitional bound, not an
independent claim.

## Verdict

No mismatch found in anything checkable in isolation; the finite
classification was verified exactly.  The deep analytic steps rest on the
cited theorems.
