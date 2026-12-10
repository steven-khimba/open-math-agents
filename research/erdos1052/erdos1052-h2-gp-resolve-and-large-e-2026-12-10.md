# H2 cascade and factorisation ledger through e = 54 (2026-12-10)

> The [later binary-seed theorem](erdos1052-h2-1201-definitive-exclusions-2026-12-10.md) closes both remaining 1201 pairs. The counts below describe the factorisation methods and their historical dispositions.

Stream 3 of the [current five-stream plan](erdos1052-five-stream-plan-2026-12-10.md). Replay:
`experiments/h2_gp_cascade.py` modes `partial` / `resolve` /
`resolve-file`; outputs `experiments/reports/h2_partial_19_36.json`,
`h2_partial_37_54.json`, `h2_resolve_19_36.json`, `h2_resolve_37_54.json`
(plus `.log` files). Cascade and `K>2` test are exactly those of
`h2_resolve_gp.py` / `h2_large_e.py`; GP factorisations are verified
(`∏p^e = N`) before use, 120s per factor.

## Certificate and replay status

The original result JSON files and logs are retained unchanged. Two additional
all-pair certificate ledgers make the successful classifications independently
replayable:

* `experiments/reports/h2_resolve_19_36_certified.json` contains all 134
  original pairs: 119 exact exclusions and 15 explicitly incomplete pairs.
* `experiments/reports/h2_resolve_37_54_certified.json` contains all 86 pairs
  passed from the stronger partial screen: 45 exact exclusions and 41
  explicitly incomplete pairs.

Every successful record contains the complete factor chain, the exact rational
`K`, and its over-cap demand witness. `validate-resolve-pari` verifies every
factor product, proves every recorded factor prime with PARI/GP `isprime`,
reconstructs the successor closure independently from the stored factors, and
recomputes the classification. It proved 2,467 distinct primes for the first
ledger and 1,207 for the second. The 120-second timeout evidence for incomplete
pairs remains in the original logs. The certified extension ledger uses a short
retry only to give every incomplete pair a structurally checked failure record.

The complete `(3,19)` cascade is separately recorded in
`h2_control_certified.json`. Independent reconstruction gives no over-cap
demand and

    K = 8388608 / 4782969 = 1.753850...

so `SURVIVOR` here means only that this cascade screen does not exclude it.
It is not a unitary-perfect-number existence claim.

Replay from `experiments/`:

    python3 h2_gp_cascade.py --validate19-36 reports/h2_partial_19_36.json
    python3 h2_gp_cascade.py validate-partial reports/h2_partial_37_54.json 37 54
    python3 h2_gp_cascade.py validate-resolve reports/h2_resolve_19_36_certified.json original
    python3 h2_gp_cascade.py validate-resolve reports/h2_resolve_37_54_certified.json reports/h2_partial_37_54.json
    python3 h2_gp_cascade.py validate-resolve-pari reports/h2_resolve_19_36_certified.json 300
    python3 h2_gp_cascade.py validate-resolve-pari reports/h2_resolve_37_54_certified.json 300
    python3 -m unittest discover -s tests -v

The earlier `--validate19-36` implementation indexed JSON string keys with
integers and crashed before validating anything. It now performs structural
coverage checks for every exponent and checks the `e=19` reference line
exactly. Regression tests cover the `(3,19)` control, stable restart from a
certified pair, tampered demand evidence, unreachable timeout claims, and both
saved partial ledgers.

## A stronger partial cascade (used for both streams)

`z^e+1 = ∏_{d|2e, d∤e} Φ_d(z)`. Each `Φ_d(z)` is trial-divided separately
by primes `≡1 (mod d)` up to `10⁷` plus primes dividing `d` (every prime
divisor of `Φ_d(z)` is of one of these two types), and its remaining
cofactor is primality-tested **per cyclotomic factor**. This is strictly
stronger than `h2_large_e.py`, which tested primality of the whole
remaining cofactor of `z^e+1`: e.g. at `(z,e)=(103,20)`,
`Φ₈(103)/2 = 56275441` is prime, so `56275441` is a rigorous forced prime
whose successor cascade excludes the pair — the old code left it
incomplete. Validation: the stronger partial cascade reproduces the
`e=19` line of `erdos1052-h2-large-e-2026-12-10.md` exactly (189 excluded,
survivor `(3,19)`, same 14 incomplete), and GP cross-checks below confirm
all 36 pairs where it newly excludes a previously-incomplete pair.

Stronger-partial results, `19 ≤ e ≤ 36` (vs the earlier table): incomplete
pairs drop from 134 to **98** (`e=20`: 12→1, `e=24`: 7→4, `e=25`: 1→0,
`e=28`: 18→1, `e=36`: 4→0; all other exponents unchanged). Fully excluded
exponents in `19..36`: `21,25,26,27,30,33,35,36`. One complete survivor:
`(3,19)`.

## GP resolution, `19 ≤ e ≤ 36`

Of the original 134 incomplete pairs, complete GP factorisation gives:

* **119 EXCLUDED** (over-cap demand or `K>2`), including all 36 pairs the
  stronger partial cascade had newly excluded — an independent cross-check
  of the per-cyclotomic optimisation (no SURVIVOR anywhere among them);
* **15 INCOMPLETE** (a GP factorisation exceeded 120s): `(853,29)`,
  `(661,31)`, `(1063,31)`, and at `e=32`:
  `227,337,379,509,541,641,787,967,1163,1201,1217,1231`;
* **no survivors**.

So for `19 ≤ e ≤ 36`, H2 is settled except `(3,19)` (complete survivor of
both screens) and those 15 timeout pairs. The `e=32` incompletes are the
`Φ₆₄(z)` cofactors with no prime factor `≤10⁸` already recorded in
`erdos1052-h1-seed-forest-identity-2026-12-10.md`; GP at 120s/factor does
not crack the remaining semiprime-like cofactors.

## Cascade for `37 ≤ e ≤ 54`

Stronger partial cascade (2–8s per exponent, 8 workers): **no complete
survivors at any `e` in `37..54`**; fully excluded exponents
`39,42,45,50,51,54`; 86 incomplete pairs, concentrated at prime exponents
(`37`:16, `41`:10, `43`:13, `47`:13, `53`:11 — the hard factor is
`Φ_{2e}(z)`). GP resolution of those 86 (120s/factor) gives **45 EXCLUDED,
41 INCOMPLETE, 0 survivors**. Still incomplete, by exponent:
`37`:151,223,619,743,823,1213; `40`:797,1223; `41`:277,313,617,619,1213,1231;
`43`:61,433,617,631,643,743,751,1039; `46`:271; `47`:601,607,631,1201,1213,1231;
`48`:73,167,397,503,743,751,1103; `53`:313,571,643,761,1213.
(`e=38,44,49,52` incompletes all GP-excluded.)

## Updated H2 status

* `e ≤ 18`: eleven pairs survive both screens (unchanged).
* `19 ≤ e ≤ 36`: survivor `(3,19)`; 15 GP-timeout incompletes
  (12 at `e=32`); everything else excluded.
* `37 ≤ e ≤ 54`: no survivors; 41 GP-timeout incompletes.
* `e ≥ 55`: unchecked. The pattern (prime `e` leaves `Φ_{2e}` cofactors
  that resist both trial division to `10⁷` and 120s GP) is the bottleneck,
  not demand counting.

Neither H2 leaf is proved: `(3,19)`, the eleven `e≤18` pairs, and the
56 timeout-incomplete pairs above all remain open, plus `e ≥ 55`.

## Independent follow-up on the 15 hard pairs

`erdos1052-h2-hard-partial-factor-certificates-2026-12-10.md` uses locally
proved initial factorisations and partial successor factorisations to obtain
over-cap demand certificates for 14 of the 15 GP timeouts in `19 ≤ e ≤ 36`.
Thus that range now has one cascade survivor `(3,19)` and one incomplete pair
`(1201,32)`. The GP ledger is retained unchanged as the record of that method.

The same method in
`erdos1052-h2-hard-partial-factor-certificates-37-54-2026-12-10.md` excludes
40 of the 41 GP timeouts in `37 ≤ e ≤ 54`. That range now has no cascade
survivors and one incomplete pair, `(1201,47)`. Exponents `e ≥ 55` remain
unchecked.
