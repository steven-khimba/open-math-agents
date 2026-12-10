# Handover summary — Erdős 1052 research state (2026-12-10)

For the next agent taking over. Head commit at time of writing: `496787e`
on branch `codex/erdos1052-forest-bounds` in the `erdos1052-research`
worktree. Push with:

    git push https://github.com/steven-khimba/open-math-agents.git HEAD:refs/heads/codex/erdos1052-forest-bounds

(`lefttosolve2` push returns 403; the fork above works.)

## Objective

Follow the [current five-stream plan](erdos1052-five-stream-plan-2026-12-10.md).
The older next-step list below is historical. In particular, prioritise the
Lean bridge for Hargrave's exponent-two theorem over extending the H1
bounded search. For H2, use the [low-exponent evidence ledger](erdos1052-h2-low-exponents-2026-12-10.md)
and the [3¹⁹ seed replay](erdos1052-h2-3e19-seed-collisions-2026-12-10.md),
which excludes all binary exponents through 256 and 42 entire classes of
their two-adic valuations. The [uniform-bound audit](erdos1052-uniform-bound-gap-audit-2026-12-10.md)
records the remaining width and two-arm alternatives.

Prove/reduce the uniform bound on `v₂(n)` for unitary perfect numbers
(wiki frontier leaf
`Erdos1052.erdos_1052.R1.H2.R3.H2.R1.H3.R1.H2.R1.H2`). Still open.
The `R49` route needs four leaves; `R49.H1` (squarefree) and
`R49.H2.R1.H1/H2/H3` are solved upstream.

## Desk / PR state (last checked 2026-12-10)

- **PR #241016 merged** (2026-12-10): splits `R49.H2.R1.H4` into
  **H1** (unique repeated odd prime `z<1269`, exponent exactly 2) and
  **H2** (exponent ≥ 3).
- **PR #228887 still open/unmerged**: `X.H2.R1` split by
  `ω(n/(2^a(2^a+1))) ≤ 2` vs `≥3`.
- Leases for `…H4.R1.H1` / `…H4.R1.H2` still return
  `404 not_found_or_solved` — retry each session.
- Board API: `https://lefttosolve.com/api/desk/board?problem=Erdos1052.erdos_1052`
  (30 notes; re-fetch if the local dump is stale).
- ⚠️ Do **not** call `/api/desk/next` without a `problem=` parameter — it
  takes an unrelated lease. Release accidents with
  `POST /api/desk/release?lease=<id>&reason=other`.

## Verified results

All notes are in `research/erdos1052/`, replay scripts in `experiments/`.
Nothing below proves a leaf; everything is verified narrowing.

### Width nine (`erdos1052-width9-*.md`)

- One-repeat fixed-set case excluded. Every surviving fixed set has
  `C_S ≥ 11`. The bound `C_S ≥ 47` applies to the all-high
  three-singleton configuration.
- Three-singleton graph: `x=8191` excluded as baseline recipient of `b`
  (Bennett–Levin Prop. 1, `|x|≥10⁴` outside the four known NL solutions,
  read from arXiv:1312.4037; order-13 subgroup argument; mod-17 killer;
  exact deficit identity
  `D_S = x^{f_x−k} y^{f_y−l} z^{f_z−j} a^{e−u−v} b^{g−w−i}`).
  A gap in the first proof (`f_z=j` unjustified) was found and repaired
  via `N/(ab)<1` forcing full supply. Replay:
  `experiments/w9_three_singleton_baseline.py` (own BSGS — sympy
  `discrete_log` with explicit `order` returns wrong answers).
- Killer moduli exist for `131071, 524287, 2147483647`, but a root-killer
  test **fails for general `u`** (explicit counterexamples): the argument
  does not extend past `u=1`. Script: `w9_killer_search.py`.
- Role `z=8191`: reduced to 558 classes mod 23400; two known Mersenne
  exponents survive (`11213, 82589933`); not excluded.
- Two-repeat fork: the corrected total-cost enumeration found no fork
  for `C₂ ≤ 270`. See [the corrected replay](erdos1052-width9-fork-box-270-2026-12-10.md). The Matveev
  step is vacuous in `log q`; `C₂ = ⌊log₂(q^f/3^{C_p})⌋+1`, so the missing
  ingredient is a bound on `q^f`.
- Four- and five-repeat cases: reduced, open.

### H1 leaf (unique repeated prime, exponent 2)

Notes `erdos1052-h1-*.md`; scripts `h1_cascade.py`, `h2_cascade.py`,
`h1_targeted_ilp.py`.

- Cascade demand screen: 193/204 primes `z<1269` excluded for all `a` → 11.
- Abundance factor `K_z>2`: excludes `31, 179, 349, 499` → **7 remain:
  `3, 5, 11, 139, 181, 199, 271`**.
- Seed-forest identity `K_z·z^{resid} = 2^{V_z}` holds for all 11
  (telescoping perfect demand tree): abundance is automatic given the
  forest. ⚠️ Erratum: residual capacity at `z` is 2 (not 0) for
  `z≠3`; banner added to the cascade note. Open content:
  `2^a+1 = z^ε·∏roots` with successor-closed seed forest; ε/γ table by
  `ord_z(2)`+LTE (`z=199,271`: `ε=0, γ=2`; `z=181`: `ε≥1` needs `a=90·odd`).
- Targeted exact ILP (closure of `{z} ∪ factors of 2^a+1`, columns
  `(z,2)` fixed + `(p,1)`; no box, no width cap; control `(3,1)` finds
  `n=90`): **no solutions for `a ≤ 160`** at all seven survivors.
  With the PARI backend: `a=161..320` complete for `z=3,5` except
  timeouts at `a=269,312` (both z). `z=11` through `a=276` same pattern
  (sympy backend); `z=139,181,199,271` not yet re-run in that range.

### H2 leaf (exponent ≥ 3)

- Cascade survivors for `e≤18`: eleven pairs
  `(3,3),(7,3),(13,3),(3,4),(5,4),(7,4),(11,4),(3,5),(3,7),(3,11),(3,13)`.
- `e=19..36` (`experiments/h2_large_e.py`, cyclotomic partial cascade):
  exponents `21,26,27,30,33,35` fully excluded; one complete survivor
  `(3,19)`; **134 incomplete pairs** (cofactors with all prime factors
  `>10⁷`; `e=32` trial division to `10⁸` resolved only 4/44).
- `e≥37` unchecked.

### Desk-board imports assessed (`erdos1052-desk-*.md`)

- schure1 terminal lemmas 1693613/1687377: proofs correct, **inapplicable**
  (need simple exponent-1 terminals; ours are repeated). Reusable:
  two simple Mersenne terminals with indices `b<c` force `a ≥ 2b+c−1`.
- Abundance bound 1673160: **verified** (`experiments/verify_1673160_abundance.py`);
  corollary `p ≤ (2^{a+1}c)^4` for simple `p`; too weak to bound `a`.
  Fork corollary from 1780418: no simple daughter of `q^f` divides `2^a+1`.
- Maciejewski certxiv:2611.00005: statement confirmed verbatim, but TCB-3,
  unreviewed, self-published in the author's own journal, claim
  `verified:false`, no certificate emitted. It is a finite exclusion
  (21 exponents, no component box), **not** progress on the leaf's upper
  bound; complementary to our `a≤64` sweeps. Trap:
  `arXiv:2611.00005` is an unrelated MRI paper.
- KGH1113 "no new UPN with <13 components": **unverified/unreproducible**;
  do not rely on it.
- True Wall number: `146361946186458562560000 =
  2^18·3·5^4·7·11·13·19·37·79·109·157·313` (`a=18, c=625`).

### Foundations (earlier)

Kernel-checked Lean lemmas (only `propext, Classical.choice, Quot.sound`);
odd-part sieve to `10^10` finds only `m=3,15,45,1365`; width sweep
conclusive for `a≤64` at width ≤12 (box `10^6`); 28/30 standalone Lean
files compile clean.

## Background job outcome (`h2_resolve_gp.py 32 32`)

Ran to its 2400s timeout (SIGTERM). Streamed per-pair output (no summary
line was emitted) shows, in list order through at least `z=967`:

* incomplete (GP factorisation timeout): `z ∈ {337, 541, 641, 787, 967}`;
* **no survivors printed**;
* every other processed pair produced no incomplete/survivor line, i.e.
  was excluded by the exact cascade (inferred from streamed output —
  treat as such, not as a summary-line result).

Unprocessed at kill: some subset of
`{983, 991, 1021, 1163, 1201, 1213, 1217, 1223, 1231}` (`983` at least
started). To finish: re-run
`python3 h2_resolve_gp.py 32 32` (GP cache is per-process, so resolved
pairs are recomputed) or edit the `INCOMPLETE[32]` list to the remaining
values; then run the other exponents
(`python3 h2_resolve_gp.py 19 36`).

## Next steps (in order)

1. Collect `h2_resolve_gp.py` results; record excluded/survivor/incomplete
   per pair; commit + push.
2. Finish GP-backend H1 ILP: `a=269,312` at `z=3,5`; `a=161..320` for
   `z=11,139,181,199,271`; then extend `a`.
3. Analytic H1 step: bound `a` from the root-product equation
   `2^a+1 = z^ε·∏roots` + successor closure (see ε/γ table in
   `erdos1052-h1-seed-forest-identity-2026-12-10.md`).
4. H2: `e≥37` cascade; resolve remaining incomplete pairs via GP.
5. Width nine: bound `q^f` for the fork; replacement for `u=1` at
   `131071/524287/2147483647`.
6. Retry H1/H2 leases; check PR #228887 each session.

## Environment notes

- Worktree: `/Users/stevenkearney/dev/lefttosolve-work/erdos1052-research`.
- `gp` (PARI/GP) is installed and is the right factorisation backend:
  `gp -q -s 1000000000` with script `print(factor(N))`. Sympy `factorint`
  times out on cyclotomic semiprimes (smallest prime factor `>10¹³`).
  `h1_targeted_ilp.factor_fast` already wraps GP with verification+cache.
- `numpy` available. 8 cores.
- Stale git lock: check
  `open-math-agents/.git/worktrees/erdos1052-research/index.lock`
  (delete only if no git process is running).
- Untracked subagent scratch files exist in the worktree; one unstaged
  edit to `erdos1052-charged-layer-determination.md` is **not** from this
  session — leave it alone.
- `tools/oma.sh check <id>` needs
  `PATH=…/lefttosolve-work/.elan/bin:$PATH` and
  `OMA_FC=…/open-math-agents/.oma/formal-conjectures`.
