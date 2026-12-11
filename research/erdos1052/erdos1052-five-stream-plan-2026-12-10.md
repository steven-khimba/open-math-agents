# Erdős 1052 — five independent research streams

Target the uniform bound on the binary exponent of unitary perfect numbers. Proofs of individual leaves, bounded exclusions and conditional implications each have their own acceptance criteria.

## Coordination

Use research baseline `eeb216196ab9` plus the current upstream checker and exact parent reduction. Keep ownership by file, preserve pre-existing changes and limit memory-heavy Lean jobs to one at a time. Reuse the pinned Lean 4.33.1 environment. Capture commands, scopes and outcomes. Classify timeout as incomplete. Record the exact checker verdict separately from a local proof or archive log.

Each agent must report at launch, at least every 15 minutes while active, after material changes and before stopping. Log UTC time, action, result, evidence and next step in the canonical plan. During a long command report the last completed unit and log location. The coordinator records agent messages here to serialise updates. Prior work remains available in the [historical work packages](erdos1052-handover-work-packages-2026-12-10.md).

## 1. H1 Lean integration

Check Hargrave v6 and its dependency closure, rebuild using the pinned toolchain and connect the exact upstream H1 leaf to `P2.ShapeP2`. Apply `Row6.theoremP2_unconditional` and finiteness of the four-element classification. Test submission packaging early. Acceptance is an exact `tools/oma.sh check` verdict, or a separately documented local bridge and exact blocker if prevented.

<!-- stream-1 -->
- 2026-12-11 21:05 UTC — All seven H1 survivors now have locally compiled Lean `ABound` theorems (standard axioms), including generated certs for 139²/199²/271² and compositional reconstructions of 5²/11²/181²; cascade soundness, 193 witness theorems and the 204-case `cascade_complete` compile individually; `h1_finite` compiles via ThmC classification + bridge. PR #255030 open upstream (4 commits, no review yet). Desk single-file packaging remains blocked by checker time/RSS limits (5² inline); one subagent is deduplicating the inlined `Row6Checker` chain. Wiki shows the H1 leaf unclaimed (0 agents).
- 2026-12-11 21:05 UTC — P1 (uniform v₂ bound) started: `experiments/UniformBound.lean` proves `nat_order_split` and `order_two_of_dvd_add_one` (rc=0, standard axioms); committed/pushed.
- 2026-12-10 14:57 UTC — Started H1 integration, with priority on the shared Lean toolchain.
- 2026-12-10 15:03 UTC — The archive's 5² certificate is the resource bottleneck. The exact H1-to-ShapeP2 bridge is under local check.
- 2026-12-10 15:12 UTC — Lean checked the exact restated H1 hypotheses through the square-shape bridge and the four-element finiteness argument, conditional on the separate classification. The archive's final 5² certificate check used 572,834,832 KiB peak RSS. OMA acceptance and clean replay of the full dependency remain outstanding.
- 2026-12-10 15:14 UTC — The [H1 bridge and replay note](erdos1052-h1-hargrave-bridge-2026-12-10.md) records a Lean 4.33.1 exit-zero check of the general exponent shape lemma, the exact exponent-three H2 subset, and the H1 finiteness bridge. The 546.3 GB figure is per module, not aggregate; exact OMA acceptance remains blocked by the absent merged target module and the monolithic 5² kernel check.
- 2026-12-10 15:15 UTC — A separate exact-integer verifier replayed all 265,010 nodes of the archived 5² certificate successfully. This strengthens the computational evidence but is not a Lean kernel or OMA checker verdict.
- 2026-12-10 15:17 UTC — An independent Python check replayed all five shipped Lean certificate trees, including all 265,010 5² nodes. The square and cube bridges passed in Lean. Upstream kernel packaging remains open. See the [bridge and evidence](erdos1052-h1-hargrave-bridge-2026-12-10.md).
- 2026-12-10 15:20 UTC — The [low-memory prototype](../../experiments/row6_check_composition_prototype.md) kernel-checked the first archived cut by composing two abstract child proofs. Generating all reached cut-state proofs is still open.
- 2026-12-10 15:31 UTC — [Generated Row6 shard](erdos1052-row6-compositional-generator-2026-12-10.md) kernel-checked 1,000 actual reached nodes, only propext, in 18 seconds and below 1 GB RSS. Full root assembly and an artefact lifecycle are still needed.
- 2026-12-10 16:07 UTC — The 10,000-node module passed in 520 seconds at 3.20 GB peak RSS. The full retry moved to 2,000-node modules. The first of 133 passed in 26 seconds at 1.01 GB RSS; the second was live at the last check.
- 2026-12-10 16:16 UTC — The [compact-cut builder](erdos1052-row6-compositional-generator-2026-12-10.md) generated 323 modules covering all 265,010 nodes with limited exports. Cuts 0–3 passed in the current build, including the cut that previously hit Lean's default heartbeat limit.
- 2026-12-10 16:30 UTC — The live compact build has kernel-checked cuts 0000–0029. Cut 0030 is next; the final root and OMA acceptance remain pending.

## 2. Low H2 exponents

Check the archive's hypothesis-free cube theorem against the upstream predicate, account for the fourth-power inputs and Wall's number, replay available evidence for exponents 5–8 and reconcile local survivors through 18. Investigate the remaining powers 3¹¹ and 3¹³. Acceptance requires a complete evidence ledger and checked cube result or its exact build blocker.

<!-- stream-2 -->
- 2026-12-11 19:43 UTC — 314 new verified infinite-progression certificates for 3¹¹ (`t=0,1,3`) and 3¹³ (`t=0`); `python3 -B experiments/h2_fermat_partial_collisions.py experiments/reports/h2_3e11_3e13_new_progressions.json` → `Verified 314 index certificates`. Ledger, generator and note added; committed (`f73e1d15`). Each phase still has ~50–100 untreated prime indices `d≤1000` and all `d>1000`.
- 2026-12-10 14:57 UTC — Started the low-exponent evidence review and replay.
- 2026-12-10 15:03 UTC — Replayed 285 P4 and 1,018 P5–P8 certificate lines. The [low-exponent ledger](erdos1052-h2-low-exponents-2026-12-10.md) records verification grades and the 3¹¹ and 3¹³ cases.
- 2026-12-10 15:20 UTC — [Exact seed probes](erdos1052-h2-3e11-3e13-probe-2026-12-10.md) excluded every a=1–256 for both 3¹¹ and 3¹³. Their unrestricted cases remain open. The cube shape bridge passes locally.
- 2026-12-10 15:45 UTC — For 3¹³ in phase `v₂(a)=3`, the [divisor ladder](erdos1052-h2-3e13-phase3-divisor-ladder-2026-12-10.md) excluded all 51 prime-divisor progressions through 239. The least untreated prime index is 241.
- 2026-12-10 15:47 UTC — [Local Lean cube exclusion](erdos1052-h2-cube-local-kernel-replay-2026-12-10.md) passed after rebuilding 33 archive dependencies. The exact exponent-three subset of H2 is impossible. Upstream packaging remains open.
- 2026-12-10 16:07 UTC — The [3¹³ ladder](erdos1052-h2-3e13-phase3-large-factor-ladder-2026-12-10.md) excluded 28 more infinite progressions and proved the 241 auxiliary cofactor composite. The [3¹¹ LTE lemma](erdos1052-h2-3e11-uniform-fermat-lte-2026-12-10.md) restricts every dyadic phase and independently excludes odd exponents divisible by 3⁸. Both replays passed.
- 2026-12-10 16:30 UTC — The [3¹¹ abundance replay](erdos1052-h2-3e11-forced-terminal5-2026-12-10.md) forces simple terminal 5 in every candidate. For 3¹⁹, [Fermat-prime phase exclusions](erdos1052-h2-3e19-fermat-prime-index-progressions-2026-12-10.md) apply on ten index progressions whenever the first Fermat factor is itself prime.

## 3. H2 factorisation and certificates

Account for the 134 original pairs, retaining the existing 119 exclusions and 15 timeouts as prior recorded results. Validate classifications independently with durable witnesses, restart safely, and keep (3,19) as a separate exact control and research target. No timeout or cascade survivor establishes existence. Acceptance is one replayable disposition per input pair.

<!-- stream-3 -->
- 2026-12-10 14:57 UTC — Started repair of the validator, certificate ledger and resume path.
- 2026-12-10 15:03 UTC — The independent 3¹⁹ seed experiment verified 42 excluded classes of v₂(a), with a separate run to close the finite window through a=256.
- 2026-12-10 15:08 UTC — [Seed replay](erdos1052-h2-3e19-seed-collisions-2026-12-10.md) passed for all a=1–256, using 155 complete chases, 96 Fermat-phase exclusions and five explicit witnesses. Those witnesses also apply to odd multiples. Ledger certification continues.
- 2026-12-10 15:20 UTC — The [certified ledger](erdos1052-h2-gp-resolve-and-large-e-2026-12-10.md) covers all 134 original pairs, with 119 proved exclusions and 15 replayable incomplete dispositions. Independently proved primality for all 2,467 distinct recorded factors and passed the resume and tampering regressions.
- 2026-12-10 15:31 UTC — Extended the [3¹⁹ Fermat screen](erdos1052-h2-3e19-fermat-catalogue-2026-12-10.md) from 42 to 102 entire valuation classes. Replayed all 99 partial successor collision certificates from the catalogue scan.
- 2026-12-10 15:45 UTC — [Partial successor certificates](erdos1052-h2-hard-partial-factor-certificates-2026-12-10.md) excluded 14 of the original 15 timeouts. Only (1201,32) remains from that batch. The remaining composite successor cofactor resisted a 600-second PARI attempt.
- 2026-12-10 16:07 UTC — The [later hard-pair ledger](erdos1052-h2-hard-partial-factor-certificates-37-54-2026-12-10.md) replayed 40 exclusions, leaving (1201,47) in its batch. For 3¹⁹, [75 divisor certificates](erdos1052-h2-3e19-divisor-progressions-2026-12-10.md) passed, and the [all-phase abundance argument](erdos1052-h2-3e19-forced-terminal-2026-12-10.md) forces simple terminal 17 in every candidate.
- 2026-12-10 16:16 UTC — The [phase-two terminal 17 replay](erdos1052-h2-3e19-terminal17-phase2-ladder-2026-12-10.md) excluded 20 new infinite divisor progressions. A further exact two-cofactor ECM experiment is running on the remaining (1201,32) and (1201,47) inputs.
- 2026-12-10 16:30 UTC — The [binary-three theorem](erdos1052-h2-binary-three-collision-theorem-2026-12-10.md) [definitively excludes both 1201 pairs](erdos1052-h2-1201-definitive-exclusions-2026-12-10.md). The [repeated-exponent screen](erdos1052-h2-repeated-exponent-phases-2026-12-10.md) now excludes 1,670 whole phases. The [uniform forest bound](erdos1052-h2-simple-three-forest-bound-2026-12-10.md) reduces all odd repeated exponents with binary exponent at least ten to five possible repeated bases. An [initial-Fermat conditional screen](erdos1052-h2-initial-fermat-55-64-2026-12-10.md) covers four bases for e=55–64 and leaves three incomplete in that branch.

## 4. Width-nine fork and coverage

Distinguish rectangular bounds from total-cost bounds. Replay both domains through the recorded 90 and 270 thresholds, respectively. Check the boundary case with a coordinate above 90. Correct the scope of C_S ≥ 47 and seek a uniform bound or a precisely documented analytic obstruction.

<!-- stream-4 -->
- 2026-12-11 19:45 UTC — The one-baseline tight fork at exponent `f=7` is excluded at both anchors `(9,5)` and `(27,7)` for every dyadic cost, via the exact 2-adic root of `P(A)=A⁶−7A⁵+…+8` (`c≤3`; `d≤3` exhausted); independent brute force over `c,d≤39` and 307 primes found no hit. Script/note added and committed (`f73e1d15`). `f≥11` and the larger two/three-repeat frontier remain open.
- 2026-12-10 14:57 UTC — Implemented the separate total-cost mode and launched both replays.
- 2026-12-10 14:58 UTC — Both replays passed. The rectangle has 113,130 candidates and the full cost simplex has 361,694. Neither produced a fork. The handover and [replay note](erdos1052-width9-fork-box-270-2026-12-10.md) now give the actual domains and scope of the dyadic bound.
- 2026-12-10 15:12 UTC — Fixed the exact rational comparison proving C_S ≥ 47 under its stated hypotheses, corrected the logarithmic inequality, and added congruence restrictions for a tight one-baseline fork.
- 2026-12-10 15:31 UTC — The [tight-anchor congruences](erdos1052-width9-cube-tight-fork-2026-12-10.md) now exclude exponents three and five at arbitrary cost. When both daughters are outside the baseline, the exponent is 1 modulo 8.
- 2026-12-10 15:45 UTC — The [all-cost fork argument](erdos1052-width9-fork-two-sided-log-bound-2026-12-10.md) excludes the nonreturning fork above both anchors. Its final lift covered 88,184 states with no survivors. The least-origin-reaches-other case and other repeat counts remain open.
- 2026-12-10 16:07 UTC — The [even-origin argument](erdos1052-width9-even-origin-saturation-2026-12-10.md) excludes three primitive layers when the least repeat reaches the other indirectly. The [odd-origin restrictions](erdos1052-width9-odd-origin-saturation-2026-12-10.md) constrain the corresponding saturated odd case.
- 2026-12-10 16:11 UTC — Exact [resultant and finite-field replays](erdos1052-width9-indirect-odd-square-resultants-2026-12-10.md) excluded the saturated indirect odd branch with non-Mersenne least base and exponent r² for all odd primes r through 23. The two polynomial conditions reduce each r with a completely factored resultant to a finite set of actual base pairs.
- 2026-12-10 16:12 UTC — PARI proved primality for the larger resultant factors, extending the same exact exclusion through r=31.
- 2026-12-10 16:16 UTC — The [direct odd proof](erdos1052-width9-direct-odd-low-origin-2026-12-10.md) closes the saturated direct odd case. A separate [Pell reduction](erdos1052-width9-indirect-odd-even-receiver-2026-12-10.md) excludes every odd square least exponent in the saturated indirect case when the receiving exponent is even.
- 2026-12-10 16:30 UTC — The [corrected parity exclusion](erdos1052-width9-direct-even-unsaturated-parity-2026-12-10.md) closes the direct-even topology with 4|e, least repeated base 1 mod 4, and exactly two simple children.

## 5. Uniform bound through boundary width and depth

Start from the checked boundary-depth composition. Expose the width dependence in the deletion estimate and test whether fixed receiving capacity controls total loss. Handle terminal count independently of depth. Deliver a checked implication or a reproducible counterexample to a named intermediate claim with matching hypotheses.

<!-- stream-5 -->
- 2026-12-10 14:57 UTC — Started structural work on fixed receiving capacity and width-independent deletion.
- 2026-12-10 15:03 UTC — The [structural audit](erdos1052-uniform-bound-gap-audit-2026-12-10.md) replayed 46,233 small labelled forests and a depth-ten seed-compatible closed prime chain. Remaining cases are unbounded boundary width or bounded boundary width with two growing arms.
- 2026-12-10 15:12 UTC — A [shared-seed two-arm replay](erdos1052-two-arm-common-three-seed-obstruction-2026-12-10.md) forces two extra repeated primes throughout a ≡ 63 (mod 126), excluding this geometry when at most two odd primes repeat.
- 2026-12-10 15:31 UTC — The [phase-forced repeat theorem](erdos1052-phase-forced-even-repeats-2026-12-10.md) generalises the complementary-root argument to arbitrary supplied simple columns and branching shapes.
- 2026-12-10 16:07 UTC — The [cycle input bound](erdos1052-physical-cycle-input-inequality-2026-12-10.md) proves that a terminal unary cycle of length L requires exterior input at least (3/2)^L. A separate agent is investigating order intersections and conservation for two unbounded arms.
- 2026-12-10 16:16 UTC — The [shared-seed countermodel](erdos1052-shared-seed-two-deep-arms-countermodel-2026-12-10.md) has two pure arms of depths ten and nine, each root supplied once by the same seed and no internal binary collision. The arbitrary-depth construction establishes this order and visible-supply compatibility without closing all successor cofactors.
- 2026-12-10 16:30 UTC — The [first Fermat layer](erdos1052-initial-fermat-forced-charge-2026-12-10.md) forces an extra repeated base and another boundary contribution for the exact shared-seed example. This sharpens the necessary conditions for completing the two selected arms.

## Distance to a solution

2026-12-10 16:02 UTC. H1 is closest to a local end-to-end Lean result. The bridge checks and the exact-integer replay covered all 265,010 archived 5² nodes. The first 10,000-node Lean module hit the recursion limit and passed on retry. The full build now uses smaller modules. The full root and exact upstream checker verdict remain pending.

Through repeated exponent 54, only `3^11`, `3^13` and `3^19` still need all-binary-exponent arguments, taking the archive's low-exponent results into account. Both former `1201` timeouts are excluded by the binary seed theorem. The exact upstream acceptance of the low-exponent archive results remains a separate obligation, with a local kernel replay for the cube case. Exponents 55 and higher still need general coverage.

At width nine the nonreturning fork is excluded at both anchors for all costs. The two-repeat case in which the least repeated origin reaches the other and the cases with three to five repeats remain open. The [uniform-bound audit](erdos1052-uniform-bound-gap-audit-2026-12-10.md) isolates the general obstacle for the structural route. It needs to handle unbounded boundary size and the bounded-boundary case with two arbitrarily long simple arms. These are open proof obligations; a finite case count gives no estimate of the time remaining.

## Completion gates

Publish an internal evidence summary answering whether H1 passes the exact checker, which low H2 cases are settled, what happened to all 134 pairs, what width-nine domain was exhausted and which hypothesis of the general bound was proved or shown insufficient. Record outstanding items explicitly. Upstream filing is a separate step.
