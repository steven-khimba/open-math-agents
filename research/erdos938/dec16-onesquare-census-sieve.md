# One-square sieve on the independent (10^{19}) census

`dec16-onesquare-census-sieve.py` parses the 346 AP3 rows in the external
Arevalo census at `/private/tmp/dec16-938-census/census_1e19.txt`.  It does
not claim to reproduce that census or re-check its interval completeness.
Instead it verifies each listed arithmetic progression and applies the
unconditional local sieve in `dec16-onesquare-local-sieve.md` to every row
with exactly one square.

The exact output is:

```text
parsed 346 AP3 rows; one-square positions first/middle/last = [33, 169, 106]; squareless = 38
checked 297 odd-prime local conditions over 308 one-square rows
middle-square 2-adic core patterns: {'left even': 3, 'right even': 137, 'both odd': 4, 'both even': 25}
primitive rays: 16 total, 6 absent from rays.csv: [(2191593042409, 791), (9941743239168, 18359), (230433889246090, 67751), (3956529637561442, 857041), (5101499340897961, 2047657), (99119057883594849, 210669983)]
```

Every applicable condition holds.  The six newly observed primitive ratios
are a census fact, not a theorem about all clean progressions.  The 38
squareless rows also show that this one-square sieve cannot replace the
squareless part of H1; canonical descent is known separately not to move all
of them to the one-square class.

Run locally while the external census is available:

```sh
python3 dec16-onesquare-census-sieve.py /path/to/census_1e19.txt
```
