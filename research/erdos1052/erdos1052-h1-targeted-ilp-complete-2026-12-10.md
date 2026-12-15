# H1 targeted ILP completed to `a ≤ 320`, extended to `a ≤ 512` (2026-12-10)

Computational supplement to Stream 1 of
`erdos1052-five-stream-plan-2026-12-10.md` (the Lean/Hargrave route is
`erdos1052-h1-hargrave-bridge-2026-12-10.md`; this note is the independent
exact-ILP route of `erdos1052-h1-targeted-ilp-2026-12-10.md`, completed).
Replay: `experiments/h1_ilp_extend.py` with the shared cache
`experiments/reports/h1_factor_cache.json`; results
`experiments/reports/h1_ilp_161_320.json` and
`experiments/reports/h1_ilp_321_512.json`. Control `(z,a)=(3,1)` returns
`n=90` in every run. Factorisations are GP-verified (`∏p^e=N`);
`2^a+1` is factored cyclotomically as `∏_{d|2a, d∤a} Φ_d(2)` with pieces
shared across `a` and across `z`.

## `a = 269, 312` resolved (z = 3, 5)

GP (long timeout) factored both completely:

* `2^269+1 = 3 · 424255915796187428893811 · 745280352191786358209397071708329198285057832384965565161`
* `2^312+1 = 97·257·673·4993·94849 · 78919881726271091143763623681 · 13306320418205909319940605309019024034703545187073`

Both instances are INFEASIBLE at `z=3` and `z=5` (`reports/h1_269_312.json`).
These were the last timeouts in the `161..320` range at `z=3,5`.

## `161 ≤ a ≤ 320`: complete for all seven survivors

GP-backend re-run for `z=11,139,181,199,271` (shared factor cache):
**all 800 instances INFEASIBLE, no timeouts** (`h1_ilp_161_320.json`).
Combined with the earlier results, H1 has **no exact-ILP solutions with
`a ≤ 320`** at any survivor `z ∈ {3,5,11,139,181,199,271}`, except the
known `n=90` at `(3,1)`. Each instance is unconditional (no component
box, no width cap): support is contained in the successor closure of
`{z} ∪ factors(2^a+1)`, columns are `(z,2)` fixed and `(p,1)`, valuation
and dyadic rows exact.

## Extension `321 ≤ a ≤ 512`

Pre-factorisation of the 358 distinct `Φ_d(2)` pieces (`h1_prefactor.py`,
8 workers, 180s/piece): 166 factored, **66 pieces timed out**, affecting
66 values of `a`. ILP run (cache-only for `2^a+1` pieces,
`H1_CACHE_ONLY_2A1=1`; 20s GP timeout for successor factorisations):

* per survivor `z`: **114 INFEASIBLE, 78 INCOMPLETE_FACTOR**;
* the incomplete set is **identical for all seven `z`**:
  the 66 `Φ_d(2)`-timeout values (below) plus 12 values whose seed
  successor closure hit a hard `p+1` factorisation
  (`356,388,408,424,431,433,448,451,452,472,477,500`);
* no solutions found in the completed range.

`Φ_d(2)`-timeout `a` values: 331, 332, 346, 353, 361, 365, 368, 373, 379,
380, 382, 383, 384, 394, 398, 400, 401, 404, 406, 407, 409, 419, 422, 427,
428, 434, 436, 437, 439, 440, 442, 443, 446, 454, 457, 458, 460, 461, 463,
464, 466, 467, 473, 475, 476, 478, 479, 481, 482, 483, 484, 485, 487, 488,
491, 493, 494, 496, 497, 499, 502, 503, 508, 509, 511, 512.

The 12 successor-timeout values were retried with 600s GP timeouts
(`h1_retry_succ.py`); see the log `reports/h1_retry_succ.log` for the
per-`a` outcome and re-run any recovered `a` with the driver (it skips
INFEASIBLE entries and overwrites incomplete ones).

## Scope

This is a bounded computation, not a proof of H1: `a ≥ 513` and the
78 incomplete values per `z` above are unchecked, and the analytic
obstruction (seed forest; `erdos1052-h1-analytic-root-product-2026-12-10.md`)
is exactly that no current argument bounds `a`. The Lean/Hargrave route
(Stream 1) is the one aimed at finiteness of the leaf itself.
