# H1 targeted exact ILP: no solutions for the seven survivors with `a <= 160` (2026-12-10)

## Method

`experiments/h1_targeted_ilp.py`.  For fixed survivor `z` and binary
exponent `a`, the support of any H1 solution is contained in the closure of
`{z} ∪ {prime factors of 2^a+1}` under odd prime factors of `p+1` (simple
successors) and of `z^2+1`.  Columns are `(z,2)` (fixed) and `(p,1)` for
closure primes `p`; no other exponents occur in H1.  Valuation rows and the
dyadic row are exact (as in `experiments/ilp.py`).  There is **no component
box and no width cap**: infeasibility for `(z,a)` is unconditional.
Control: `(z,a) = (3,1)` returns the solution `[(3,2),(5,1)]`, i.e. `n = 90`.

## Results

* **`a <= 160`, all seven survivors** `z in {3,5,11,139,181,199,271}`:
  every instance INFEASIBLE except `(3,1)` giving `n = 90`.  (Runtime: `z=3`
  57s, the other six together under a second — CP-SAT propagation from the
  fixed `(z,2)` column saturates the forced rows immediately.)
* **`161 <= a <= 320`:** completed for `z = 3` and `z = 5` except a list of
  `TIMEOUT_FACTOR` values (15s alarm in factorisation): for `z=3`,
  `a in {197,212,224,226,227,233,237,239,242,244,257,259,260,262,265,269,271,272,274,276,287,293,298,302,303,304,307,310,311,312,313,314,317,318,320}`;
  for `z=5`, the same list from `212` onward plus `261`.  All completed
  instances are INFEASIBLE.  `z=11` was completed through `a=276` with the
  same timeout pattern before the session limit; `z=139,181,199,271` were
  not run in this range.

The timeouts are identical across `z` because they occur in factoring
`2^a+1` itself: for prime `a` the cyclotomic factor `Phi_{2a}(2)` can be a
semiprime with both factors `> 10^15`, where sympy's Pollard/ECM does not
finish in 15s.  These `a` are **not** claimed resolved.

## Update: PARI backend re-run of `161 <= a <= 320` for `z = 3, 5`

The factorisation backend was switched to PARI/GP `factor()` (commit
`693b4e1`; sympy timed out on seed/successor factorisations where GP
succeeds instantly).  Re-running `161 <= a <= 320` for `z = 3` and `z = 5`
with the GP backend (180s per-instance alarm) completed in 640s / 240s:
**every instance INFEASIBLE except `a = 269` and `a = 312`, which timed out
at both `z = 3` and `z = 5`** (same `a` values, so the bottleneck is again
factorisation of `2^a+1` or a successor, now inside GP/alarm limits).
Spot checks at `a = 227, 233, 239, 257, 311, 313` (previously timeouts under
sympy) are all INFEASIBLE under GP.  Remaining for this range: `a=269,312`
at `z=3,5`, and `z in {11,139,181,199,271}` not yet re-run with GP.

## Status

* H1: 204 primes → cascade → 11 → abundance `K>2` → 7 primes → exact ILP:
  no solutions with `a <= 160` (except `n = 90`), and no solutions for most
  `a <= 320` at `z = 3, 5` subject to the timeout list above.
* The structural analysis (`erdos1052-h1-seed-forest-identity-2026-12-10.md`)
  shows abundance is automatic given the forest, so further progress needs
  either larger ILP ranges (with algebraic `2^a+1` factorisation) or a
  bound on `a` from the root-product equation
  `2^a + 1 = z^eps * prod(roots)`.
* H2 large exponents and the width-nine cases are unchanged.  Leases for
  H1/H2 still return 404; PR #228887 still open.
