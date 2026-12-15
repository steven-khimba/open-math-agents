# Cap 13 closed for the sole repeated odd component 3¹⁹

**Computational result, 15 December 2026.** The original workers and their automatic continuation completed. All 82,478 prefixes are covered in 3,300 chunks, with 2,479,809,063 visits and zero unresolved states. The aggregate reused checkpoints. It did not perform a second exhaustive traversal.

| Portion | Prefixes | Visits |
|---|---:|---:|
| Resumed [5925,60000) | 54,075 | 1,218,609,853 |
| Resumed [65425,82478) | 17,053 | 520,732,787 |
| Previously completed portions | 11,350 | 740,466,423 |
| Total | 82,478 | 2,479,809,063 |

The [aggregate](../10-aggregate-replay.log) and [coverage](../10-coverage.log) agree. [Independent accounting](postcheck.log) regenerated 82,478 states via both forward and reverse generation, constructed the requests separately, matched all digest-bound records, compared all counts, and reran 17 selected chunks with the rebuilt executable. The rebuilt binary has the same hash. This is independent accounting and sampling, not an independently implemented exhaustive search. [freeze.py](freeze.py) additionally reconciles both interval logs and every aggregate row. The [archive](cap13-counts.json.gz) holds the ordered request-bound names and count triples. Its uncompressed SHA256 is in [freeze.log](freeze.log).

## Mathematical scope

The [path-cover reduction](../../research/erdos1052/erdos1052-h2-3e19-deep-cover-2026-12-12.md) uses the known supply bounds of 8, 9, 10 and 11 through 2^38, 2^50, 2^64 and 2^96. Its [fixed closure](../../research/erdos1052/erdos1052-h2-3e19-forced-terminal-2026-12-10.md) leaves 14 copies of 3 to supply. For A=v₂(n)≥257 the search rules out the relaxed forest of capacity 13 with abundance at least

    (3^14/2^22) / ((1+2^(-257))(1+2/2^224))

and strictly below 3^14/2^22. A charge beyond 2^224 could be deleted with its ancestor path at a cost factor at most 1+2/2^224. A charge already paid by the binary seed also leaves at most 13 forest charges. Thus under the stated reductions all 14 copies must be paid by simple rows through 2^224. The command header records a horizon 2^82−1. The actual deep backend computes a dynamic search limit from each deficit and returns unresolved on encountering its guards.

Odd A is therefore excluded since the seed pays 3. For even A the [earlier shape argument](../../research/erdos1052/erdos1052-h2-3e19-even-exponent-shapes-2026-12-12.md), including the separate 4 modulo 8 replay, leaves A=2^t. The [new sieve](order.md) and [index list](indices.log) give the strengthened finite remainder. The [small A replay](finite.log) checked 1 through 256. These deductions use the earlier reductions and finite native computations. They have not been kernel-checked as a complete theorem and cover no other repeated core.

## Reproduction

Run python3 -B ten/cap-new/postcheck.py and python3 -B ten/cap-new/freeze.py at the research root. The [existing runbook](../10-cap13-replay.md) gives the original command and identities. The early failed chain messages and the earlier incomplete snapshots are historical. The final successful chain is visible in the last three lines of [10-chain.log](../10-chain.log).

**Final branch bound from these calculations.** The sieves reached t=188 inclusive, returning no surviving candidates up to t=221. With the reductions above this gives A≤2^187 for this sole repeated component. Twelve previously open indices were excluded and 105 remain, from t=20 to t=187. Their list is in [indices.log](indices.log). No claim of eliminating the entire branch is made.
