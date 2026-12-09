# Compressed-suppliers audit (2026-12-09)

Scope: `erdos1052-compressed-suppliers.md`.  Method: re-derive every
concrete claim exactly and run the cited certificate.

## Results

- **No Python blocks** in the note itself.
- The cited certificate `erdos1052-small-binary-transfer.py` runs and its
  internal assertions pass.  Quoted statistics:
  - odd transfers 56 (3..113): matches;
  - binary forest states 2,961, greatest horizon 1,697, complete seeds 14,
    solution set {90}: all match;
  - **residual states: the note says 301,110; the current script prints
    41,395** (a stale count -- the script was evidently optimised after the
    note was written; the mathematical conclusion, the unique solution
    `90` at transfer 3, is reproduced).
- **Central group identities** `w A_w = 2^{c_w} D_w`, `prod D_w = prod q^{e_q}`,
  `sum c_w = a+1`, `prod A_w = 2` hold exactly on all five known UPNs.  The
  `1 < A_w < 2` inequality fails only for `6, 60, 87360`, which have no
  repeated odd prime power and lie outside the note's hypothesis.  For
  `90` and the `2^18` number the full bookkeeping (`C = a - floor log2 D`,
  residual abundance `2^b/D`, equation (3)) matches exactly.
- **All other concrete claims OK, no mismatch:** the `m=3` descent, the
  `I = 3 or 35` classification, the gap five/seven/nine exclusions, the
  discriminant intervals, the `p >= 23` three-vertex inequalities, the
  layer recursion and `lambda_d` roots, the `g_d` expansions and congruence
  classes, the pure binary layer bounds, the `J`-bounds, the residual
  enumeration algebra, the height cut, the LTE/Zsigmondy examples, and the
  certificate constants (including `128/65 = (4/3)(6/5)(8/7)(14/13)` and
  the gap-three prime-power exception `125 = 5^3`).
- One sharpening, not an error: the endpoint `q/(1+q^-k) > 2` is exactly
  `2` at `(q,k) = (3,1)`; the needed `A_d >= 2` conclusion still holds.

## Verdict

Arithmetically sound on the evidence available; the only discrepancy is
the stale residual-state count in the note, which does not affect the
conclusion.
