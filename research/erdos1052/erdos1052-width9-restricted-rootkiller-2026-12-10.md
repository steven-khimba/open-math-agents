# Width nine: no restricted root-killer below `10⁶` — coprime moduli do not rescue the killer argument (2026-12-10)

Stream 5b of `erdos1052-five-stream-plan-2026-12-10.md`. Replay:
`experiments/w9_rootkiller_coprime.py [mmax]` (logs in
`experiments/reports/w9_rootkiller_coprime.log`,
`w9_rootkiller_coprime_1e6.log`). Continuation of
`erdos1052-width9-killer-root-failure-2026-12-10.md`.

## The restriction quantified

In the remaining three-singleton case `x = t` (baseline recipient of `b`),
`H_{f_x}(t) = a^u` with `f_x` prime `≡7 (mod 8)`, `u` odd and
`u | (t−1)/2` (Bennett–Levin). Admissible `u` counts: `t=131071`:
16 odd divisors of `65535 = 3·5·17·257`; `t=524287`: 32 odd divisors of
`262143 = 3³·7·19·73`; `t=2147483647`: 96 odd divisors of
`1073741823 = 3²·7·11·31·151·331`. Size alone does not exclude small `u`:
`a ≈ t^{(f−1)/u}` with `f` free, and capacity `u+v ≤ e` at the branching
row `a` bounds `u` only in terms of the (unbounded) row exponent `e`.
So the earlier root-killer counterexamples at `u=3,7,21,…` are
size-admissible and must be met head-on.

## Coprime moduli: the unique-root test

Choose the killer modulus `m` with `gcd(m−1, (t−1)/2) = 1`. Then
`x ↦ x^u` is a bijection on `𝔽_m^*` for **every** admissible `u`, so
`a mod m` is the *unique* `u`-th root of `H_f(t) mod m` — the spurious
extra roots that defeated the unrestricted test disappear, and the test
becomes well-defined for general `u`. A modulus is a *restricted
root-killer* if for all prime `f ≡ 7 (mod 8)` and all admissible `u`,
the unique root `a` still has `(a+1)/2` a nonzero nonresidue mod `m`
(the `u=1` case is the ordinary killer condition).

Controls asserted in the replay: killer moduli `<200000` for `8191` are
`[17,37,101,8101]`; the unrestricted counterexamples of the killer-root
note are reproduced.

## Result: none exist below `10⁶`

Search over all coprime prime moduli (27,528 / 30,493 / 28,176 of them
below `10⁶` for the three candidates):

| `t` | coprime `u=1` killer moduli | restricted counterexample `(H,u,a,(a+1)/2)` |
|---|---|---|
| 131071 | none below `10⁶` | — (its killers 13, 521 are not coprime) |
| 524287 | 5, 89, 149, 1097 | `(3,3,2,4)`, `(37,7,77,39)`, `(44,3,105,53)`, `(486,7,1018,1058)` |
| 2147483647 | 5, 41, 2273, 127217 | `(3,3,2,4)`, `(27,3,3,2)`, `(610,21,1798,2036)`, `(116113,3,62779,31390)` |

**There is no restricted root-killer below `10⁶` for any candidate.**
Moreover every coprime ordinary killer modulus already fails at the
*unique* root: e.g. for `t=524287, m=5`, `gcd(3,4)=1` so the cube root of
`H≡3` is unique, `a≡2`, and `(a+1)/2≡4` is a square mod 5 — the actual
branching base in case `c=b` with `u=3` is not excluded by this modulus,
coprimality notwithstanding. For `t=131071` there is not even a coprime
ordinary killer below `10⁶`.

## Scope

* This is a verified negative result for one proof technique (single
  killer modulus, coprime or not, `m < 10⁶`). It does not show the
  candidates can occur.
* The missing ingredient for `131071, 524287, 2147483647` remains a
  genuine replacement for `u=1` (Bennett–Levin gives it only for
  `|t| < 10⁴`, which disposed of `8191`). Combined moduli / CRT across
  several `m` with simultaneous root conditions were not tested here;
  the counterexamples above show any single coprime `m` admits
  size-admissible `(f,u,a)` classes with `(a+1)/2` square, at small `u`
  (3, 7, 21) that no size argument so far excludes.
