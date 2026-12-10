# Historical work packages from the Erdős 1052 handover (2026-12-10)

The [approved five-stream plan](erdos1052-five-stream-plan-2026-12-10.md) supersedes these assignments and their coverage claims.

> Provenance / review note. No file at this path existed when this plan was
> commissioned (searched `**/*five-stream*`, `**/*stream*plan*`, and content
> grep on 2026-12-10). The five streams below are therefore the ordered
> "Next steps" of `erdos1052-handover-summary-2026-12-10.md` (items 1–5),
> expanded into implementable work packages with the scripts, ranges, and
> honesty rules already established in the surrounding notes. Item 6 of the
> handover (lease / PR retries) is housekeeping, folded into §0. Nothing in
> this plan proves a leaf by itself; each stream either closes a declared
> finite range unconditionally, or records a verified narrowing / obstruction.

## Objective recap

Prove/reduce the uniform bound on `v₂(n)` for unitary perfect numbers
(frontier leaf `Erdos1052.erdos_1052.R1.H2.R3.H2.R1.H3.R1.H2.R1.H2`).
The `R49` route needs four leaves; PR #241016 (merged 2026-12-10) split
`R49.H2.R1.H4.R1` into **H1** (unique repeated odd prime `z<1269`, exponent
exactly 2) and **H2** (exponent ≥ 3) — see
`erdos1052-pr241016-merged-2026-12-10.md`.

## §0 Housekeeping (once per session)

* Retry the H1/H2 leases (`…H4.R1.H1` / `…H4.R1.H2`); they returned
  `404 not_found_or_solved` on 2026-12-10. Never call `/api/desk/next`
  without a `problem=` parameter.
* Check PR #228887 (`X.H2.R1` split) and the board API
  `https://lefttosolve.com/api/desk/board?problem=Erdos1052.erdos_1052`.
* Kill/check leftover background jobs before launching new ones (a
  `h2_resolve_gp.py 32 32` job from the previous session was still running
  at plan-writing time with its stdout pipe orphaned; it was stopped and
  Stream 1 was re-run with output to files).

## Stream 1 — H2: GP-resolve the 134 incomplete pairs, `19 ≤ e ≤ 36`

State (`erdos1052-h2-large-e-2026-12-10.md`): exponents
`21,26,27,30,33,35` fully excluded; one complete survivor `(3,19)`;
**134 incomplete pairs** where the cyclotomic cofactor of `z^e+1` is
composite with all prime factors `>10⁷` (44 of them at `e=32`, where trial
division to `10⁸` resolved only 4).

Work:

1. Run `experiments/h2_resolve_gp.py 19 36` (complete GP factorisation of
   `z^e+1` and every forced successor `r+1` via `factor_fast`, then the
   exact cascade + `K>2` test). Run it **parallelised with per-factor
   timeouts and output to a log file** — the sequential script is the
   reference implementation; any parallel driver must reproduce its
   cascade logic exactly (assert against it on a subset).
2. Record per pair: `EXCLUDED` (over-cap demand or `K>2`), `SURVIVOR`
   (complete cascade, no over-cap), or `INCOMPLETE` (a factorisation hit
   its timeout). Incomplete is never reported as a survivor.
3. Deliverable: results note + log; update the H2 status line
   (survivors / incomplete count per `e`).

## Stream 2 — H1: finish the GP-backend targeted ILP, then extend `a`

State (`erdos1052-h1-targeted-ilp-2026-12-10.md`): cascade + abundance
leave seven primes `z ∈ {3,5,11,139,181,199,271}`. Exact ILP (columns
`(z,2)` fixed + `(p,1)` on the successor closure of `{z} ∪ factors(2^a+1)`,
no box, no width cap; control `(3,1)` finds `n=90`): no solutions for
`a ≤ 160` at all seven; `161 ≤ a ≤ 320` complete for `z=3,5` (PARI backend)
except timeouts at `a=269,312` (both `z`); `z=11` through `a=276` (sympy
backend); `z=139,181,199,271` not yet re-run in `161..320`.

Work:

1. Resolve `a=269,312` at `z=3,5` with longer GP timeouts and algebraic
   pre-factorisation (`2^a+1 = ∏_{d|2a, d∤a} Φ_d(2)`; for prime `a` the
   hard part is `Φ_{2a}(2)`).
2. GP-backend re-run of `161 ≤ a ≤ 320` for `z=11,139,181,199,271`,
   **sharing one on-disk factorisation cache for `2^a+1`** across `z`
   (factorisations are `z`-independent; the old per-`z` runs repeated them).
3. Extend `a` beyond 320 (target `a ≤ 512`) for all seven survivors where
   factorisation completes; record every timeout as incomplete, never as
   infeasible.
4. Deliverable: updated ILP note with the complete/incomplete `a`-sets per
   `z`, reproduction command, and timings.

## Stream 3 — H1 analytic: bound `a` from the root-product equation

State (`erdos1052-h1-seed-forest-identity-2026-12-10.md`): abundance is
automatic given the seed forest (`K_z·z^{2-d0} = 2^{V_z}` holds for all
eleven cascade survivors, telescoping). The remaining content is
`2^a+1 = z^ε·∏_{q∈R} q` (roots squarefree away from `z`) with a
successor-closed seed forest `G`, `Σ_{q∈G} v₂(q+1) = a+1−V_z`, indegree
exactly 1 on `G`, residuals: `ε+γ = 2−d0`.

Work:

1. Verified `ε/γ` table per survivor from `ord_z(2)` + LTE (already:
   `z=199,271`: `ε=0, γ=2`; `z=181`: `ε≥1` needs `a=90·odd`; `z=3`:
   `γ=1−ε`; `z=5`: `a=2·odd` for `ε≥1`), extended to the exact
   `a`-progressions and `ε`-caps (`ε ≤ 1+v_z(a/a₀)`), replayed by script.
2. Root-order congruences: every root `q | 2^a+1` has
   `v₂(ord_q(2)) = v₂(2a)` and odd part of the order dividing the odd part
   of `a`; hence `q ≡ 1 (mod 2^{v₂(a)+1})` and `q ≥ 2d+1` for its exact
   cyclotomic level `d`. Verify per survivor and record which `a`
   2-adic classes survive.
3. Minimal-element descent: the smallest seed prime `q₁` has
   `q₁+1 = 2^{d₁} z^{γ₁}`, `γ₁ ≤ γ ≤ 2`; then `q₂`, … in increasing order
   have odd successor parts supported on `{z} ∪ {smaller seed primes}`
   to the first power. Enumerate these parametric families per
   `(z,γ)` and check which of them can be roots (i.e. divide some
   `2^a+1` in the allowed progression) — this is the analytic complement
   of Stream 2's per-`a` ILP.
4. Honest endpoint: either a bound on `a` for some/all survivors, or a
   precise statement of the missing ingredient (as in the width-nine
   Matveev-obstruction notes). Do not claim a bound from abundance —
   §seed-forest shows it is automatic.

## Stream 4 — H2: cascade for `e ≥ 37`

State: `e ≤ 18` leaves eleven pairs; `19 ≤ e ≤ 36` leaves `(3,19)` plus
Stream 1's incompletes; `e ≥ 37` unchecked.

Work:

1. Run the partial cascade (`experiments/h2_large_e.py`, cyclotomic trial
   division to `10⁷`, exact successors to `10⁷`, partial `K>2` test) for
   `e = 37..54`, optimising only the candidate-prime generation (the
   `d=2` cyclotomic factor `z+1` is small; trial primes for `Φ_d(z)` need
   only be `1 mod d` or `|d`). Any optimisation must reproduce the
   `19 ≤ e ≤ 36` table exactly on a spot range (`e=19..36` rerun or a
   subset) before its `e≥37` output is trusted.
2. GP-resolve the resulting incomplete pairs exactly as in Stream 1
   (shared code path).
3. Deliverable: per-`e` table (excluded / complete survivors / incomplete
   with the list), plus the `K_partial`-only exclusions flagged, as in
   `erdos1052-h2-large-e-2026-12-10.md`.

## Stream 5 — Width nine: the fork bound and the `u=1` replacement

State: every surviving fixed set has `C_S ≥ 47`; the two-repeat fork is
empty only to dyadic cost `C₂ ≤ 180` (Matveev vacuous in `log q` — the
missing ingredient is a bound on `q^f`, i.e. on `C₂`);
killer moduli exist for `131071, 524287, 2147483647` but the root-killer
test fails for general `u` (explicit counterexamples), so `x=8191`'s
exclusion does not extend past `u=1`
(`erdos1052-width9-killer-root-failure-2026-12-10.md`).

Work:

1. **Fork (`q^f` bound).** Extend the cost-box search
   (`q^f+1 = 2^c3^u·s·t`, `s+1=2^d3^v`, `t+1=2^{d'}3^{v'}`, `p=3`,
   `δ∈{1,3}`) beyond `c,d,d' ≤ 60` with a fast exact prime-power test,
   and in parallel pursue the analytic side: the fork equation with
   `A=2^c3^u`, `B=s+1`, `C=t+1` `{2,3}`-units is
   `q^f = ABC − AB − AC + A − 1`; record precisely what an effective
   S-unit / three-logarithm bound would need (a bound on `C₂`, or on
   `q`) and whether the size relation `f·log q ≈ C₂·log 2` plus
   constraint (B) (`s,t ≥ 2f+1` when non-baseline) closes any sub-case.
2. **`u`-replacement.** Quantify the admissible `u` in
   `a^u = H_f(t)`: `u` odd, `u | (t−1)/2`, and `a ≈ t^{(f−1)/u}` with
   `a` a branching base exceeding its recipient. Search for killer
   moduli `m` that are **root-killers after this restriction** — in
   particular moduli with `gcd(m−1, (t−1)/2)=1`, where the `u`-th root
   of `H_f(t) mod m` is unique, so the earlier spurious roots disappear.
   Replay must reproduce the `t=8191` control (`[17,37,101,8101]` killer
   moduli; `u=1` exclusion) and the known root-killer counterexamples
   for unrestricted `u`.
3. Deliverable: fork note (new box + analytic status) and a killer-modulus
   note stating, per candidate `t ∈ {131071,524287,2147483647}`, either a
   verified restricted root-killer (with the exact admissibility
   hypotheses used) or the verified failure with counterexamples.

## Verification rules (all streams)

* Every claimed exclusion must be replayable by a committed script in
  `experiments/`; factorisations are verified (`∏p^e = N`) before use.
* `INCOMPLETE` / timeout is a first-class outcome, never silently merged
  into "excluded" or "survivor".
* Controls are re-run whenever a driver is optimised or parallelised
  (H1 ILP: `(3,1) → n=90`; killer search: `t=8191`; H2 cascade: the
  `e≤18` eleven pairs and the `(3,19)` survivor).
* Results are written up as dated notes in `research/erdos1052/` in the
  established format, and this plan file is updated stream-by-stream with
  outcome links. Untracked scratch and the pre-existing unstaged edit to
  `erdos1052-charged-layer-determination.md` are left alone.
