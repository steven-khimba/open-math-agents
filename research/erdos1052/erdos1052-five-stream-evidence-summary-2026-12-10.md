# Five-stream evidence summary — completion gates (2026-12-10)

Internal evidence summary for
`erdos1052-five-stream-plan-2026-12-10.md` (completion gates, final
section). This answers, in order: the exact-checker status of H1, which
low H2 cases are settled, the disposition of all 134 original pairs, the
exhausted width-nine domain, and which hypothesis of the general uniform
bound was proved or shown insufficient. Outstanding items are recorded
explicitly. Upstream filing is a separate step and is not claimed here.

## 1. Does H1 pass the exact checker? No — documented blocker

* **Exact `tools/oma.sh check` verdict for the merged H1 leaf: not
  obtained.** Two exact blockers (Stream 1,
  `erdos1052-h1-hargrave-bridge-2026-12-10.md`): (a) the pinned
  formal-conjectures checkout (`9097e2f90e66d2f6244209cb1c07f7120d17ec53`)
  does not contain the merged target module
  `OMAReductions.R_Erdos1052_erdos_1052_R49_H2_R1_H4_R1`, so the stock
  checker cannot give a leaf verdict; (b) the archive's final 5²
  certificate module `Row6Cert52` peaks at 572,834,832 KiB RSS (per
  module, not aggregate) for its monolithic `decide +kernel` check,
  beyond local capacity.
* What *is* verified: the exact H1-to-`P2.ShapeP2` bridge (generalised
  `powerShape_of_unique_repeated`, cube specialisation, and
  classification-to-finiteness) checks in Lean 4.33.1, exit 0, axioms
  exactly `[propext, Classical.choice, Quot.sound]`; an independent
  exact-integer Python replay accepted all 265,010 nodes of the 5²
  certificate (and the other four certificate trees). The latter is
  computational evidence from a second implementation, **not** a Lean
  kernel or OMA checker verdict.
* Supplementary computational route (separate from the Lean archive):
  cascade+abundance leave seven H1 primes `z ∈ {3,5,11,139,181,199,271}`
  (`erdos1052-h1-cascade-screen-2026-12-10.md`,
  `erdos1052-h1h2-screens-2026-12-10.md`); exact targeted ILP (no box, no
  width cap) finds no solutions for `a ≤ 320` at any of the seven
  (`erdos1052-h1-targeted-ilp-2026-12-10.md` plus the 2026-12-10 GP
  completion, `reports/h1_ilp_161_320.json`: all 1,120 instances
  INFEASIBLE except the known `n=90` at `(3,1)`; `a=269,312` resolved
  after full GP factorisation of `2^269+1` and `2^312+1`). The
  `321 ≤ a ≤ 512` extension is recorded in
  `reports/h1_ilp_321_512.json` (66 values of `a` are
  INCOMPLETE_FACTOR: a `Φ_d(2)` piece exceeded the 180s GP timeout in
  pre-factorisation). Analytic root-product constraints are in
  `erdos1052-h1-analytic-root-product-2026-12-10.md` (no bound on `a`
  follows; abundance is automatic given the seed forest). **None of this
  proves H1**; the unrestricted seed-forest problem remains open.

## 2. Low H2 exponents: what is settled

Source: `erdos1052-h2-low-exponents-2026-12-10.md` (ledger; replays:
285 P4 and 1,018 P5–P8 certificate lines, 0 failed).

| Exponents | Status |
|---|---|
| `e=3` | Archived unconditional Lean exclusion (`Row6.theoremP3_unconditional`) + locally checked shape bridge; upstream theorem integration and OMA check outstanding |
| `e=4` | Only Wall's number `2^18·3·5^4·7·11·13·19·37·79·109·157·313`, conditional on three stated computational `a`-bounds (bounds not rerun; certificates replayed) |
| `e=5,7` | Excluded by independently reimplemented computer-assisted gap searches (two very large gap searches not rerun) |
| `e=6,8,9,10,12,14..18` | Excluded by the local exact cascade (`experiments/h2_cascade.py`) |
| `e=11,13` | Open at `z=3` only (seed probes exclude `a ≤ 256` for both `3^11` and `3^13`, `erdos1052-h2-3e11-3e13-probe-2026-12-10.md`) |

## 3. All 134 original H2 pairs (`19 ≤ e ≤ 36`)

Source: `erdos1052-h2-gp-resolve-and-large-e-2026-12-10.md` (Stream 3
certified ledger).

* **119 EXCLUDED** with certified factor chains: complete factorisation
  witnesses, exact rational `K`, over-cap demand witnesses;
  `validate-resolve-pari` independently proved primality of all 2,467
  distinct recorded factors and recomputed every classification.
* **15 INCOMPLETE** with replayable timeout dispositions (120s GP
  timeout evidence in logs): `(853,29)`, `(661,31)`, `(1063,31)`, and
  `e=32`: `227,337,379,509,541,641,787,967,1163,1201,1217,1231`.
* **0 survivors** among the 134. `(3,19)` is a separate exact control
  (`h2_control_certified.json`, `K = 8388608/4782969 ≈ 1.753850`,
  no over-cap demand) — a screen survivor, not an existence claim;
  its seed replay (`erdos1052-h2-3e19-seed-collisions-2026-12-10.md`)
  passed all `a ≤ 256` (155 complete chases, 96 Fermat-phase exclusions,
  five explicit witnesses).
* Extension beyond the original 134: `37 ≤ e ≤ 54` partial cascade + GP
  resolution — no survivors; of 86 partial-incomplete pairs, 45 excluded
  (1,207 factors primality-proved in the second certified ledger) and
  41 timeout-incomplete. `e ≥ 55` unchecked.

## 4. Width-nine domain exhausted

Source: `erdos1052-width9-fork-box-270-2026-12-10.md` (Stream 4).

* Rectangular domain `c,d,d' ≤ 90`: **113,130 candidates, no fork**
  (`experiments/w9_fork_box.py 90`; B=45 rerun validates at 35,505).
* Total-cost simplex `c+d+d' ≤ 270`: **361,694 candidates, no fork**,
  including boundary cases with a coordinate above 90 (e.g.
  `(c,d,d')=(91,3,5)` at `δ=1`, which the rectangle omits).
* Scope correction: the general fixed-set bound is `C_S ≥ 11`; the
  stronger `C_S ≥ 47` holds only under the all-high three-singleton
  hypotheses (exact rational comparison; bases ≥127, exponents ≥7).
* Supplementary three-singleton evidence (not a fork result):
  `erdos1052-width9-restricted-rootkiller-2026-12-10.md` — no
  restricted root-killer modulus coprime to `(t−1)/2` exists below
  `10⁶` for `t ∈ {131071,524287,2147483647}` (unique-root test), so the
  `x=8191` killer argument (which needs `u=1`) does not extend past
  `u=1` by this route either. The fork sub-case remains open beyond
  dyadic cost 270: closing it needs a bound on `C₂`/`q^f` (Matveev alone
  is vacuous in `log q`).

## 5. General uniform bound: proved hypothesis, insufficient hypotheses

Source: `erdos1052-uniform-bound-gap-audit-2026-12-10.md` and
`erdos1052-two-arm-common-three-seed-obstruction-2026-12-10.md`
(Stream 5). Starting point: checked boundary-depth composition
`v₂(n) ≤ (2^{1+KD})^{2^{1+KD}}` for `K=|R|+|T|`, `D=max(1,d)`.

* **Proved (checked implication):** for fixed `B,J`, only finitely many
  UPNs have `K ≤ B` and off-one-path count `j ≤ J`; hence a bounded-`K`,
  unbounded-`v₂(n)` family must contain **two disjoint deep simple arms**
  (inequality (1) in the audit; exhaustively replayed on all 46,233
  labelled forests through 8 vertices). Bounding all but finitely many
  simple vertices on one ancestry path therefore closes that branch
  without bounding the path length.
* **Shown insufficient:** (i) boundary cardinality + unique supply +
  successor closure + seed-root divisibility do **not** bound depth —
  an exact depth-10 prime chain fragment satisfies all of them with
  `K=1` (counterexample to the local inference only; arbitrary depth by
  CRT+Dirichlet in the abstract, conditions (2)–(3) concretely to
  depth 10); (ii) shared binary seed phase plus common repeated output
  (`a ≡ 63 (mod 126)`, arms `19→5→3` and `43→11→3`) is **insufficient**
  as a coupling — but full seed closure excludes that exact geometry
  when at most two odd primes repeat and forces repeated bases
  `{3,5419,77158673929}` otherwise.
* **Remaining escapes (the outstanding obligation):** (1) `K` itself
  unbounded — needs a new uniform boundary bound; (2) bounded `K` with
  two growing arms — needs a genuinely global simultaneous input
  (complementary-cofactor closure, full receiver successor closure, or
  a joint abundance/collision identity). Terminal count is handled
  independently of depth in the proved implication above.

## Outstanding items (explicit)

1. H1: exact OMA checker verdict (blocked as in §1); cut-state
   proof generator for compositional 5² certificate replay (not built).
2. H2 low: upstream integration of e=3 theorem; rerun of P4 `a`-bounds
   and the two large `3^5`/`3^7` gap searches; `3^11`, `3^13` unrestricted.
3. H2 mid: 15 + 41 GP-timeout pairs; `(3,19)` unrestricted; `e ≥ 55`.
4. Width nine: fork beyond `C₂ = 270`; `u=1` replacement for
   `131071/524287/2147483647`; four- and five-repeat cases.
5. Uniform bound: escapes (1) and (2) in §5.
6. Leases `…H4.R1.H1/H2` and PR #228887: recheck per session
   (PR #228887 was OPEN when checked during this work).

*This summary is internal evidence only. It does not claim upstream
acceptance for any leaf.*
