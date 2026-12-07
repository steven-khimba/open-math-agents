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
| `audit_inequalities.py` | E3: exact audit of numeric inequalities quoted in notes |
| `lean/Erdos1052PerColumn.lean` | E10: kernel-checked per-column lemmas |
| `tests/test_upn.py` | unit tests for the arithmetic core |

## Status of the ten experiments

| # | Experiment | Status | Result |
|---|---|---|---|
| E1 | K3-Close | **partial** | `(1,2)` shape: every `e <= 40` with `p^e <= 10^18` excluded at the Fermat primes and at `(a,p)=(3,3)`. `(2,1)` shape: no example with `a <= 30`, components `<= 10^6`. The unbounded one-layer families remain open. |
| E2 | W9-SAT | **not run** | Needs a residual-row topology enumerator at width 9; the width-9 case list is prose. No technical obstruction, but it is a multi-day implementation. |
| E3 | W8-Audit | **partial** | Project ledger check passes; exhaustive sieve `n <= 10^6` gives exactly `6, 60, 90, 87360`; 12 exact inequalities from the notes re-derived. Full width-8 topology coverage is not replayed. |
| E4 | UPN-ILP | **done** | `a <= 30`, boxes `10^6` and `10^7`: exactly the five known solutions and nothing else. ILP independently cross-checked by a DFS brute force. |
| E5 | EXCHANGE | **done** | Four exact equal-abundance exchanges among the known solutions, all landing on known solutions; no one-move neighbour is unitary perfect. |
| E6 | ONE-REPEAT | **done** | `a <= 30`, box `10^6`: exactly one repeated odd base only for `90` and Wall's number. |
| E7 | TWO-TAIL | **not run** | Needs the two-tail overlap machinery (tails, residuals, event density) from the note; not present in this harness. |
| E8 | CORE-ABLATE | **partial** | Theorem 6.1's abstract construction verified exactly for every prime `7 <= L <= 61`: all listed constraints hold, so the single-prime constraints cannot bound `a`. The full constraint hierarchy was not built. |
| E9 | CYCLO-DIOPH | **done (bounded)** | `A >= 2` solutions: `7^2+1=2*5^2`, `41^2+1=2*29^2`, `239^2+1=2*13^4` in the even family; `(19^3+1)/20 = 7^3` in the odd family but `19` is not Mersenne, so it is excluded by equation (19). `A=1` hits are ordinary prime values. No unbounded classification. |
| E10 | LEAN-CORE | **done (core)** | Six lemmas compile with no `sorry`; axiom audit: only `propext`, `Classical.choice`, `Quot.sound`. |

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
