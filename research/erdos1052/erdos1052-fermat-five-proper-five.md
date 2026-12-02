# Five- and six-row proper sources in the (13, 29) residual

The [source reduction](erdos1052-residual-641-square-thirteen-twentynine.py)
fixes the rows on 13, 29, 3, 7 and 11. The source under consideration
contains the central base $p$, 5 and 61. The stage before a possible
$641^2$ singleton has $p=641$. The stage after it has $p=205441$.
The other two rows have repeated prime bases. This note applies to that
residual, with its previously established row and exponent constraints.

## Exact source replay

Let $I$ be the product of frozen supplies entering the source. It is
$641^2\cdot5^4\cdot61$ or $205441\cdot5^4\cdot61$, respectively. Let
$O$ be the odd product sent outside the source. The abundance of the
five source rows is $2^5O/I$, since each odd row successor contributes
exactly one power of 2. This abundance lies strictly above 1 and at most
the entire residual abundance. The outgoing multiplicities at frozen
bases are bounded by their unused capacities. No seeded base can divide
$O$. These conditions give a finite interval and congruence filters for
$O$.

For each candidate output, the replay uses the [ordered source search](erdos1052-residual-641-square-thirteen-source.py).
It checks the abundance exactly, follows the odd successor factors and
tracks both incoming and outgoing multiplicities. Only rows of value
$1\bmod4$ are permitted. It applies the earlier [641 return floors](erdos1052-fermat-641-return-floors.py)
before the singleton. After it, some other row must return to 205441 to
bring its supplied exponent above one, so the first return has value at
least $2\cdot205441-1$. There is no upper cutoff on the exponent of 5
in this replay. The ordered abundance bound supplies every next-row
ceiling used by the search.

The completed exact replays exclude five- and six-row sources in both stages.
The same search at width six changes the abundance identity to
$2^6O/I$ and allows three ordinary rows.

| Stage | Source width | Outputs checked | States | Largest next-row limit |
| --- | ---: | ---: | ---: | ---: |
| Before the singleton | 5 | 321,652 | 1,639,281 | 301,900,933,547 |
| Before the singleton | 6 | 160,828 | 1,669,175 | 66,438,849,138,491 |
| After the singleton | 5 | 160,623 | 817,957 | 174,715,975,771 |
| After the singleton | 6 | 80,313 | 830,026 | 393,338,177,554 |

A proper source after the singleton could only have width five or six.
Thus this stage requires the full thirteen-row source. Before the
singleton, a proper source must have seven rows.

## Independent exclusions from one large recipient

Put $B=2^{w-5}\cdot3\cdot7\cdot11^2\cdot13\cdot29$, where $w$ is the
residual width in the chosen stage. A prime $q>B$ dividing $5^e+1$
must be one of the two ordinary bases, since $O<B$. Its row has value
at least $q^2$. The other ordinary row is also bounded below when
one of the following tests applies.

- If $q\equiv1\pmod5$, or $q\equiv4\pmod5$ and $q\equiv3\pmod4$,
  it cannot supply 5. The seeded rows $p$ and 61 cannot supply 5
  either. The other ordinary row must supply the entire deficit $e-4$,
  so its value is at least $2\cdot5^{e-4}-1$.
- If $q^2\nmid 5^e+1$, the row on 5 supplies exactly one copy of $q$.
  No frozen row supplies it. Test all exponents through the finite
  [ordered exponent horizon](erdos1052-fermat-five-layer-budget.md#finite-exponent-bounds)
  for $p$ and 61. If neither seeded row can send to $q$, the other
  ordinary row must supply at least one copy. Its value is at least
  $2q-1$.

Apply both lower bounds when available. Bound the ordinary row
abundances above using these floors, keep $A(5^e)$ exact, and use the
same 641 or 205441 and 61 abundance intervals as in the
[two-large-recipient replay](erdos1052-fermat-five-two-large.md).
Intersect the resulting $O$ intervals with the outgoing capacity
checks and the mandatory exterior factors of $5^e+1$. An empty
intersection excludes that exponent in the five-row source.

The [Cunningham replay](erdos1052-fermat-five-cunningham-small-odd.py)
previously excluded 145 exponents before the singleton and 137 after it
from 200 and 190 candidates respectively. The one-recipient test excludes
43 further exponents before and 41 after, leaving 12 in each stage by
these table tests alone. Nine of the new exclusions in both stages
have $e<32$, outside the earlier two-large test. The combined
comparison certifies 271 distinct prime witnesses with PARI/GP. The
table is used to find witnesses. The replay verifies the divisibility
and the primality used by each exclusion.

## Reproduce

Run from the repository root with Python assertions enabled.

```sh
python3 research/erdos1052/erdos1052-fermat-five-proper-five.py --seed 205441
python3 research/erdos1052/erdos1052-fermat-five-proper-five.py --seed 641
python3 research/erdos1052/erdos1052-fermat-five-proper-five.py --seed 205441 --width 6
python3 research/erdos1052/erdos1052-fermat-five-proper-five.py --seed 641 --width 6
python3 research/erdos1052/erdos1052-fermat-five-proper-five.py --table /path/to/pmain1126a.txt
```

The exact replays use Python's standard library. The table comparison
also requires a local copy of the
[Cunningham main table](https://homes.cerias.purdue.edu/~ssw/cun/pmain1126a.txt)
and `gp` for primality certification. The seven-row case before
the singleton and both full-source cases remain open here.
