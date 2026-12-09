# Terminal-component-determinant audit (2026-12-09)

Scope: `erdos1052-terminal-component-determinant.md`.  Method: re-derive
every concrete claim exactly; no executable blocks or companion scripts exist
in the note.

## Verified exactly, no mismatch

- **The five known UPNs**: all unitary perfect; 90 = 2·3²·5; Wall's number
  has sole repeated origin 5 (exponent 4).
- **90**: sole repeated origin 3, simple child 5, `M = [1]`, `c = [2]`,
  `A_3 = (10/9)(6/5) = 4/3`, equation `2^2/3 = 4/3`.
- **Wall's number**: simple descendants 79, 157, 313 (supplier chains
  79→5, 157→79, 313→157); `A_5 = 128/125` exactly
  (`(626/625)(80/79)(158/157)(314/313)`); `c = [7]`; `M = [3]`;
  `2^c * D / w = 2^7 * 5 / 5^4 = 128/125`.
- **Local example `5^2→13→7`, `7^2→5^2`**: `M = [[2,-1],[-2,2]]`,
  `H = [[2,1],[2,2]] = adj M`, `Delta = 2`, `c = (2,1)`,
  `A = (28/25, 50/49)`, `(28/25)^2 (50/49) = 2^5/5^2`,
  `(28/25)^2 (50/49)^2 = 2^6/7^2`, `h_7 = 1`, `X = 13 < 7^2`.
- **General statements** on the examples and 283 random valid matrices:
  `Delta` a positive integer with
  `Delta = det(I-Q) * prod d_q`, `0 < det(I-Q) <= 1`, `Delta <= prod d_q`;
  `M = (I-Q) diag(d)`, `M^-1 = diag(1/d) (I-Q)^-1`,
  `H = Delta M^-1 = adj(M) >= 0`, `H_pp > 0`, `H_pq <= H_pp`; the `u_q`
  identities; group identities `w A_w = 2^{c_w} D_w`, `prod D_w = prod q^{e_q}`,
  `1 < A_w < 2`; and the scalar inequalities (all exact integer comparisons).

## Two harmless remarks

- The inequality `m_p log2/log p < 2h_p` is not implied by `m_p < 3h_p log p`
  alone (that gives about `2.079 h_p`), but it follows from the stronger
  premise `X >= 3 > 2/log 2`; the note's use is fine.
- For Wall's number `e_5 = 4`, so `M = [3]` comes from `V_55 = 1`, and
  `128/125 = 2^7/5^3` is the reduced value of `2^c D / w` with `w = 5^4`.

## Verdict

Every concrete claim checks out exactly; the determinant/adjugate bounds
held in all examples and in 283 random valid configurations.  No mismatch.
