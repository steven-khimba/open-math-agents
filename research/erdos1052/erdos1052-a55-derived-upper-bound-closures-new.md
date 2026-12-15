# Exact abundance bounds close twelve complete a55 frontier items

The certified derived `a=55` frontier has 189 ordered work items: seven
`candidate_continuation` items and 182 complete stable `state` items.  Twelve
of those stable states cannot be completed, because the exact rational upper
bound for the abundance of every possible remaining row is strictly smaller
than the state's residual abundance.

These are closures of twelve complete saved frontier items, not merely local
children found below one continuation.  They are disjoint from the four
previous certified removals.  Logically applying both sets of certificates
would reduce the bounded frontier from 193 to 177 items.  No production branch,
saved work list or derived snapshot has been rewritten.

## The obstruction

For a stable state let

\[
 R=A/D>1
\]

be its reduced residual abundance and let `B` be its remaining dyadic budget.
Every prime in `D` must occur as a future physical base, at least to the
denominator exponent.  The fixed case minima supply any additional mandatory
base/exponent conditions.  Since future rows are strictly increasing odd
prime powers, every future row is at least

\[
 L=\max\left(p_{\rm previous}+2,
 \left\lfloor {A-1\over A-D}\right\rfloor\right),
\]

rounded up to the next odd integer.

The pinned `upper_bound` routine computes, using `Fraction` arithmetic, a
relaxation `U(L)` for the product of all remaining row abundances.  It:

* enumerates every admissible dyadic-cost option for each mandatory base;
* allocates the remaining budget to optional rows chosen with maximal possible
  abundance, while retaining the small saturated-base, parity, unavailable-base
  and forbidden-successor restrictions; and
* when a previous unpaid base needs a future supplier, takes the minimum of the
  unrestricted relaxation and the relaxation reserving such a supplier.

The relaxation allows collisions and other choices which a real completion
may not realise, so it can only increase the possible abundance.  Consequently

\[
 U(L)<R
\]

is a sufficient obstruction: even the relaxed remaining rows cannot supply
the required residual abundance.

## The twelve exact states

The derived indices below refer to the immutable ordered 189-item artefact.

| derived index | state ID prefix | existing rows | budget | least future row |
| ---: | --- | ---: | ---: | ---: |
| 60 | `4dc98abf2b8a` | 11 | 29 | 633 |
| 62 | `e69b1fe508dd` | 11 | 29 | 649 |
| 63 | `645af20b107a` | 11 | 31 | 655 |
| 92 | `f9fcf11bba78` | 10 | 31 | 333 |
| 113 | `75498c66b02a` | 9 | 35 | 245 |
| 129 | `b27ec1223606` | 8 | 38 | 175 |
| 141 | `df64309053b5` | 7 | 39 | 123 |
| 142 | `315bab9e7aac` | 7 | 33 | 129 |
| 160 | `8ae7eb4d1c35` | 5 | 45 | 73 |
| 168 | `fe3395927290` | 4 | 48 | 61 |
| 170 | `c4a0ae958ac6` | 4 | 48 | 69 |
| 187 | `fefa3d9fd63f` | 1 | 53 | 21 |

For each row the replay records the full state ID, exact fractions `R`, `U(L)`
and `R-U(L)`, and verifies that the last numerator is positive.  The canonical
SHA-256 of that ordered twelve-record certificate is

```text
378b39f3b9327728bc253dc9228d40f8461677edb25ad3cb0d61c3f93deba028
```

It also runs the pinned state-preparation path independently and obtains exactly
`{"kind":"closed","reason":"upper_bound"}` for the same twelve states and
no others.  The exact-fraction reconstruction and the engine result must agree
state by state.

## Coverage and replay

[`erdos1052-a55-derived-upper-bound-closures-replay.py`](erdos1052-a55-derived-upper-bound-closures-replay.py)
hash-pins the immutable derived artefact, saved-head replay and generic
abundance implementation.  It replays the original 193-item source, removes
the exact four previously certified source positions, and requires byte-for-byte
equality with the embedded ordered 189 items.  This establishes the seven/182
kind split and prevents an index-only claim against a different frontier.

Every physical row base is reconstructed arithmetically.  Every residual
denominator factorisation is exact; uncached inputs are limited to 80 bits.
Every factor prime and row base is then certified in one bounded PARI/GP
`isprime` batch.  The twelve exact inequalities use integer and `Fraction`
arithmetic only.  The replay refuses optimised Python, limits factor inputs,
and snapshots the complete source branch bundle plus every pinned input before
and after execution.

Recorded command:

```bash
python3 research/erdos1052/erdos1052-a55-derived-upper-bound-closures-replay.py
```

The successful run reported twelve exact closures and a logical remainder of
177.  It did not modify the source branch, factor cache, certified 189-item
artefact or any work list.

This is a finite `a=55` frontier reduction.  It does **not** close the other 177
logical items, all of `a=55`, the unrestricted binary exponent, or Erdős 1052.
