# Partial Fermat successor certificates for the repeated part 3¹⁹

The [earlier replay](erdos1052-h2-3e19-seed-collisions-2026-12-10.md)
excluded 42 classes of `v₂(a)`. The new scan of the
[Fermat Search factor catalogue](https://www.fermatsearch.org/factors/faclist.php)
certified 99 of the 122 catalogue indices through 512. The union excludes
**102 classes of `v₂(a)`**, a gain of 60 classes. The largest certified
index is 480. The new certificates, including at the largest indices,
apply to every odd multiple of the corresponding `2^t`.

The independence from the full seed factorisation is essential. For a
certain prime divisor `r` of `2^(2^t)+1`, the seed supplies `r` at
least once for every `a=2^t m` with `m` odd. The row at `r) is
simple. Any proved prime divisor of its successor is forced, and the same
holds down a chain of simple successors. Each certificate lists only
distinct source-target edges and proved lower bounds on their valuations.
An edge may use a known prime divisor of a composite successor even when
the other factors remain unresolved. The verifier checks the source
already belongs to the forced support, distinguishes the 3¹⁹ row from
simple rows, verifies every used prime and divisibility, and checks that
the total demand at the recorded prime exceeds its capacity.

Replay the saved evidence without network access:

```sh
python3 -B experiments/h2_fermat_partial_collisions.py experiments/reports/h2_3e19_fermat_512.json
```

To repeat discovery, save the catalogue HTML and pass it with
`--catalogue FILE --scan 512`. Discovery uses a time budget and may
produce a different subset of certificates on another machine. Missing
indices, indices with no supplied factor and inconclusive partial cascades
remain open. In particular this screen gives no bound on `a` or on its
dyadic phase.
