# Two large destinations from the row on 5 in the (13, 29) residual

In a proper source before or after the possible \(641^2\) singleton, let \(k\)
be the source size and \(w\) the residual width. Put
\(B=2^{w-k}\cdot3\cdot7\cdot11^2\cdot13\cdot29\).
If \(e\ge32\) and \(5^e+1\) has at least two distinct prime factors
greater than \(B\), this source is impossible.

The earlier [source reduction](erdos1052-residual-641-square-thirteen-twentynine.py)
gives \(k\in\{5,6,7\}\) before the singleton and \(k\in\{5,6\}\) after it.
In both stages, the source contains 5, 61 and the central input base, which
is 641 before the singleton and 205441 after it. Let \(I\) be the product
of their three incoming supplies, with multiplicities. Write \(O\) for the
odd product that leaves the source. Its abundance is \(2^kO/I\), so
\(I<2^kO\). The abundance of the complement exceeds one. Applying the
whole residual ledger to the complement gives \(O<B\). Any prime
recipient above \(B\) must therefore have its own row in the source.
None of the seeded or frozen prime bases exceeds \(B\).

For each \(O\), bound the contribution from those two rows and the row
on 5 between 1 and \(A(5^{32})A((B+1)^2)^2\), where \(A(x)=(x+1)/x\).
Keep the row on 61 exact for exponents two through eight and use the
upper bound \(A(61^9)\) for larger exponents. Before the singleton the
641 exponent is four or at least five. If \(e\) is odd, the row on 5
already uses the only outgoing copy of 3, so the 641 exponent is even.
After the singleton the central exponent is two or at least three.
For \(e\equiv2\pmod4\) the row on 5 supplies the outgoing copy of 13.

The resulting rational intervals leave no zero-row or one-row
completion at widths five and six. At width seven, sort the remaining
two row values as \(x<y\). If their required product is at least \(H>1\),
the bound \(H\le A(x)A(y)\) gives \(x+1\le2H/(H-1)\) by Bernoulli.
After selecting \(x\), solve the interval for \(A(y)\) exactly. Factor
the two successors for each pair. A recipient at most \(B\) can be
covered only by the seeded rows, one of the selected rows, or the
exact outgoing multiplicity. Any recipient above \(B\) that still
needs a row must be one of the two reserved recipients of \(5^e+1\).
For each such prime \(p\), the order of 5 modulo \(p\) must be even.
Its half-order must have the same dyadic phase as \(e\) and must divide
\(e\). The least common multiple of these half-orders must therefore
be at most 1,003 by the [seven-row exponent bound](erdos1052-fermat-five-layer-budget.md#finite-exponent-bounds). The three phase searches check 30, 19 and 1,865 ordinary pairs, respectively. Every pair fails a recipient or order check.

The [portable verifier](erdos1052-fermat-five-two-large.py) checks these
intervals and successors. It uses only Python's standard library.

## Exponents excluded by the Cunningham table

The [optional verifier](erdos1052-fermat-five-cunningham-small-odd.py)
takes a local copy of the Cunningham base 5 plus table. It reconstructs
the layer products, checks the exact divisibility of each witness,
and calls PARI/GP `isprime` to certify the 512 distinct witness primes.
The counts include exponents with no odd prime divisor at least 257,
subject to the earlier [exponent bounds and layer budgets](erdos1052-fermat-five-layer-budget.md).
Each row is a separate size and stage, so the counts overlap.

| Central input base | Proper source size | Exponents excluded | Exponents remaining after this test |
| ---: | ---: | ---: | ---: |
| 641 | 5 | 145 | 55 |
| 641 | 6 | 311 | 58 |
| 641 | 7 | 555 | 121 |
| 205441 | 5 | 137 | 53 |
| 205441 | 6 | 298 | 54 |

Run the two verifiers from the repository root.

```sh
python3 research/erdos1052/erdos1052-fermat-five-two-large.py
python3 research/erdos1052/erdos1052-fermat-five-cunningham-small-odd.py /path/to/pmain1126a.txt
```

[Cunningham main table](https://homes.cerias.purdue.edu/~ssw/cun/pmain1126a.txt),
[PARI/GP primality documentation](https://pari.math.u-bordeaux.fr/dochtml/html-stable/Arithmetic_functions.html#isprime)
