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
