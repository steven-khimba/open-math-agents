# Experiment 3: bounded endpoint-core pair search

## Search performed

[`dec19-gaps-search.py`](dec19-gaps-search.py) exhaustively tests every middle
square `x^2` with `2 <= x <= 2,000,000` and every squarefree endpoint cube
core `b <= 50`.  For each core it tests the only square coefficients whose
powerful values can lie in the neighbouring-square window

`|a^2 b^3 - x^2| < 2x`.

Opposite signed differences of equal magnitude give an exact three-term
progression.  Every such candidate is then checked for consecutiveness by an
independent exhaustive enumeration of all products `a^2 b^3` in its open
endpoint interval.  The enumeration is complete because at least one of
`a,b` is at most `floor((right-1)^(1/5))`.

The recorded run is in [`dec19-gaps-search.log`](dec19-gaps-search.log).
`python3 -m py_compile erdos938/dec19-gaps-search.py` also passes.

## Outcome

Five distinct endpoint-core pairs produced a square-compatible progression.
Seven rows passed the exhaustive interval check, collapsing under scaling to
three primitive rows:

| middle root | gap | endpoint cores | gap/root |
|---:|---:|---:|---:|
| 42 | 36 | 3, 2 | 0.8571428571 |
| 854 | 316 | 10, 2 | 0.3700234192 |
| 590590 | 323900 | 2, 5 | 0.5484346162 |

All three primitive rows were already present in `triples.csv` and
`rays.csv`.  The experiment therefore found no new primitive progression and
no new family.  Its strongest narrow-gap ray in this bounded box is the known
core pair `(10,2)`, with primitive row

`729000, 729316, 729632`.

The search also found a promising-looking row that fails the full interior
test.  The core pair `(2,6)` reaches gap/root about `0.5095`, but an additional
powerful number lies in its endpoint interval.

## Meaning for the proposed strategy

Varying endpoint cores does produce gaps substantially below the adjacent-
square threshold, but this finite exhaustive box rediscovers known rays only.
The data do not support claiming a new route to infinitely many progressions.
A useful continuation would classify the Pell/conic orbits of the five core
pairs found here and prove whether each orbit necessarily acquires an
intruder.  This bounded experiment alone cannot say anything about cores
above 50 or middle roots above 2,000,000.
