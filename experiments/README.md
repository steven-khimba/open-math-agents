# Erdős 1052 experiments

Executable companions to
[`erdos1052-experiment-plan-2026-12-07.md`](../research/erdos1052/erdos1052-experiment-plan-2026-12-07.md).

Everything here is exact integer / rational arithmetic.  No probabilistic
primality is trusted for a final claim: SymPy's `isprime` is used for
primality, and every candidate unitary perfect number is re-verified with
`sigma*(n) == 2n` computed from an exact factorisation.

## Environment

- Python 3.12, SymPy 1.14, OR-Tools 9.15 (`cp_model`), NetworkX available.
- Lean checks use the pinned `leanprover/lean4:v4.33.1` toolchain with
  Mathlib v4.33.1, from the local `.oma/formal-conjectures` lake project.

## Layout

| File | Purpose |
|---|---|
| `upn.py` | exact `sigma*`, abundance, components, boundary data |
| `ilp.py` | exact binary ILP with support closure and sound box truncation |
| `brute_force_check.py` | independent DFS cross-check of the ILP |
| `e1_k3.py` | E1: boundary `K=3`, one-repeated-base exact closure scan |
| `e1b_boundary_sweep.py` | E1: boundary sweep over repeated counts |
| `e3a_exhaustive_range.py` | E3: exhaustive sieve for `n <= 10^6` |
| `e4_upn_search.py` | E4: box search for `a <= 30` |
| `e5_exchange.py` | E5: equal-abundance exchanges and one-move neighbourhoods |
| `e8_abstract_model.py` | E8: replay of the abstract feasibility construction |
| `e9_cyclotomic.py` | E9: the exponential equations of the `(2,1)` shape |
| `e11_xc_strata.py` | E11: box search stratified by `Xc`, the seed-quotient prime count |
| `audit_inequalities.py` | E3: exact audit of numeric inequalities quoted in notes |
| `lean/Erdos1052PerColumn.lean` | E10: kernel-checked per-column lemmas |
| `lean/Erdos1052LayerCount.lean` | layer count of `2^a+1` |
| `lean/Erdos1052LayerDecomposition.lean` | full layer decomposition |
| `lean/Erdos1052LayerPrimeCost.lean` | layer primes have dyadic cost one |
| `lean/Erdos1052SquareEmission.lean` | even-exponent components emit only to cost-one primes |
| `w9_three_singleton_baseline.py` | width nine: exact baseline-recipient residue classes (BSGS) and the exclusion of `x = 8191` |
| `w9_killer_search.py` | width nine: killer moduli for the large candidates; root-killer test fails for general u |
| `h1_cascade.py` | H1 leaf: cascade screen excludes 193 of 204 primes z<1269 for all a |
| `h2_cascade.py` | H1/H2 screens: K>2 abundance test + H2 cascade for e<=18 |
| `h2_large_e.py` | H2 cascade for e>=19: cyclotomic partial factorisation + partial-K test |
| `h2_gp_cascade.py` | resumable H2 cascade runs with exact factor-chain certificates and an independent PARI primality verifier |
| `h2_hard_partial.py` | locally verified partial-factor collision certificates for the 15 hard H2 pairs |
| `h2_hard_partial_37_54.py` | offline-verifiable partial-factor certificates for the 41 hard pairs in e=37..54 |
| `h1_targeted_ilp.py` | H1 survivors: exact ILP per (z,a), no box/width cap (a<=160 complete) |
| `tests/test_upn.py` | unit tests for the arithmetic core |

## Status of the ten experiments

| # | Experiment | Status | Result |
|---|---|---|---|
| E1 | K3-Close | **partial** | `(1,2)` shape: every `e <= 40` with `p^e <= 10^18` excluded at the Fermat primes and at `(a,p)=(3,3)`. `(2,1)` shape: no example with `a <= 30`, components `<= 10^6`; and for `a <= 60`, `e, f <= 60`, both repeated bases seed primes, 25 tuples pass the local equations but the exact closure check kills every one (0 survivors). The unbounded one-layer families remain open. |
| E2 | W9-SAT | **partial (solver-driven)** | `e2_width_search.py`: exact ILP over *all* topologies with a component-count cap. For `a <= 40` and width `<= 12`, the only solutions are the five known ones (Wall's appears at width 11); no `UNKNOWN` cases. The full width-9 topology enumeration is still not implemented. |
| E3 | W8-Audit | **partial** | Project replays pass (`prime-product-gap`: 16632+4360 products; `two-receiver`: 35928 sums, 999 rows, 25 configurations; exact ledger on all five examples); exhaustive sieve `n <= 10^6` gives exactly `6, 60, 90, 87360`; 12 exact inequalities from the notes re-derived. Full width-8 topology coverage is not replayed. |
| E4 | UPN-ILP | **done** | `a <= 30`, boxes `10^6` and `10^7`: exactly the five known solutions and nothing else. ILP independently cross-checked by a DFS brute force. |
| E5 | EXCHANGE | **done** | Four exact equal-abundance exchanges among the known solutions, all landing on known solutions; no one-move neighbour is unitary perfect. |
| E6 | ONE-REPEAT | **done** | `a <= 30`, box `10^6`: exactly one repeated odd base only for `90` and Wall's number. |
| E7 | TWO-TAIL | **not run** | Needs the two-tail overlap machinery (tails, residuals, event density) from the note; not present in this harness. |
| E8 | CORE-ABLATE | **partial** | Theorem 6.1's abstract construction verified exactly for every prime `7 <= L <= 61`: all listed constraints hold, so the single-prime constraints cannot bound `a`. The full constraint hierarchy was not built. |
| E9 | CYCLO-DIOPH | **done (bounded)** | `A >= 2` solutions: `7^2+1=2*5^2`, `41^2+1=2*29^2`, `239^2+1=2*13^4` in the even family; `(19^3+1)/20 = 7^3` in the odd family but `19` is not Mersenne, so it is excluded by equation (19). `A=1` hits are ordinary prime values. No unbounded classification. |
| E10 | LEAN-CORE | **done (core)** | Six lemmas compile with no `sorry`; axiom audit: only `propext`, `Classical.choice`, `Quot.sound`. |

## Extra formulations (added 2026-12-07)

### Odd-part sieve (`m_sieve.py`)

For `n = 2^a * m` with `m` odd, unitary perfection is equivalent to

    sigma*(m)/m = T_a = 2 - 2/(2^a + 1).

With `d(m) = 2m - sigma*(m)` this says `m = d(m)(2^a+1)/2`, so `m` is the odd
part of a unitary perfect number exactly when

    d(m) > 0,   d(m) | 2m,   2m/d(m) - 1 is a power of two.

This is support-free: it needs no bound on the size of individual
components.  A numpy sieve computes `sigma*(m)` for all odd `m <= M`.

Result: for `M = 10^8` (52 s), `M = 4 * 10^8` (11 min) and `M = 10^9`
(10 min) the only candidates are `m = 3, 15, 45, 1365` (i.e.
`6, 60, 90, 87360`).  Wall's odd part is about `5.6 * 10^14`, outside the
range.

`m_sieve_segmented.py` is the memory-bounded version (segments of 32M odd
numbers, residual-cofactor split so large primes cost no Python loop).  It
agrees with `m_sieve.py` at `10^6` and `10^7`, and at `M = 4 * 10^9`
(93 s of sieving, 12,600 exact sample checks) and `M = 10^10`
(177 s of sieving, 31,400 exact sample checks) the candidates are again
exactly `3, 15, 45, 1365`, each re-verified by `sigma*(n) = 2n`.

### Dyadic-abundance spot-check (`e6b_dyadic_claim.py`)

Exhaustively checks the low-mass dyadic theorem for all `W <= 10^6`: every
`W` with dyadic unitary abundance and at most one repeated odd base has
abundance exactly 2.  Four `W` qualify and none is a counterexample.

### Width search (`e2_width_search.py`)

The exact ILP plus a cardinality cap `sum x <= w` searches every topology at
once.  For `a <= 40`, `w <= 12` and the box `B = max(10^6, largest seed
prime)` the only solutions are the five known ones, with no `UNKNOWN`
(solver-timeout) cases.  The same sweep for `41 <= a <= 64` gives no solution
at all for every one of the 24 exponents (288 cases, no `UNKNOWN`): `a = 61`
was the last one, rerun with a larger solver budget and all 12 widths
`INFEASIBLE`.  This is a bounded computational counterpart of the width-9
frontier, not a proof.

### Near-miss spectrum (`e12_near_miss.py`)

For all odd `m <= 10^10` (473 s), with `d(m) = 2m - sigma*(m)`: only **36** of
5·10^9 values satisfy the exact integrality `d(m) | 2m`; of these 4 are the
known UPN odd parts, 1 is trivial (`m = 1`), and 31 fail only the
power-of-two test on `2m/d - 1`.  Ranking by closeness of `sigma*(m)/d` to a
power of two is meaningless: the top near-misses have relative distance
`~ 1/m`, which is just the granularity of the rational grid (it improved
100-fold from `10^8` to `10^10` exactly as the range did).  The honest
conclusion: numerical closeness is cheap, the exact dyadic condition is what
concentrates on the five solutions.

### `Xc` stratification (`e11_xc_strata.py`)

`Xc = omega(n / (2^a * (2^a + 1)))` counts the odd bases whose exponent
exceeds the seed's valuation there.  Fixing `Xc` in the exact ILP gives, for
`a <= 40` and the `10^6` box, exactly the strata `Xc = 0, 1, 2, 8` at
`a = 1, 2, 1/6, 18` -- the five known solutions, with Wall's number at
`Xc = 8`.  `Xc = 3..7` is empty in the box (bounded evidence only).

### Dyadic-band long shot (`finite_unitary_perfect_iff_dyadic_bands`)

The merged `R4` lemma `two_small_primes_in_seed_quotient` (for `a >= 8` at
least two seed-quotient primes below `128(a+1)`) and
`Timo1052BoundedTwo.card_le` (`primeFactors.card <= a + 2`) do **not**
bound the number of occupied dyadic bands: they only force small bands to
be occupied.  A high row costs at least one unit of the exact dyadic budget
`sum t_i = a + 1`, so the band count is bounded only by `O(a)`, and
bounding it uniformly is *equivalent* to finiteness by the wiki lemma of the
same name.  The route is therefore circular as stated; recorded as a dead
end, not a result.

## Verification campaigns

- `reports/replay-campaign-2026-12-09.log`: every `*-replay.py` script in
  `research/erdos1052` (89 files) run with a 300 s cap. 88 pass with no
  arguments; `erdos1052-a55-pari-certified-remaining-replay.py` passes with
  its `selftest` argument. No timeouts, no assertion failures.
- `reports/py-campaign-2026-12-09.log`: every `*.py` in `research/erdos1052`
  that contains assertions, run with a 120 s cap and classified as
  PASS / FAIL / TIMEOUT / NEEDS-ARGS.

## Commands

```sh
cd experiments
python3 -m unittest discover -s tests -v

python3 brute_force_check.py
python3 e1_k3.py
python3 e1b_boundary_sweep.py --bound 1000000
python3 e3a_exhaustive_range.py --n-max 1000000
python3 e4_upn_search.py --bound 1000000
python3 e5_exchange.py
python3 e8_abstract_model.py
python3 e9_cyclotomic.py
python3 audit_inequalities.py
python3 m_sieve.py --m-max 100000000
python3 e2_width_search.py --a-max 40 --w-max 12

# H2 certificate controls and validation
python3 h2_gp_cascade.py --validate19-36 reports/h2_partial_19_36.json
python3 h2_gp_cascade.py validate-partial reports/h2_partial_37_54.json 37 54
python3 h2_gp_cascade.py validate-resolve-pari reports/h2_resolve_19_36_certified.json 300
python3 h2_gp_cascade.py validate-resolve-pari reports/h2_resolve_37_54_certified.json 300
python3 h2_hard_partial.py verify reports/h2_hard_partial_certificates.json
python3 h2_hard_partial_37_54.py verify reports/h2_hard_partial_37_54_certificates.json

# Lean (from the lake project that owns the pinned toolchain)
cd ../../open-math-agents/.oma/formal-conjectures
export PATH=/Users/stevenkearney/dev/lefttosolve-work/.elan/bin:$PATH
lake env lean ../../../erdos1052-research/experiments/lean/Erdos1052PerColumn.lean
```

Generated JSON reports live in `reports/`.

## Honesty notes

- A box exclusion is *not* a proof that no unitary perfect number exists
  with that `a`.  Every report records the box.
- The ILP is exact for the box: support closure plus full valuation rows
  make a 0/1 solution equivalent to `sigma*(n) = 2n`.
- The closure scan in `e1_k3.py` is exact for each factored `(p,e)` but is
  bounded by `p^e <= 10^18` (exact factorisation limit).
- `e9_cyclotomic.py` is a finite scan; `A=1` hits are expected to be
  infinite and are not exclusions.
