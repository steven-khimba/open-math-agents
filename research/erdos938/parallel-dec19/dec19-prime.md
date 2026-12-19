# Does prime j help in the D=23 family?

The initial signal weakened on new data. Keep composites in the search. These are deterministic counts from one orbit, with no claim of independence or random sampling.

| Odd j after excluding multiples of 7 and 15 | Squarefree b cutoff | Prime survivors | Composite survivors |
|---|---:|---:|---:|
| 25–401, original pilot | 10000 | 6/70 | 1/82 |
| 403–1501, new indices | 10000 | 9/160 | 10/280 |
| 1003–3001, larger shallow run | 100 | 16/263 | 31/537 |

The last two samples overlap. For new indices through 1501, the one-sided Fisher tail is 0.217 at cutoff 10000, a descriptive comparison only. See dec19-prime-check.log for intermediate thresholds.

For odd n start x+y√23 at 5+√23 and multiply by 24+5√23 for each increment of two. At n=23j the code verifies x²−2=23y² with 23 dividing y. Between (x−2)² and x²−2 the only square is (x−1)². For each squarefree b≥2, the largest a with a²b³ below the upper endpoint is floor(sqrt(floor((x²−3)/b³))). Its value cannot be a square, so the lower endpoint test is decisive for this b. The two polynomial obstructions in density.md justify filtering multiples of 7 and 15. A zero in the first_b_or_zero column leaves all larger cores unresolved. The check script compares an independent trace recurrence, verifies the index sets, cross-checks the overlapping cutoffs and tests 172 explicit witnesses.

Run from this directory with GMP installed.

    g++ -std=c++17 -O3 -I/opt/homebrew/include dec19-prime.cpp -L/opt/homebrew/lib -lgmpxx -lgmp -o /private/tmp/dec19-prime
    /private/tmp/dec19-prime 1 1001 10000 > dec19-prime.csv
    /private/tmp/dec19-prime 1003 3001 100 > dec19-prime-extended.csv
    /private/tmp/dec19-prime 1003 1501 10000 > dec19-prime-deep.csv
    python3 dec19-prime-check.py
