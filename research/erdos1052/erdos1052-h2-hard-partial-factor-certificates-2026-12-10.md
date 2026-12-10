# H2 hard pairs: 14 of 15 excluded without complete successor factorisation (2026-12-10)

> The [later binary-seed theorem](erdos1052-h2-1201-definitive-exclusions-2026-12-10.md) closes both remaining 1201 pairs. The counts below describe the factorisation methods and their historical dispositions.

The 120-second full-GP cascade left 15 pairs incomplete in `19 ≤ e ≤ 36`.
An independent partial-factor route now excludes 14 of them. The only pair
still unresolved from that list is `(z,e) = (1201,32)`.

## Method

`experiments/h2_hard_partial.py` starts from candidate complete
factorisations of `z^e+1` returned by the FactorDB API. FactorDB supplies data,
not trusted proof. For every candidate factor, the replay:

1. verifies that the factor powers multiply exactly to `z^e+1`;
2. proves primality locally with PARI/GP `isprime`;
3. partially factors each reachable successor `p+1` with
   `factor(p+1,10^7)`;
4. verifies every partial factor product exactly and uses a factor as a prime
   demand only after another PARI `isprime` proof; and
5. stops once some simple prime has incoming demand at least two.

The unfactored composite cofactors contribute no demand. Omitting them can
only weaken the collision screen, so every recorded over-cap witness is an
unconditional exclusion for the corresponding H2 pair.

## Results

The exact bad-demand witnesses are:

| `(z,e)` | over-cap demand |
|---|---|
| `(853,29)` | `3:2, 7:2, 31:2` |
| `(661,31)` | `3:2` |
| `(1063,31)` | `7:2` |
| `(227,32)` | `11:2` |
| `(337,32)` | `7:2` |
| `(379,32)` | `3:4` |
| `(509,32)` | `3:3` |
| `(541,32)` | `3:2, 17:2` |
| `(641,32)` | `3:2` |
| `(787,32)` | `3:2` |
| `(967,32)` | `3:2` |
| `(1163,32)` | `59:2` |
| `(1217,32)` | `3:2, 7:2` |
| `(1231,32)` | `3:2` |

For `(1201,32)`, the initial odd part is the locally proved 99-digit prime

    175527934042117994664658483884920430661867801034162386865636772884131428018830469370115773797139201.

Its successor exposes the chain `37 → 19 → 5 → 3`, but the remaining
97-digit composite cofactor is not resolved and the known partial closure has
no capacity collision. This pair remains incomplete.

A separate `gp factor(q)` run with a 600-second limit returned no factor, and
PARI reports that `q` is neither prime nor a perfect power. FactorDB record
`1100000004591690154` likewise records the 97-digit value as an unfactored
composite. These are bounded negative results and add no exclusion.

## Replay

From `experiments/`:

    python3 h2_hard_partial.py run reports/h2_hard_partial_certificates.json
    python3 h2_hard_partial.py verify reports/h2_hard_partial_certificates.json
    python3 -m unittest tests.test_h2_hard_partial -v

The certificate file pins the 15 FactorDB record identifiers and all candidate
factors. The verifier performs the local product and primality proofs again.

## Consequence for H2

For `19 ≤ e ≤ 36`, the earlier complete cascade survivor `(3,19)` remains,
and only `(1201,32)` remains incomplete. Every other pair in that exponent
range is excluded by a complete cascade or by the partial-factor collision
certificates above. This does not address the eleven low-exponent screen
survivors or any `e ≥ 37` pair.
