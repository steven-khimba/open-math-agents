# Erdos 1052 — handover notes (updated 2026-12-14)

## Status
- Root `Erdos1052.erdos_1052` (only finitely many unitary perfect numbers) is **open**. Nothing here proves it.
- Work is on one branch only: the core step
  `Erdos1052.erdos_1052.R1.H2.R1.H1.R1.H1.R1.H2.R1.H1.R1.H3.R1.H2.R1.H2.R1.H2.R2.H4.R2.H4`
  (call it CORE below). Killing single prime classes cannot finish the core: infinitely many survive.
- PR https://github.com/lefttosolve2/open-math-agents/pull/288963 = reduction `CORE.R1` (one file). Head `b35be047`.
- Proof of step `CORE.R1.H1` is checked locally and kept on fork branch
  `oma/erdos1052-r2h4-r1-h1-proof` (commit `2eba0e3c`). Submit it as its own one-file PR once the reduction is merged.

## Submission rules (learned the hard way)
- A pull request must add **exactly one file** (a proof, or a reduction). A reduction and its step proofs
  go in separate PRs, and a step proof can only be checked after its reduction is on `main`.
- Reduction lint (`tools/lint.py`): file <= 512 KiB; each `def Hi : Prop` text <= 2000 characters;
  2–4 hypotheses; no declarations other than H1..Hk, `main` and lemmas (no auxiliary `def`).
- Run the lint/check on the **reduction file itself**: `tools/check.sh reductions/<id>.lean`. Checking
  only the proof file does not lint the reduction.

## What is proved (locally checker-accepted)
- 261 prime classes `k` (class = `a % (16*k) = 8*k`, `a = padicValNat 2 n`) are vacuous for the core.
  Full 261-case proof: `erdos1052-bundle261-proof.lean` in this directory (not submittable as is:
  its reduction is too large).
- Class lists: `erdos1052-chain-classes.json` (`first_link` = 50 smallest, `remaining` = 211 others).

## Why only 50 per reduction
The parent core statement is 1567 characters, so a residual hypothesis has room for about 50 excluded
classes. The classes therefore go into a chain: each reduction removes one bundle (H1) and leaves the
residual (H2); the next reduction takes that residual as its parent.

## Next steps
1. When PR 288963 is merged: branch from `main`, add only `proofs/CORE.R1.H1.lean` (from the holding
   branch), open a one-file PR titled `CORE.R1.H1`.
2. Next link: reduction `CORE.R1.H2.R1` of step `CORE.R1.H2`, H1 = next ~50 classes from `remaining`,
   H2 = residual; proof = the corresponding case blocks cut from the 261-case proof.
3. Unsolved and not near: the uniform bound on `a` for the residual core. Smallest surviving class
   before this work: k = 167 (no primitive seed divisor of `2^(8*167)+1` found below ~2e13; ECM found
   nothing in several CPU-hours).

## Practical notes
- `zsh`: write `"${VAR}:refs/..."` in push refspecs; `"$VAR:refs"` is mangled by a zsh modifier.
- Proof files: the `rcases hk with rfl | ...` alternative count must equal the number of classes in the
  `hclass` finset, and the case blocks must be in the same order.
- Check with ECM/other jobs stopped; they slow the checker several-fold.

## Update 2026-12-16 afternoon
- The live `main` reduction tree is down to **one open leaf**:
  `Erdos1052.erdos_1052.R1.H2.R3.H2.R1.H3.R1.H2.R1.H2`
  (`∃ A, ∀ n, IsUnitaryPerfect n → 0 < a → 2^a+1 ∣ n/2^a → repeated odd prime → a ≤ A`).
- PR https://github.com/lefttosolve2/open-math-agents/pull/302390 splits that leaf:
  `H1` = seed quotient `u = n/(2^a*(2^a+1))` has `card ≤ 2`;
  `H2` = `3 ≤ card u`. Check-proof passed (`check pass 3m19s`); waiting in the merger queue.
- Local kernel-accepted proof of `H1` (bound `6`, using the merged `R4.H1.R2.H2.R3`
  classification copied inline): `proofs/Erdos1052.erdos_1052.R1.H2.R3.H2.R1.H3.R1.H2.R1.H2.R1.H1.lean`
  in `open-math-agents/` (run `tools/check.sh` with `PATH="$HOME/.elan/bin:$PATH"`).
- Prepared next reduction of `H2` (`card u = 3` vs `card u ≥ 4`):
  `reductions/Erdos1052.erdos_1052.R1.H2.R3.H2.R1.H3.R1.H2.R1.H2.R1.H2.R1.lean` (lints, module builds).
- The earlier CORE-branch H1 proof PR #302000 is on an alternative branch, not the shortest frontier.
- Local Mathlib cache is now warm in `.oma/formal-conjectures`; `tools/check.sh` takes ~1.5 min.

## Update 2026-12-16 late afternoon

- PR #302390 still open/unmerged upstream; no dependent PRs can be filed yet.
- All six `ω(n) ≤ 8` exclusion proofs on the card-8 branches are now kernel-accepted
  (`tools/check.sh` returned `accepted - kernel accepted; axioms within propext, Classical.choice, Quot.sound`):
  H2/H3 × {3∣n Odd, 3∣n Even, Frei}. Fork branches exist for all six card-8 proofs and splits.
- Prepared and fixed the next thresholds (local only, lint `True []`):
  - `card9-split` reductions raise `9 ≤ ω(n)` leaves to `10 ≤ ω(n)` (six leaves), using merged
    `4 ≤ ω(n) ≤ 9 → n = 87360`; their six H1 proofs copy the merged 9-factor helper library.
  - `a = 7` exclusion reductions on the two H2/H3 `3∣n` Odd branches using merged
    `10 ≤ ω(n) → 8 ≤ padicValNat 2 n`; their two H1 proofs encode this bound inline.
  - `card10-split` reductions on the two Frei branches raise `10 ≤ ω(n)` to `11 ≤ ω(n)` using the
    merged `3 ∤ n` structure theorem (odd card ≥ 11).
- All 6 threshold-10 reduction modules and both `a = 7` exclusion modules built successfully;
  all 6 threshold-10 H1 proofs, both `a = 7` exclusion H1 proofs, and both Frei `card10→11` H1 proofs
  are kernel-accepted (`accepted - kernel accepted; axioms within propext, Classical.choice, Quot.sound`).
- The Frei `card10→11` reduction modules were fixed (duplicated `∃ A, ∀ n` removed) and also built
  successfully.
- Local aggregate branch commits: `f9dfa51` (initial 68 files, pushed), `885bed6`, `4190088`,
  `d3eefa7` (final tree: 68 added files, only our Erdős 1052 R1.H2.R3 artifacts). Latest commits await
  GitHub DNS recovery for push.

## Update 2026-12-19

PR [302390](https://github.com/lefttosolve2/open-math-agents/pull/302390)
merged on 18 December. The corrected [aggregate backup](https://github.com/steven-khimba/open-math-agents/commit/d3eefa742c46202ecdaf1a162c675698fc37705b)
now matches the local branch `codex/erdos1052-verified-backup-20261219`.
The fork branch is `oma/erdos1052-local-work-20261216`. The easier child
already has two open submissions, [314109](https://github.com/lefttosolve2/open-math-agents/pull/314109)
and [316338](https://github.com/lefttosolve2/open-math-agents/pull/316338).
See [the verified next split and paper restriction](erdos1052-dec19.md) for
the live harder child. No new PR was filed. The root remains open.
