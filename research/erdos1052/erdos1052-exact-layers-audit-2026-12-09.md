# Exact-prime-power-layers audit (2026-12-09)

Scope: `erdos1052-exact-prime-power-layers.md`.  Method: re-derive every
step exactly; numeric comparisons done with exact rationals.

## Main claim

For `a = Q l^j` (`Q` a power of two, `l` odd prime), layers
`L_i = M_i/M_{i-1}`, `M_i = 2^(Q l^i) + 1`: if `Q >= 64` and the transfer `D`
is a product of a subset of the layers, the subset contains `L_0 = 2^Q + 1`.

## Verified steps

- **Telescoping.** `prod L_i^(u_i) = prod M_i^(u_i - u_{i+1})` with
  `u_{j+1} = 0`, and `M_i = 2^(Q l^i) * (1 + 2^(-Q l^i))`, so
  `T = 2^E exp(delta)` with the stated `E, delta`.  OK.
- **First coefficient.** `u_0 = 1`, so the first nonzero `c_i = u_i - u_{i+1}`
  is `+1`.  OK.
- **`delta` bounds.** At the first index `t` (`b = Q l^t`), the positive
  term is `log(1 + 2^-b) >= 2^-b / 2` (valid since `log(1+x) >= x - x^2/2
  >= x/2` for `0 < x <= 1`).  The remaining terms have absolute sum at most
  `sum_{i>t} 2^(-b 3^(i-t)) <= 2^(1-3b)`.  Hence `0 < delta < 2^(1-Q)`
  (using `b >= Q` and `2^-b (1 + 2^(1-2b)) <= 2^(1-Q)`).  OK.
- **`C - E = 1`.** `A_F = 2^(C-E) exp(-delta) in (1,2)`.  `C-E = 0` would
  need `1 > exp(delta)`, impossible since `delta > 0`; `C-E >= 2` would
  need `4 <= 2 exp(delta)`, impossible for `delta < 1/2`.  So `C-E = 1` and
  `2 - A_F = 2(1 - exp(-delta)) < 2 delta < 2^(2-Q)`.  OK.
- **Against Theorem A.** `Q >= 64` gives `2^(2-Q) <= 2^-62 = 2.17e-19`, far
  below the stated gap `1/17645000000 = 5.67e-11`; even `Q >= 36` suffices.
  OK, conditional on Theorem A itself.
- **Reattachment.** From `2^C = (2^b+1) A_F`: `(1+2^-b) A_F = 2^(C-b)`, which
  lies strictly in `(1, 3)` since `A_F in (1,2)` and `b >= 1`; the only power
  of two there is `2`.  Graham then gives `b in {1,2,6}`, and with
  `b = a/l` the top-layer transfer needs `a/l in {1,2,6}`.

## External inputs not re-verified here

Hargrave's Theorem A (the strict gap `> 1/17645000000` below abundance 2 for
closed squarefree configurations) and Graham's classification `b in {1,2,6}`.
Both are merged-project citations; the steps using them are correct given
their statements.

## Verdict

Every internal step is exact and correct.  No mismatch found.

Relation to `erdos1052-layer-count-of-a-new.md`: this note is the special
case `M = l^j` (`j+1 = tau(M)` layers) of the general layer decomposition.
