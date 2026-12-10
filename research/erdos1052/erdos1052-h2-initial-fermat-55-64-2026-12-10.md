# Conditional H2 screen at the initial Fermat bases, `e = 55..64`

Replay:

```text
cd experiments
python3 h2_initial_fermat_screen_55_64.py reports/h2_initial_fermat_55_64.json
```

The JSON ledger is `experiments/reports/h2_initial_fermat_55_64.json`.
The screen uses the stronger partial cyclotomic cascade in
`h2_gp_cascade.partial_one`, whose exclusions are based only on locally
checked forced prime factors.  A missing factorisation is retained as
`INCOMPLETE`; it never becomes an exclusion.

## Conditional input

Use the exact binary-seed lemma in the following form.  When the fixed
`z^e` cascade has already supplied the unique simple `3`, `z != 3`, and
`z` divides the initial Fermat factor of the binary seed, a base below 1269
must satisfy `z == 2 (mod 3)`.  The eligible initial-Fermat bases are then

```text
z = 5, 17, 257, 641,
```

from Fermat stages `1, 2, 3, 5`, respectively.  This is a restriction on
the stated binary-seed branch.  The computation below does not assert that
every H2 configuration lies in that branch.

## Results

| repeated exponent `e` | conditional bases excluded | incomplete conditional bases |
| --- | --- | --- |
| 55 | 5, 17, 257, 641 | — |
| 56 | 5, 17, 257, 641 | — |
| 57 | 5, 17, 257, 641 | — |
| 58 | 5, 17, 257, 641 | — |
| 59 | 5, 17, 257, 641 | — |
| 60 | 5, 17, 257, 641 | — |
| 61 | 5, 17, 257, 641 | — |
| 62 | 17, 257, 641 | 5 |
| 63 | 5, 17, 257, 641 | — |
| 64 | 17, 257 | 5, 641 |

There were no complete cascades without a local exclusion.  The three
unresolved conditional pairs are `(5,62)`, `(5,64)`, and `(641,64)`. Their
partial factorisations gave neither an over-cap demand nor a partial abundance
factor above two.  They are unclassified by this screen.

For example, the stored demand witnesses at `e=55` already overfill simple
`3` at each of the four bases.  The ledger records the exact forced-demand
map and whether the partial abundance factor is above two for each pair.

This extends the H2 cascade ledger beyond `e=54` only on the initial-Fermat
branch.  It does not settle arbitrary `e >= 55`, nor the configurations
where the binary-seed lemma's hypothesis fails.
