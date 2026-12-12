# H1 conditional z=5 leaves: 3 of 9 checker-accepted (2026-12-12)

Context: `.cache_hargrave/h1-next/STATUS.md` records the split route
(PR #258204 splits H1 into z=5 / z≠5; the non-five survivors
3/11/139/199/271 and the cascade residual already have locally
checker-accepted leaves). The z=5 case is split by prime
divisibility into 9 conditional leaves (`five-conditional-leaves.json`),
each a standalone OMA proof under the 512 KiB cap, checked sequentially
by `check_conditional_leaves.py` in `staging/`.

## Bug found and fixed

All 8 not-yet-checked leaves failed lint-free compilation at
`theorem hN : 0 < P.N := by positivity` — the `P.N` projection does not
unfold for `positivity`. Fixed to `by decide` in the generator
(`experiments/bridge_h1/fast5/generate_direct_boolean.py`), the
generated branch inputs, and all staged proof files (27 files).

## Accepted verdicts (full `tools/check.sh`, standard axioms)

| Leaf flags (37, 79, 19, 383, 131071, 16381, 1048573) | Tasks | Time | Verdict |
|---|---:|---:|---|
| 37∈, 79∈, 19∉ | 137 | 36 s | accepted (earlier) |
| 37∈, 79∈, 19∈, 383∉, 131071∉ | 72,399 | 367 s, 8.3 GB RSS | accepted, hash `b7c1bbce1b43` |
| 37∈, 79∈, 19∈, 383∈ | 78,480 | 1024 s, 8.9 GB RSS | accepted, hash `184ecf783155` |

Axiom audit in each accepted log:
`'OMA.solution' depends on axioms: [propext, Classical.choice, Quot.sound]`.

## Update: 123k leaf times out; further split works (2026-12-12)

The 122,978-task leaf (37∉, 79∉, 1048573∈) was **rejected:
timeout over 30 minutes** (submission killed at 1800s, 6.1 GB RSS —
compute-bound, not memory). Kernel task cost is very heterogeneous
(72k-task leaf: 367s; this branch: >1800s for 123k), so remaining
leaves ≥123k tasks cannot be single leaves.

`generate_conditional_partitions.py --threshold 90000` gives a
23-leaf partition (largest 83,654 modelled tasks), but switching
trees would orphan the accepted leaves. Instead the timed-out leaf
was split in place (new reduction `.H1.R1` on 487, then 1951;
staging in `.cache_hargrave/h1-next/direct-small-enumerator/sub487/staging2/`):

| Sub-leaf flags (…, 1048573∈, 487, 1951) | Tasks | Result |
|---|---:|---|
| 487∈ | 40,883 | **accepted 396s, 10.9 GB RSS, standard axioms** |
| 487∉, 1951∈ | 51,318 | **accepted 925s, standard axioms** |
| 487∉, 1951∉ | 35,830 | **accepted 1137s, 11.1 GB RSS, standard axioms** |

Generation: `generate_conditional_frontier.py` (required/forbidden,
limit 4000, missing-required-guard) → `generate_direct_boolean.py`
→ `assemble_conditional_oma.py` (root argument needs the `.root`
suffix: `<Namespace>.root.checked`). All three subleaf proofs pass
OMA lint (181–186 KB).

### Remaining heavy leaves pre-split in staging3 (2026-12-12)

The other five heavy leaves were split in place the same way
(`.cache_hargrave/h1-next/direct-small-enumerator/suball/staging3/`,
7 new reductions + 15 proofs, **all 22 files pass OMA lint**;
frontier task counts in parentheses):

* A (138,351): on 4194271, then 20023 → 51,527 / 49,900 / 51,872 / 49,121
* B (152,324): on 9397, then 6007 → 65,023 / 42,004 / 55,179
* C (142,508): on 61 → 75,716 / 67,028
* D (171,191): on 61, then 19 → 50,689 / 55,178 / 65,611
* E (152,786): on 1279, then 151 → 62,024 / 11,434 / 83,654

Kernel checks for these 15 are queued sequentially after the
1951∈ subleaf; largest (E3 83,654, C1 75,716) may still need a
further split depending on branch task cost.

**Result (2026-12-12): all 15 accepted** by full `tools/check.sh`
(120s–1475s each; slowest E1 1474.5s, under the 1800s submission
cap; all standard axioms). The B/D/E 3-hypothesis reduction proofs
initially had wrong nested-case structure and were fixed before
the sweep. With the sub487 trio and the three unsplit leaves
(137 / 72,399 / 78,480 tasks), the **entire z=5 conditional tree
is now locally checker-verified end to end**: every leaf of the
9-case divisibility split has an accepted verdict. Remaining
blocker is purely upstream: PR #258204 (parent z=5/z≠5 reduction)
must merge before the child reductions/proofs can be submitted
in dependency order.

## Remaining 6 leaves (task counts from branch JSONs)

* 37∈, 79∈, 19∈, 383∉, 131071∈ — 138,351 (running next was
  37∉, 79∉, 1048573∈ — 122,978, launched 2026-12-12 ~00:05 GMT)
* 37∈, 79∉ — 152,324
* 37∉, 79∈, 16381∈ — 142,508
* 37∉, 79∈, 16381∉ — 171,191 (largest; at the slowest observed rate
  ~77 tasks/s this projects to ~37 min, over the 30 min submission
  cap — may need the prepared two-level split instead)
* 37∉, 79∉, 1048573∉ — 152,786

## Blockers unchanged

* Upstream PR #258204 (the parent z=5/z≠5 reduction) is OPEN with a
  passing check but no review; child proof PRs cannot be submitted
  until it merges and the catalogue exposes the steps.
* z=181 standalone leaf still needs an isolated full check
  (earlier run terminated under swap pressure; exact current source
  passes lint, no verdict yet).
