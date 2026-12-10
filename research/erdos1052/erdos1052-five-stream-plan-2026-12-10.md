# Erdős 1052 — five independent research streams

Target the uniform bound on the binary exponent of unitary perfect numbers. Proofs of individual leaves, bounded exclusions and conditional implications each have their own acceptance criteria.

## Coordination

Use research baseline `eeb216196ab9` plus the current upstream checker and exact parent reduction. Keep ownership by file, preserve pre-existing changes and limit memory-heavy Lean jobs to one at a time. Reuse the pinned Lean 4.33.1 environment. Capture commands, scopes and outcomes. Classify timeout as incomplete. Record the exact checker verdict separately from a local proof or archive log.

Each agent must report at launch, at least every 15 minutes while active, after material changes and before stopping. Log UTC time, action, result, evidence and next step in the canonical plan. During a long command report the last completed unit and log location. The coordinator records agent messages here to serialise updates. Prior work remains available in the [historical work packages](erdos1052-handover-work-packages-2026-12-10.md).

## 1. H1 Lean integration

Check Hargrave v6 and its dependency closure, rebuild using the pinned toolchain and connect the exact upstream H1 leaf to `P2.ShapeP2`. Apply `Row6.theoremP2_unconditional` and finiteness of the four-element classification. Test submission packaging early. Acceptance is an exact `tools/oma.sh check` verdict, or a separately documented local bridge and exact blocker if prevented.

<!-- stream-1 -->
- 2026-12-10 14:57 UTC — Started H1 integration, with priority on the shared Lean toolchain.
- 2026-12-10 15:03 UTC — The archive's 5² certificate is the resource bottleneck. The exact H1-to-ShapeP2 bridge is under local check.
- 2026-12-10 15:12 UTC — Lean checked the exact restated H1 hypotheses through the square-shape bridge and the four-element finiteness argument, conditional on the separate classification. The archive's final 5² certificate check used 572,834,832 KiB peak RSS. OMA acceptance and clean replay of the full dependency remain outstanding.
- 2026-12-10 15:14 UTC — The [H1 bridge and replay note](erdos1052-h1-hargrave-bridge-2026-12-10.md) records a Lean 4.33.1 exit-zero check of the general exponent shape lemma, the exact exponent-three H2 subset, and the H1 finiteness bridge. The 546.3 GB figure is per module, not aggregate; exact OMA acceptance remains blocked by the absent merged target module and the monolithic 5² kernel check.
- 2026-12-10 15:15 UTC — A separate exact-integer verifier replayed all 265,010 nodes of the archived 5² certificate successfully. This strengthens the computational evidence but is not a Lean kernel or OMA checker verdict.
- 2026-12-10 15:17 UTC — An independent Python check replayed all five shipped Lean certificate trees, including all 265,010 5² nodes. The square and cube bridges passed in Lean. Upstream kernel packaging remains open. See the [bridge and evidence](erdos1052-h1-hargrave-bridge-2026-12-10.md).
- 2026-12-10 15:20 UTC — The [low-memory prototype](../../experiments/row6_check_composition_prototype.md) kernel-checked the first archived cut by composing two abstract child proofs. Generating all reached cut-state proofs is still open.

## 2. Low H2 exponents

Check the archive's hypothesis-free cube theorem against the upstream predicate, account for the fourth-power inputs and Wall's number, replay available evidence for exponents 5–8 and reconcile local survivors through 18. Investigate the remaining powers 3¹¹ and 3¹³. Acceptance requires a complete evidence ledger and checked cube result or its exact build blocker.

<!-- stream-2 -->
- 2026-12-10 14:57 UTC — Started the low-exponent evidence review and replay.
- 2026-12-10 15:03 UTC — Replayed 285 P4 and 1,018 P5–P8 certificate lines. The [low-exponent ledger](erdos1052-h2-low-exponents-2026-12-10.md) records verification grades and the 3¹¹ and 3¹³ cases.
- 2026-12-10 15:20 UTC — [Exact seed probes](erdos1052-h2-3e11-3e13-probe-2026-12-10.md) excluded every a=1–256 for both 3¹¹ and 3¹³. Their unrestricted cases remain open. The cube shape bridge passes locally.

## 3. H2 factorisation and certificates

Account for the 134 original pairs, retaining the existing 119 exclusions and 15 timeouts as prior recorded results. Validate classifications independently with durable witnesses, restart safely, and keep (3,19) as a separate exact control and research target. No timeout or cascade survivor establishes existence. Acceptance is one replayable disposition per input pair.

<!-- stream-3 -->
- 2026-12-10 14:57 UTC — Started repair of the validator, certificate ledger and resume path.
- 2026-12-10 15:03 UTC — The independent 3¹⁹ seed experiment verified 42 excluded classes of v₂(a), with a separate run to close the finite window through a=256.
- 2026-12-10 15:08 UTC — [Seed replay](erdos1052-h2-3e19-seed-collisions-2026-12-10.md) passed for all a=1–256, using 155 complete chases, 96 Fermat-phase exclusions and five explicit witnesses. Those witnesses also apply to odd multiples. Ledger certification continues.
- 2026-12-10 15:20 UTC — The [certified ledger](erdos1052-h2-gp-resolve-and-large-e-2026-12-10.md) covers all 134 original pairs, with 119 proved exclusions and 15 replayable incomplete dispositions. Independently proved primality for all 2,467 distinct recorded factors and passed the resume and tampering regressions.

## 4. Width-nine fork and coverage

Distinguish rectangular bounds from total-cost bounds. Replay both domains through the recorded 90 and 270 thresholds, respectively. Check the boundary case with a coordinate above 90. Correct the scope of C_S ≥ 47 and seek a uniform bound or a precisely documented analytic obstruction.

<!-- stream-4 -->
- 2026-12-10 14:57 UTC — Implemented the separate total-cost mode and launched both replays.
- 2026-12-10 14:58 UTC — Both replays passed. The rectangle has 113,130 candidates and the full cost simplex has 361,694. Neither produced a fork. The handover and [replay note](erdos1052-width9-fork-box-270-2026-12-10.md) now give the actual domains and scope of the dyadic bound.
- 2026-12-10 15:12 UTC — Fixed the exact rational comparison proving C_S ≥ 47 under its stated hypotheses, corrected the logarithmic inequality, and added congruence restrictions for a tight one-baseline fork.

## 5. Uniform bound through boundary width and depth

Start from the checked boundary-depth composition. Expose the width dependence in the deletion estimate and test whether fixed receiving capacity controls total loss. Handle terminal count independently of depth. Deliver a checked implication or a reproducible counterexample to a named intermediate claim with matching hypotheses.

<!-- stream-5 -->
- 2026-12-10 14:57 UTC — Started structural work on fixed receiving capacity and width-independent deletion.
- 2026-12-10 15:03 UTC — The [structural audit](erdos1052-uniform-bound-gap-audit-2026-12-10.md) replayed 46,233 small labelled forests and a depth-ten seed-compatible closed prime chain. Remaining cases are unbounded boundary width or bounded boundary width with two growing arms.
- 2026-12-10 15:12 UTC — A [shared-seed two-arm replay](erdos1052-two-arm-common-three-seed-obstruction-2026-12-10.md) forces two extra repeated primes throughout a ≡ 63 (mod 126), excluding this geometry when at most two odd primes repeat.

## Completion gates

Publish an internal evidence summary answering whether H1 passes the exact checker, which low H2 cases are settled, what happened to all 134 pairs, what width-nine domain was exhausted and which hypothesis of the general bound was proved or shown insufficient. Record outstanding items explicitly. Upstream filing is a separate step.
