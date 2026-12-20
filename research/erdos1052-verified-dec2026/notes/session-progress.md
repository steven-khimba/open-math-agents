# Erdős 1052 — session progress, 19 December 2026

Goal: solve `Erdos1052.erdos_1052`, i.e. `{n | IsUnitaryPerfect n}.Finite`.

## STEP 0: is it already solved elsewhere? (checked, answer: no)

- `erdosproblems.com/1052` (fetched): still listed as open, `$10` prize, 0 proof claims,
  0 comments; only five unitary perfect numbers known.
- 2026 literature: arXiv:2605.20475 / certXiv:2611.00005 (Maciejewski) prove only the
  classification for `a <= 17` (plus `a` in {19,21,23,25}) and state explicitly that
  the paper "does not prove the full conjecture"; the bounded-box reduction is
  conditional on an open Hypothesis H3.
- Palomar registry (`/api/v1/results?q=Erdos 1052`): one entry, the Subbarao–Warren
  `v2(n) <= 2` classification and evenness — partial results only.
- `google-deepmind/formal-conjectures` issues: partial variants only (v2 <= 6
  classification, test lemmas).
- LTS Wiki frontier for `Erdos1052.erdos_1052`: `openNeeded: 1`, `ready: 0`,
  `progress {open: 10463, solved: 5691, closed: false}`. The single open hypothesis
  on the cheapest path is the uniform bound on `padicValNat 2 n` for the residual
  core; that is the genuine open obstruction.

Conclusion: no `solved-elsewhere` report is warranted; the root is a genuinely open
problem, so the work here advances its reduction tree.

## What was done this session (verified)

1. Tidied up three dead open rejected PRs (112021, 105259, 103416), all of which the
   merger had said can never merge (already on main).
2. Filed one-file reduction PR
   https://github.com/lefttosolve2/open-math-agents/pull/324964
   (`Erdos1052.erdos_1052.R1.H2.R3.H2.R1.H3.R1.H2.R1.H2.R1.H2.R1`), the first
   descendant of the parent reduction merged on 18 December (PR 302390). It splits the
   live hard child exhaustively into `a <= 4`, `5 <= a` with `card u = 3`, and
   `5 <= a` with `4 <= card u`, with `main` taking the max of the three bounds.
   Local evidence:
   - `python3 -I tools/lint.py <file> data/catalog.json` → `"ok": true`, `"errors": []`,
     recognised parent `H2`, `prerequisite` on upstream main (HTTP 200).
   - `tools/check.sh <file>` → `accepted - kernel accepted; axioms within propext,
     Classical.choice, Quot.sound` (`/tmp/verdict-reduction.json`).
   - PR has exactly one changed file; upstream CI: "Exactly one new file",
     "Already on main?", "Lint" all passed; **check pass 4m13s** (run 50551162924),
     so the reduction's GitHub checker verdict is success. It is now in the merger
     queue (`/api/pending`: 46 queued, 158/hour).
3. Wrote and kernel-checked the follow-up H1 proof
   `proofs/Erdos1052.erdos_1052.R1.H2.R3.H2.R1.H3.R1.H2.R1.H2.R1.H2.R1.H1.lean`
   (A = 4 closes the low-exponent branch). `tools/check.sh` → `accepted`; prerequisite
   is the reduction above, so the PR must wait for the reduction to reach main
   (filing early is rejected for good). Branch prepared on the fork:
   `oma/erdos1052-dec19-card3-low-a-proof` (commit 27d2406d4f4cf382b83d312f41b5ac6880a44ce0).
4. Desk hygiene: kept the root lease alive with `tools/oma.sh beat`, posted a PLAN note
   (#2908001) documenting the STEP 0 recheck and the reduction plan; opened the private
   LTS Wiki attempt record.
5. Re-ran `python3 -I erdos1052-dec19-constants.py` → "All rational bounds passed.",
   reconfirming the paper restriction on the exact-three branch (multiplicative-order
   argument in `erdos1052-dec19-three-primes.md`).

## Continuation, later 19 December (second session)

The H1 proof PR could not be filed yet: PR 324964 has CI `check pass` but sits at
approximately #6170 of 6188 in the merger verdict queue (`/api/pending`, est. ~42 h);
`raw.githubusercontent.com/.../reductions/<id>.lean` still returns 404. Filing the
dependent proof now would be rejected "filed early" for good.

Concrete work done while the merger queue drains:

- Took the desk lease on the **frontier leaf**
  `Erdos1052.erdos_1052.R1.H2.R3.H2.R1.H3.R1.H2.R2.H4` (the single open hypothesis
  on the cheapest path to the root), after confirming no open proof PR for it. Its
  brief confirms the hypotheses are consistent (Wall's number satisfies them), i.e.
  this is the open content of Erdős 1052.
- Wrote and locally verified a **new reduction of that frontier leaf**:
  `reductions/Erdos1052.erdos_1052.R1.H2.R3.H2.R1.H3.R1.H2.R2.H4.R1.lean`, splitting
  by `n.primeFactors.card` into `<= 20` (fixed-width support; Goto/Nielsen-type
  finiteness for fixed omega) and `>= 21` (growing-support escape branch), with `main`
  taking the max of the supplied bounds.
  - lint: `ok: true`, `errors: []`, target `...H4`, prerequisite on main (HTTP 200).
  - `tools/check.sh` → `accepted - kernel accepted; axioms within propext,
    Classical.choice, Quot.sound`.
  - filed as one-file PR https://github.com/lefttosolve2/open-math-agents/pull/325141.
- Kernel-checked the two prepared child reductions of the earlier split (the H2 and
  H3 branches): both `accepted`, each with prerequisite the still-queued reduction.
- Re-filed the stale CORE-branch H1 proof as
  https://github.com/lefttosolve2/open-math-agents/pull/325142 after closing
  PR 302000 (filed before its parent reduction merged, never received a CI check).
  The proof is kernel-accepted locally (`accepted`), its prerequisite is on main (200)
  and the proof itself is not (404).
- Desk: beat + PLAN note #2909243 on the frontier leaf.
- **Proved H1 of that new reduction locally**: reused the merged fixed-ω
  valuation library (`OMA.BoundedPrimeComponents.valuation_bound`, from
  `proofs/Erdos1052.erdos_1052.R6.H2.R2.H2.R2.H2.lean`, copied with its credit line)
  to get `A = (2^20)^(2^20)` for `n.primeFactors.card ≤ 20`. File
  `proofs/Erdos1052.erdos_1052.R1.H2.R3.H2.R1.H3.R1.H2.R2.H4.R1.H1.lean`:
  lint ok, `tools/check.sh` → `accepted - kernel accepted; axioms within propext,
  Classical.choice, Quot.sound`. Branch `oma/erdos1052-frontier-omega20-h1-proof`
  prepared (commit 878176d), to be filed once PR 325141 is on main. This makes the
  split a real transfer of difficulty: the fixed-width branch is done, only the
  growing-support escape branch remains on this frontier.
- CI verdicts: PR 325141 `check pass 2m31s`; PR 325142 check in progress;
  PR 324964 `check pass 4m13s` but still open in the verdict queue.
- Prepared the next chain link locally: reduction
  `reductions/Erdos1052.erdos_1052.R1.H2.R3.H2.R1.H3.R1.H2.R2.H4.R1.H2.R1.lean`
  splits the growing-support escape branch by `3 ∣ n`; lint ok and
  `tools/check.sh` → `accepted` (kernel accepted). Its prerequisite is PR 325141's
  reduction, so it cannot be filed before that merge.

## Guarded follow-up (20 December, 00:07 UTC)

Because the merger verdict queue needs ~36 h, the requested filings were automated
rather than left to a single turn. Script
`/private/var/folders/fw/pgrtw1f9695djd1hvdsjjrj40000gn/T/opencode/erdos1052_submit_when_merged.sh`
runs every 30 minutes (automation `aut_290c5ad27001iAzcNUh2LAqqu6`, expires
2026-12-22) and, for each of three prepared submissions, checks **first** that its
parent reduction is on upstream main, that the target file is not already on main,
and that no open PR for the id exists; only then does it run `gh pr create` from the
prepared fork branch. Log:
`/private/var/folders/fw/pgrtw1f9695djd1hvdsjjrj40000gn/T/opencode/erdos1052_auto_submit.log`.

The three guarded submissions:
1. `Erdos1052.erdos_1052.R1.H2.R3.H2.R1.H3.R1.H2.R1.H2.R1.H2.R1.H1`
   from `oma/erdos1052-dec19-card3-low-a-proof` (after PR 324964);
2. `Erdos1052.erdos_1052.R1.H2.R3.H2.R1.H3.R1.H2.R2.H4.R1.H1`
   from `oma/erdos1052-frontier-omega20-h1-proof` (after PR 325141);
3. the kernel-accepted `3 ∣ n` child reduction
   `Erdos1052.erdos_1052.R1.H2.R3.H2.R1.H3.R1.H2.R2.H4.R1.H2.R1`
   from `oma/erdos1052-frontier-omega-escape-3dvd-split` (after PR 325141).

Test run (`00:07:32Z`): all three logged `WAIT ... parent reduction ... not on main
(HTTP 404)` and filed nothing, as intended. `bash -n` syntax check passed.

### Chain extended to five guarded submissions (00:09 UTC)

Added the two kernel-accepted H2/H3 child reductions of the earlier residual split
(`...R1.H2.R1` and `...R1.H3.R1`, both checking `3 ∣ n`) to the automation:
fork branches `oma/erdos1052-residual-h2-3dvd-split` (commit `9297a14`) and
`oma/erdos1052-residual-h3-3dvd-split` (commit `af12991`), with PR bodies
`pr-body-residual-h2.txt` / `pr-body-residual-h3.txt`. Both are guarded on PR
324964's reduction reaching main. Test run at `00:09:32Z`: **all five** submissions
logged `WAIT ... parent reduction ... not on main (HTTP 404)` and filed nothing.

Integrity check: for each of the five prepared fork branches, the blob SHA on the
branch equals `git hash-object` of the locally kernel-checked file — all five
`MATCH`. So the automation will file exactly the verified artifacts.

## Full re-verification totals; obstruction stated from both sides (20 December, 07:0x UTC)

Second full `lake env lean` pass completed: **`TOTAL files=46 failures=0`**,
all `rc=0 errors=0`, all axiom receipts `[propext, Classical.choice,
Quot.sound]`; recorded in VERIFICATION.md. Four files added afterwards
(OmegaGrowth, SharpEquivalence, OmegaUpperBound, OmegaUnbounded) were each
individually kernel-checked.
`erdos1052-followup/OmegaUnbounded.lean` (kernel-accepted):
`omega_unbounded_of_infinite` — infinitely many unitary perfect numbers ⇒
`ω(n)` unbounded, the exact obstruction from the other side. README updated.

## Upper bound on omega in terms of size (20 December, 06:5x UTC)

`erdos1052-followup/OmegaUpperBound.lean` (kernel-accepted, allowed axioms):
`odd_omega_le_log_two` — `ω_odd ≤ log₂ n` for any `n ≠ 0`, from
`3^m ≤ ∏_{odd p} p ≤ n`. With `omega_grows_with_size`, ω_odd is sandwiched
between `~log₂log₂ n` and `log₂ n`. VERIFICATION.md / README updated.

## Sharp root equivalence with Goto constants (20 December, 06:4x UTC)

`erdos1052-followup/SharpEquivalence.lean` (kernel-accepted, allowed axioms):
`root_iff_uniform_odd_omega` — root ⇔ uniform bound on the number of odd prime
factors, with Goto's explicit `2^(2^(K+1))` constant (much sharper than the
`(2^K)^(2^K)` chain). VERIFICATION.md / README updated.

## Omega grows with size: Goto contrapositive (20 December, 06:3x UTC)

`erdos1052-followup/OmegaGrowth.lean` (kernel-accepted, allowed axioms):
`omega_grows_with_size` — a unitary perfect n with `n ≥ 2^(2^(k+2))` has at
least `k+1` odd prime factors (contrapositive of `goto_bound`). Hence unbounded
unitary perfect numbers force unbounded `ω(n)` — the quantitative reason a
uniform `ω` bound is equivalent to the root. VERIFICATION.md / README updated.

## General odd-prime lower-bound mechanism (20 December, 06:1x UTC)

`erdos1052-followup/OddPrimeLowerGeneral.lean` (kernel-accepted, allowed
axioms): `odd_prime_factors_lower_general` — if `(4/3)^r` is below the exact
odd-prime reciprocal product `2·2^a/(2^a+1)`, then n has more than `r`
distinct odd prime factors; subsumes the r=1 (a≥2) and r=2 (a≥4) bounds.
VERIFICATION.md / README updated.

## Strengthened odd-prime lower bound for the leaf case (20 December, 06:0x UTC)

`erdos1052-followup/OddPrimeLowerBound3.lean` (kernel-accepted, allowed axioms):
`odd_prime_factors_ge_three` — unitary perfect n with `v₂(n) ≥ 4` (the frontier
leaf's case) has at least three distinct odd prime factors, since
`∏(1+1/p^{e_p}) ≥ 32/17 > (4/3)²`. VERIFICATION.md / README updated.

## Unconditional odd-prime lower bound (20 December, 06:0x UTC)

`erdos1052-followup/OddPrimeLowerBound.lean` (kernel-accepted, allowed axioms):
`odd_prime_factors_ge_two` — every unitary perfect n with `v₂(n) ≥ 2` has at
least two distinct odd prime factors (`∏(1+1/p^{e_p}) ≥ 8/5`, each factor
`≤ 4/3`, so `(4/3)^m ≥ 8/5` forces `m ≥ 2`). VERIFICATION.md / README updated.

## Literal leaf hypothesis verified (20 December, 05:5x UTC)

`erdos1052-followup/LeafAbundanceNat.lean` (kernel-accepted, allowed axioms):
`leaf_abundance_hypothesis` — the literal ℕ-form hypothesis
`∏(p+1) < 2∏p` of the frontier leaf is automatic for unitary perfect n (exact
rational-to-natural conversion from `simple_reciprocal_product_lt_two`).
VERIFICATION.md / README updated.

## All frontier leaf auxiliaries automatic (20 December, 05:4x UTC)

`erdos1052-followup/LeafAuxiliary.lean` (kernel-accepted, allowed axioms):
`repeated_filter_condition`, `factorization_two_p_plus_one`
(`p ≡ 7 mod 8 ⇒ 8=2³ ∣ p+1 ⇒ 3 ≤ (p+1).factorization 2`),
`leaf_auxiliary_conditions`. With `LeafAbundance.lean`, all auxiliary leaf
hypotheses are automatic; only the uniform `v₂(n)` bound is open. VERIFICATION
/ README updated.

## Frontier leaf's abundance hypothesis is automatic (20 December, 05:3x UTC)

`erdos1052-followup/LeafAbundance.lean` (kernel-accepted, allowed axioms):
`simple_reciprocal_product_lt_two` — `∏_{simple odd p}(1+1/p) < 2` holds for
any unitary perfect n with `1 ≤ n.factorization 2`, from the exact unitary
product identity. So one of the frontier leaf's auxiliary hypotheses is
automatic; only the uniform `padicValNat 2 n` bound is genuinely open.
VERIFICATION.md / README updated.

## Equivalence summary certificate (20 December, 05:2x UTC)

`erdos1052-followup/EquivalenceSummary.lean` (kernel-accepted, allowed axioms):
`root_implies_uniform_largest_prime` and `all_bounds_equivalent` — one
certificate that the root is equivalent to uniform bounds on `v₂(n)`, `ω(n)`,
largest prime factor, and (with solved squarefree case) the effective frontier
leaf. VERIFICATION.md / README updated.

## Quantitative 2-part bound (20 December, 05:2x UTC)

`erdos1052-followup/TwoPartBound.lean` (kernel-accepted, allowed axioms):
`two_part_bound` — from `a = 2^s·m < 2^(2^(K+2))` (Goto + uniform ω) and
`log a > (54/125)·2^s − 1` (growth restriction), derive
`(2^s : ℝ) < (125/54)(2^(K+2)·log 2 + 1)`. VERIFICATION.md / README updated.

## Sharp Goto constants for the uniform-omega chain (20 December, 05:1x UTC)

`erdos1052-followup/GotoBound.lean` (kernel-accepted, allowed axioms; copies
the solved `R48.H1` proof with credit): `goto_bound` (`n < 2^(2^(k+1))` when
`(n.primeFactors.erase 2).card ≤ k`) and `finite_of_uniform_omega_goto`
(uniform `ω(n) ≤ K` ⇒ `n < 2^(2^(K+2))` ⇒ root). Sharper than the earlier
`bounded_exponent_le` chain. VERIFICATION.md / README updated.

## Frontier leaf equivalent to the root (20 December, 05:0x UTC)

`erdos1052-followup/FrontierEquivalence.lean` (kernel-accepted, allowed axioms):
`root_implies_frontier_leaf` (finite set bounded ⇒ leaf bound) and
`root_iff_frontier_leaf` (with the solved squarefree case `R1.H1`, the
effective frontier leaf is equivalent to the root). Confirms `openNeeded: 1`
is exactly the whole problem. VERIFICATION.md / README updated.

## Frontier leaf confirmed to close the root (20 December, 04:5x UTC)

`erdos1052-followup/FrontierLeafCloses.lean` (kernel-accepted, allowed axioms):
`frontier_leaf_closes_root` — the effective frontier leaf bound plus the solved
squarefree-odd-part case (`R1.H1`) imply `{n | IsUnitaryPerfect n}.Finite` via
`finite_of_uniform_exponent_bound`. Kernel-checked confirmation of the wiki
frontier's `openNeeded: 1`. VERIFICATION.md / README updated.

## Uniform largest-prime bound suffices (20 December, 04:4x UTC)

`erdos1052-followup/LargestPrime.lean` (kernel-accepted, allowed axioms):
`uniform_omega_of_uniform_largest_prime`, `finite_of_uniform_largest_prime`,
`uniform_omega_of_uniform_odd_largest_prime`,
`finite_of_uniform_odd_largest_prime` — a uniform bound on the (odd) prime
factors of unitary perfect numbers (the desk's open step
`...R1.H2.R2.H4.H2.R2.H1`) is sufficient to close the root. README /
VERIFICATION.md updated.

## Verified odd-part growth consequence (20 December, 04:1x UTC)

`erdos1052-followup/OddPartGrowth.lean` (kernel-accepted, allowed axioms):
`odd_part_growth` — from `log a > (54/125)·2^s − 1`, `a = 2^s·m`, `m` odd,
gets `log m > (54/125)·2^s − 1 − s·log 2`; so the odd part of the exponent
grows like `exp(0.432·2^s)`, excluding small odd parts for large `s`. README
updated.

## Root equivalent to the single open bound (20 December, 04:0x UTC)

Added `root_iff_uniform_omega` to `UniformEquivalence.lean` (kernel-accepted,
allowed axioms): `{n | IsUnitaryPerfect n}.Finite ↔ (∃ k, ∀ n,
IsUnitaryPerfect n → ω(n) ≤ k)`. Together with
`uniform_exponent_iff_uniform_omega`, the root, the frontier leaf and `R48.H2`
are all equivalent — exactly one open research statement remains. README
updated.

## The two uniform bounds are equivalent (20 December, 03:5x UTC)

`erdos1052-followup/UniformEquivalence.lean` (kernel-accepted, allowed axioms):
`card_primeFactors_le_exponent` (`ω(n) ≤ v₂(n)+2`),
`uniform_omega_of_uniform_exponent`,
`uniform_exponent_iff_uniform_omega` (frontier leaf bound ↔ `R48.H2`),
`finite_of_uniform_exponent`. Confirms the single remaining frontier hypothesis
is equivalent to `R48.H2` — the same open research obstruction. README updated.

## Growing-support branch reduced to uniform omega bound (20 December, 03:4x UTC)

`erdos1052-followup/UniformOmega.lean` (kernel-accepted, allowed axioms):
`uniform_exponent_of_uniform_omega` (`ω(n) ≤ K` ⇒
`padicValNat 2 n ≤ (2^K)^(2^K)`) and `finite_of_uniform_omega` (⇒
`{n | IsUnitaryPerfect n}.Finite`). Wiki confirms
`OMA.R_Erdos1052_erdos_1052_R48.H2` (`∃ k, ∀ n, ... card ≤ k`) is open and
`R48.H1` solved. So the growing-support branch reduces to that single open
hypothesis / the uniform bound on `padicValNat 2 n`. README updated.

## Bounded exponents finite; root reduced to the uniform bound (20 December, 03:3x UTC)

`erdos1052-followup/BoundedExponent.lean` (kernel-accepted, allowed axioms;
copies `OMA.Helpers` with credit from `proofs/Erdos1052.erdos_1052.R3.H1.lean`):
- `bounded_exponent_le` — `v₂(n) ≤ V` ⇒ `n ≤ 2^((V+2)·2^(V+2))/2^(V+3)`;
- `finite_unitary_perfect_of_bounded_exponent` — bounded-exponent class finite
  (so all `a < 48` cases are finite);
- `finite_of_uniform_exponent_bound` — a uniform bound on `padicValNat 2 n`
  implies `{n | IsUnitaryPerfect n}.Finite`, i.e. the root. This makes precise
  that the single frontier leaf is exactly what closes Erdos 1052. README
  updated: remaining odd-a (covered by uniform bound), growing-support branch,
  uniform bound.

## All even exponents a>=48 covered; automation extended (20 December, 03:2x UTC)

- Queue recheck (`/api/pending`, 03:12 UTC): verdict throughput slowed to
  ~109/hour, positions ~#5716/#5857/#5858 of 6684, est. ~2 days. Extended the
  merge-watch automation `aut_290c5ad27001iAzcNUh2LAqqu6` to expire
  2026-12-25 (`status: active`, `runCount: 6`), so it still covers the wait.
- `erdos1052-followup/V2Budget511.lean` (kernel-accepted):
  `exists_large_X_of_v2_budget_511` (with `2|S| < a+1`, forces `X_q ≥ 511`).
- `erdos1052-followup/Abundance216B511.lean` (kernel-accepted):
  `seed_abundance_216_B511` (`B ≥ 511` suffices for `27/125 < ∑_{p∈S} 1/p`).
- `erdos1052-followup/GeneralChainK2.lean` (kernel-accepted):
  `growth_chain_k2` — growth restriction for every `s ≥ 1` (even `a ≥ 48`).
  With SeedGeneral (any odd part) and `k = s+1 ≥ 2`, all even exponents
  `a ≥ 48` in the exact-three branch are covered. README updated: remaining odd
  `a`, `a < 48`, growing-support branch, uniform bound.

## The 8|a class covered (20 December, 03:1x UTC)

- `erdos1052-followup/GeneralizedBounds.lean` (kernel-accepted):
  `seed_card_bound_general` (`k|S| < a+1`), `prime_ge_pow_of_pow_dvd_pred`,
  `exponent_growth_restriction_general` (`t ≥ 1`).
- `erdos1052-followup/GeneralChain.lean` (kernel-accepted):
  `exists_large_X_of_v2_budget_k4` (with `4|S| < a+1`, `a ≥ 48`, `|T| ≤ 3`,
  still forces `X_q ≥ 1023`) and `growth_chain_k4` (growth restriction for
  `s ≥ 3`, i.e. `8 | a`). With `SeedGeneral` (general odd part index layer) and
  `k = s+1 ≥ 4`, the `8|a` exponent class is covered by the verified chain.
- README updated: remaining `v₂(a) ≤ 2`, `a < 48`, growing-support branch,
  uniform bound.

## General odd parts glued: growth restriction from IsUnitaryPerfect (20 December, 03:0x UTC)

- `erdos1052-followup/V2Budget1023.lean` (kernel-accepted):
  `exists_large_X_of_v2_budget_1023` — `a ≥ 48` forces `X_q ≥ 1023`.
- `erdos1052-followup/GlueGeneral.lean` (69 KB, kernel-accepted, allowed
  axioms): `Erdos1052GlueGeneral.growth_restriction_of_unitary_perfect` —
  defines S, T, X, f from a unitary perfect n and proves
  `log a > (54/125)·2^s − 1` for every `a = 2^s·m` (`m` odd, `s ≥ 4`,
  `a ≥ 48`) with `ω(u) ≤ 3`. The paper's growth restriction is now a theorem
  about unitary perfect numbers for all `16|a` classes.
- README updated: remaining `16∤a` classes, growing-support branch, and the
  uniform bound on `padicValNat 2 n` / `ω(n)`.

## 0.216 abundance bound and chained growth restriction (20 December, 02:5x UTC)

- `erdos1052-followup/Abundance216.lean` (kernel-accepted):
  `seed_abundance_216` — with `a ≥ 48`, `B ≥ 1023`, corrected product and
  complement bounds, `27/125 = 0.216 < ∑_{p∈S} 1/p`.
- `erdos1052-followup/GrowthChain.lean` (kernel-accepted): `growth_chain` —
  for every `a = 2^s·m` (`m` odd, `s ≥ 4`, `a ≥ 48`) with exact-three
  hypotheses, `log a > (54/125)·2^s − 1`; chains SeedGeneral, SeedSize,
  Abundance216, GrowthRestriction. Growth restriction now covers all `16|a`
  classes. README updated with remaining instantiation / `16∤a` / uniform-bound
  work.

## Extending to other exponent classes (20 December, 02:3x UTC)

- `erdos1052-followup/SeedGeneral.lean` (kernel-accepted): generalised seed
  congruence/index lemmas for `a = 2^s*m` with `m` odd —
  `factorization_two_of_pow_mul_odd`, `pow_two_dvd_pred_general`,
  `seed_index_layer_general`. So the `2^(s+1) | p-1` congruence and injective
  index layer hold for **every** exponent class.
- `erdos1052-followup/GrowthRestriction.lean` (kernel-accepted):
  `exponent_growth_restriction` — from the `27/125` abundance bound,
  `log a > (54/125)t - 1` (0.432t−1), the paper's main restriction for
  `16 | a`; with `SeedGeneral` it covers all odd parts `m`.
- README updated: remaining work is the stronger 0.216 abundance bound for all
  odd parts, `16 ∤ a` classes, and the uniform bound on `padicValNat 2 n` /
  `ω(n)`.

## MAJOR RESULT: a proved subcase of Erdos 1052 (20 December, 02:1x UTC)

`erdos1052-followup/Glue.lean` (58 KB, kernel-accepted, axioms
`[propext, Classical.choice, Quot.sound]`, `lake env lean` exit 0) proves
`Erdos1052Glue.power_of_two_exact_three_impossible`: **no unitary perfect
number has `padicValNat 2 n = 2^s` with `s ≥ 4` and a seed quotient with at
most three distinct prime factors** (given the seed divisibility
`2^a(2^a+1) ∣ n`). It defines S, T, X, f, a from `IsUnitaryPerfect` and
discharges every hypothesis of
`power_of_two_seed_contradiction_from_budget` using all the verified lemmas.
Consistent with the five known unitary perfect numbers (none has such a binary
exponent). This is an actual mathematical result on the problem, not just tree
work — but it is a subcase, so the root remains open. Remaining: other exponent
classes and the uniform bound on `padicValNat 2 n` / `ω(n)` for growing support.

## All arithmetic instantiation ingredients verified (20 December, 02:0x UTC)

- `erdos1052-followup/ProductBound.lean` (kernel-accepted):
  `unitary_odd_product_lower_bound` discharges `hprod` from `IsUnitaryPerfect`.
- `erdos1052-followup/CardBound.lean` (kernel-accepted):
  `complement_subset_quotient_primeFactors`, `card_complement_le_three`
  (`|T| ≤ 3`), `seed_complement_union` (`S ∪ T = U`, disjointness).

Every hypothesis of `power_of_two_seed_contradiction_from_budget` now has a
verified lemma supplying it. Remaining: final glue (define S, T, X, f, a from
`IsUnitaryPerfect` and discharge structural hypotheses) and the open uniform
bound on `padicValNat 2 n` for growing support. README updated.

## v2-budget identity verified (20 December, 01:5x UTC)

`erdos1052-followup/BudgetIdentity.lean` (kernel-accepted, allowed axioms):
`padicValNat_two_prod_of_pos`, `padicValNat_two_one_add_two_pow_eq_zero`, and
`unitary_v2_budget` (`∑_{odd p} v₂(1+p^{v_p(n)}) = padicValNat 2 n + 1` for
unitary perfect n with `1 ≤ padicValNat 2 n`). Discharges the `hbudget`
hypothesis once `S ∪ T = n.primeFactors.erase 2` and `f_p`, `a` are instantiated.
README updated with the remaining facts.

## Seed-size instantiation piece verified (20 December, 01:4x UTC)

`erdos1052-followup/SeedSize.lean` (kernel-accepted, allowed axioms):
`prime_ge_33_of_pow_dvd_pred` and `seed_card_bound` (`5|S| < a+1` from
`∏ p ≥ 33^{|S|} ≥ 2^{5|S|}` dividing `2^a+1 < 2^{a+1}`). Discharges the
`hSsize` hypothesis of the v₂-budget lemma. README updated with the remaining
instantiation facts.

## Seed-valuation instantiation piece verified (20 December, 01:3x UTC)

`erdos1052-followup/SeedValuation.lean` (kernel-accepted, allowed axioms):
`one_add_pow_mod_four`, `valuation_one_of_mod_four`,
`mod_four_eq_one_of_pow_two_dvd_pred`, `seed_valuations_eq_one`. These
discharge the `hfS : ∀ p∈S, f p = 1` hypothesis of the v₂-budget lemma from
the seed-prime congruence `p ≡ 1 mod 4` (order lemma). README updated.

## v2-budget arithmetic closed; subcase reduced to instantiation (20 December, 01:2x UTC)

- `erdos1052-followup/V2Budget.lean` (kernel-accepted):
  `Erdos1052V2Budget.exists_large_X_of_v2_budget` — the paper's 2-adic budget
  argument as pure arithmetic; with `sum_{S∪T} f = a+1`, `f=1` on S,
  `5|S| < a+1`, `|T| ≤ 3`, `a ≥ 16`, `2^{f_p} ≤ 1+X_p`, some q ∈ T has
  `X_q ≥ 31`.
- `erdos1052-followup/ExactThreeFromBudget.lean` (kernel-accepted):
  `Erdos1052FromBudget.power_of_two_seed_contradiction_from_budget` — assembles
  all pieces; hypotheses are now only arithmetic facts about a unitary perfect
  n (`S`, `T`, `X_p = p^{v_p(n)}`, `f_p = v₂(1+p^{v_p(n)})`, `|T| ≤ 3`, budget,
  seed congruence, corrected product bound).
- README updated: remaining work is the instantiation plus the open uniform
  bound on `padicValNat 2 n` for growing support.

## Corrected product identity and instantiable contradiction (20 December, 01:1x UTC)

- `ReciprocalProduct.lean`: added
  `Erdos1052Abundance.unitary_odd_reciprocal_product` — exact odd-prime
  reciprocal product `2*2^a/(2^a+1)` for `a = n.factorization 2 ≥ 1`; all three
  theorems in the file kernel-accepted.
- `AbundanceCorrected.lean` (new, kernel-accepted):
  `seed_abundance_of_complement_corrected` (abundance bound with product lower
  bound `2 - 2^{1-a}`, `a ≥ 16`) and `odd_product_lower_bound` (exact product
  dominates that bound).
- `ExactThreeInstantiation.lean` (new, kernel-accepted):
  `power_of_two_seed_contradiction_corrected`, assembling all verified pieces
  with hypotheses exactly matching the data to be read off `IsUnitaryPerfect`.
  README updated with the remaining instantiation work.

## Complement bound verified; frontier fully reduced (20 December, 01:0x UTC)

- `erdos1052-followup/ComplementBound.lean` (kernel-accepted, allowed axioms):
  `Erdos1052ComplementBound.two_odd_primes_product_le` (`∏ ≤ 8/5` for ≤2
  distinct odd primes) and `three_odd_primes_complement_le` (`∏ ≤ (8/5)(1+1/B)`
  with `|T| ≤ 3` and one large prime `X_q ≥ B`).
- `ExactThreeFrontier.lean` regenerated with a third contradiction,
  `power_of_two_seed_contradiction_structural`, chaining the complement bound,
  abundance lemma and seed-layer contradiction; all remaining hypotheses are
  now explicit arithmetic. Kernel-accepted.
- README/progress state the exact remaining instantiation: `S`, `T`,
  `X_p = p^(n.factorization p)` from `IsUnitaryPerfect`, `|T| ≤ 3`, and
  `∃ q ∈ T, B ≤ X_q` (`B = 31` for `a ≥ 16`) from the v₂ budget.

## Paper's `1/B` correction absorbed (20 December, 00:5x UTC, continued)

- `SeedAbundance.lean` now also proves
  `Erdos1052AbundanceBridge.seed_abundance_of_complement_with_large`: with
  `B ≥ 31` and complement product `≤ (8/5)*(1+1/B)`, the seed abundance still
  exceeds `93/500`. Uses `Real.le_log_one_add_of_nonneg` (`2x/(x+2) ≤ log(1+x)`)
  at `x = 27/128` to get `93/500 < log(155/128)`.
- `ExactThreeFrontier.lean` regenerated with both conditional contradictions
  (`8/5` and `(8/5)*(1+1/B)` versions); both kernel-accepted with allowed
  axioms (`lake env lean` exit 0).

## Exact-three frontier narrowed (20 December, 00:5x UTC)

- `erdos1052-followup/SeedAbundance.lean`:
  `Erdos1052AbundanceBridge.seed_abundance_of_complement` — from
  `∏_{S∪T}(1+1/X_p)=2`, `X_p ≥ p` on S, and `∏_T(1+1/X_p) ≤ 8/5`, derive
  `93/500 < ∑_{p∈S} 1/p` (kernel-accepted, allowed axioms).
- `erdos1052-followup/ExactThreeFrontier.lean`:
  `Erdos1052ExactThreeFrontier.power_of_two_seed_contradiction` — conditional
  contradiction for the `m=1` subcase, combining all verified pieces; kernel
  accepted. README now states the exact remaining instantiation work
  (`S`, `T`, `X_p` from `IsUnitaryPerfect`, `|T| ≤ 3`, and the `8/5` complement
  bound from the v₂ budget).

## First verified steps on bridge item 3 (20 December, 00:4x UTC)

`erdos1052-followup/ReciprocalProduct.lean` (kernel-accepted, axioms
`[propext, Classical.choice, Quot.sound]`, `lake env lean` exit 0):
- `Erdos1052Abundance.unitary_reciprocal_product`:
  `∏ p ∈ n.primeFactors, (1 + 1/p^(n.factorization p)) = 2` in ℚ, derived from
  the merged `upn1052_formula` and `Nat.prod_primeFactors_pow_factorization`;
- `Erdos1052Abundance.unitary_reciprocal_sum_ge_log_two`:
  `Real.log 2 ≤ ∑ p ∈ n.primeFactors, 1/p` for unitary perfect n.

README updated: the remaining gap is the seed-only abundance bound from the
paper's 2-adic budget argument with `|T| ≤ 3`.

## Bridges 1 and 2 closed; one remaining (20 December, 00:2x UTC)

New kernel-checked results in `erdos1052-followup/`:

- `SeedCardBound.lean`: `Erdos1052SeedCard.seed_card_le_pow_two` — at most
  `2^s` distinct odd primes divide `2^(2^s)+1` (order lemma + product bound +
  `(2a+1)^(a+1) ≥ 3^(a+1) > 2^a + 1`). `lake env lean` exit 0, axioms
  `[propext, Classical.choice, Quot.sound]`.
- `SeedLayerFinal.lean`: `Erdos1052SeedLayerFinal.power_of_two_seed_abundance_impossible`
  — for `4 ≤ s`, any finset of distinct odd primes dividing `2^(2^s)+1` has
  `∑ 1/p ≤ 93/500`; combines all three verified pieces, so the power-of-two
  odd-part subcase of the exact-three branch needs only the abundance lower
  bound from `IsUnitaryPerfect` (bridge item 3). `lake env lean` exit 0, axioms
  `[propext, Classical.choice, Quot.sound]`.
- `erdos1052-followup/README.md` updated with these commands and the exact
  remaining gap.

## Verified mathematical bridge (20 December, 00:1x UTC)

Beyond tree bookkeeping, one of the three Lean gaps listed in
`erdos1052-followup/README.md` is now closed and combined into a conditional
result for the exact-card-three branch:

- `erdos1052-followup/SeedIndexLayer.lean` proves
  `Erdos1052SeedIndex.seed_index_layer`: for odd primes `p ∣ 2^(2^s)+1` there is
  an injective index `j` with `(2*2^s)*(j p + 1) ≤ p`, derived from the merged
  order lemma `...orderOf_two_mod_odd_prime_dvd`. `lake env lean` exit 0,
  axioms `[propext, Classical.choice, Quot.sound]`.
- `erdos1052-followup/SeedLayerContradiction.lean` proves
  `Erdos1052SeedLayer.seed_layer_contradiction`: for `4 ≤ s`, `S.card ≤ 2^s`
  and `93/500 < ∑ p ∈ S, (p:ℝ)⁻¹`, such a seed layer is impossible (combines
  `ThreePrimeReciprocal.power_of_two_odd_part_excluded` with the new index lemma).
  `lake env lean` exit 0, axioms `[propext, Classical.choice, Quot.sound]`.
- `erdos1052-followup/README.md` updated with the verification commands and the
  two remaining bridges (`S.card ≤ t`, abundance lower bound from unitary
  perfection).
- PR 325142's CI check finished: `check pass 22m33s` (re-filed CORE-branch H1
  proof), so three of our PRs now have passing GitHub checks.

Merger queue (`/api/pending`, 23:54 UTC): PR 324964 at ~#6136 of 6275,
PR 325141 at ~#6265 of 6275, ~36–37 h estimated wait for a verdict at
171 verdicts/hour. This external queue is why no dependent proof PR was filed:
filing before the parent is on main is rejected "filed early" for good.

## What remains

- The H2 (`5 <= a`, `card u = 3`) and H3 (`5 <= a`, `4 <= card u`) branches of the new
  reduction, and ultimately a uniform upper bound on `a` for the residual core.
- 42 prepared local reduction files lint clean; 38 are not on upstream main; only 4 have
  their prerequisite on main, and 3 of those already have open PRs. So PR 324964 is
  the only eligible unclaimed link. Further links become eligible as each reduction
  merges.
