# A second explicit saturated a55 child is impossible

The primitive-layer method transfers to one further explicit branch of the
saved `a=55` frontier.  It excludes the child obtained by accepting

```text
q = 31821683207738780445140143019160707736408722977920688323798563
```

from saved continuation index 1, state `05e48bee...`, cursor `d19d8d23...`.
This is a future direct-cursor row 94 odd steps after the saved cursor position.
The result removes that one candidate's complete child subtree.  It does **not**
remove the parent continuation, the 94 preceding odd rows, any other saved work
item, all of `a=55`, or Erdos 1052.

## Exact child construction

PARI/GP certifies `q` and every displayed factor below as prime, and the replay
checks the exact product

```text
q + 1 = 2^2 * 3 * 233 * 19427222261
        * 585834942663888452058903674175094893476106446719.
```

The generic adapter therefore accepts `q` as a cost-two prime row.  Reducing
the exact child residual and deriving its denominator factors solely from the
pinned parent support and the factorisation of `q+1` gives exactly 18 required
future bases.  The child has dyadic budget 18 and row limit 18, so it is
saturated.  Its state ID is
`b21eab293d2e73f474f69ef628d5ea0fa5bb10259b0971cad7058fc81c576953`.

The prepared immutable cursor has digest
`53b57794f07e72aec7c3d3852e95a951bafa5396633bd957f8eadd95779c7414`.
It is in required phase with no optional row slot.  A complete 21-transition
scan returns only these two candidate rows:

```text
3^252    dyadic cost 1
227^51   dyadic cost 2
```

The adapter rejects `227^51` first because the exact gcd of its successor with
the forbidden old-base product is `133`.  Independently, when all 18 required
physical bases fill an 18-unit budget, its dyadic cost of two cannot fit.

## Six missing layers for the sole cost-one row

For `3^252`, the replay enumerates every cyclotomic layer of `3^252+1` and
tests exact multiplicative orders against every old used base and all 18 fixed
future support bases.  Six layers have no such recipient:

```text
4, 12, 28, 36, 84, 252.
```

The only numerator base outside those fixed sets is `q`.  One prime has a
single multiplicative order modulo 3, so it cannot receive six distinct
missing exact-order layers.  More explicitly, Zsigmondy's theorem supplies a
primitive divisor of `3^(2d)-1` for every displayed `d`: the relevant indices
are at least 8, so neither the index-two power-of-two exception nor the
`2^6-1` exception applies.  Those divisors have the six distinct exact orders
`8, 24, 56, 72, 168, 504`.  The replay additionally checks both that the
child's odd numerator support is contained in the old bases together with
`q`, and that `q` has none of those six orders.  Thus `3^252` cannot be the
least future row.
With both cursor candidates excluded and no later cursor phase available, the
entire explicit child subtree is impossible.

## Relation to the other seven continuations

The saved head contains eight candidate continuations.  The already excluded
index-zero continuation is exceptional: it is in terminal `smooth1` phase with
one spare budget and row slot.  The other seven are in direct phase with,
respectively, 5, 10, 16, 19, 21, 23 and 26 spare slots.  The original rigidity
argument therefore does not close any of those parent items wholesale.

A bounded complete first-level census of the smallest remaining parent
(index 7) checks all 655 odd direct rows.  It finds 118 accepted prime-power
children; seven close immediately, but 111 prepare further direct
continuations with budgets 24 through 30 and only four through six required
bases.  That parent is not a near-saturated target and generic deeper
factorisation is not recommended.

The closest remaining parent, index 1, is structurally better.  The explicit
`q` above raises its denominator support from 15 to 18 while consuming two
budget units, producing the saturated child just excluded.  A useful next
step is a bounded arithmetic sieve for other index-one rows which produce
saturated children; unsaturated children still require a different argument.

## Replays

[`erdos1052-a55-next-saturated-child-exclusion-replay.py`](erdos1052-a55-next-saturated-child-exclusion-replay.py)
hash-pins the saved-head audit and primitive-order helper, reconstructs the
branch and explicit child without writing a cache, GP-certifies all primes,
exhausts the child cursor, and verifies the cost and missing-layer
contradictions.  Its SHA-256 is
`3e3f06c28ed2c7a33ff8a2d3b38c2ee2b00a782a5e3c0043fadade2ea4ca0856`.

[`erdos1052-a55-other-continuations-rigidity-census-replay.py`](erdos1052-a55-other-continuations-rigidity-census-replay.py)
pins the exact geometry of all eight continuations and performs the complete
index-seven first-level census using only factor inputs of at most 81 bits.
Its SHA-256 is
`4d432216b00caa6bd47c5318afe054da7c689940e1caf2ea48e1c859567b5d56`.

Recorded commands and outputs:

```bash
python3 research/erdos1052/erdos1052-a55-next-saturated-child-exclusion-replay.py
# a55 next saturated child exclusion: PASS
# (21 cursor transitions, 2 candidate rows; gcd/cost 2 and 6 missing layers)

python3 research/erdos1052/erdos1052-a55-other-continuations-rigidity-census-replay.py
# a55 other-continuations rigidity census: PASS
# (seven direct continuations have 5,10,16,19,21,23,26 spare slots;
# index 7: 655 rows -> 118 children -> 111 prepared descendants,
# max factor input 81 bits)
```

Both replays snapshot the full pinned branch bundle and source pins before and
after their calculations and verify byte-identical hashes.  Neither writes the
saved branch, event log, cursor, or classification cache.
