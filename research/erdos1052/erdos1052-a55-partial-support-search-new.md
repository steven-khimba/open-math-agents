# Resuming the exponent-55 search with partial denominator support

The exact fixed-exponent enumerator previously sent every large reduced
denominator to complete factorisation before it could compare the number of
required bases with the remaining dyadic budget.  The scoped wrapper compiles
an in-memory copy of the pinned enumerator with a support-prune callback
immediately before complete denominator factorisation.  The checked-in
[`erdos1052-fixed-exponent-abundance.py`](erdos1052-fixed-exponent-abundance.py)
remains byte-for-byte unchanged, preserving its earlier certificate hash.

The scoped wrapper
[`erdos1052-a55-partial-support-search.py`](erdos1052-a55-partial-support-search.py)
partitions a denominator into pairwise-coprime nontrivial blocks.  It probes
with primes below 65537 and with the successors of all accepted physical rows.
For a block `D` and probe `h`, it repeatedly removes `gcd(D,h)` until the
remainder is coprime to `h`; this extracts the full prime-power support shared
with the probe.  The resulting blocks remain pairwise coprime and recompose to
the exact denominator.

Every block contains at least one distinct prime.  The existing denominator
overlap guard has already ensured that these primes are not accepted physical
bases.  Therefore a block count greater than the remaining dyadic budget is a
sound branch exclusion: every required future base needs a distinct physical
row, and every odd row costs at least one dyadic unit.  The prune neither
assumes a block prime nor uses an incomplete factorisation as a complete one.

The wrapper now replaces the original materialised divisor list with a
re-iterable lazy sequence in its own process.  The sequence preserves the
exact eager order and can be iterated twice by `candidate_rows`, while avoiding
the full list allocation.  The self-test compares eager and lazy divisor
sequences directly, then reproduces the solutions and visited-state counts for
every completely enumerated exponent `1` through `15`, and `17`, `19`, and
`21`. It also identifies at least nineteen blocks at the certified simple-5
checkpoint. In the first bounded continuation of the `a=55` simple-5 search,
it pruned that exact checkpoint (`19>18`) and one later sibling (`22>18`)
before complete denominator factorisation.  The later pruned denominator was

```text
9149119519700680016157510047977436005996748916019244647236196878439112655478449762927336808949012516784044609518535332920675497319739889313723631925266968819923791748308449648333849315443019759291575149945057521568925420560507256652807494010972749448123061297
```

The run then terminated with exit status 137 and produced no final search
result.  The wrapper contains no signal or kill path.  The macOS unified log
identifies the cause exactly:

```text
2026-12-06 01:45:59.522 kernel memorystatus: killing largest compressed process Python [55036] 10900 MB
```

No complete raw stdout file was configured; only the tool-captured output
chunks survive.  No search process remains live, and the run is not evidence
that the whole phase is exhausted.  Inspection points to the original
`small_divisors` routine as the likely large allocation: it materialises all
admissible divisors in a Python list once a denominator survives the new
prune.  This diagnosis is an inference from the code and memory event, not a
measured allocation profile.

The lazy replacement addresses that allocation path and has passed the small
exhaustive comparisons above. The wrapper now applies a 2048 MiB soft
address-space limit to its Python process before any non-self-test search. The
PARI child is created with its separate 256 MiB stack limit; because it is
spawned while the scoped module loads, the later Python address-space limit is
not claimed to govern the child.

A short bounded rerun would not create durable search progress. The recursive
stack, complete-factor cache and prime-power-classification cache are all
in-memory, and the original enumerator serialises no pending frontier. After
the first eighteen accepted rows of the recorded prefix, its next-row interval
already runs from

```text
31821683207738780445140143019160707736408722977920688323797587
```

to

```text
188659191862474145010912523424450700625199597033011365408002561
```

so naïvely sharding that integer interval is not a credible checkpoint design.
A resumable continuation needs an explicit queue of immutable states
`(residual, budget, previous row, used bases, accepted rows)`, a durable record
of completed states, and persistent certified factor/classification caches.
Those changes would alter the traversal architecture and need their own
completeness audit. They are not implemented here, and no second long run has
been started.
