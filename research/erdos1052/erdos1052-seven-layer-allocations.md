# Exact layer allocations for powers of seven

**Binary transfer \(7^{12}\) is impossible.** For transfer \(7^{38}\),
the binary exponent must be \(a=2m\) with \(m\) prime and
\(m>10^{524}\). Neither statement imposes a terminal or fork cap.
The [exact replay](erdos1052-seven-layer-allocations.py) checks
the allocation sieve and the final abundance gap for \(7^{12}\).

## Keeping the dyadic scale in the allocation

Write \(a=2m\) with \(m\) odd and \(T=7^e\). The 5-to-3 seed
component accounts for abundance \(8/5\), so the remaining product
is strictly below both \((5/8)W\) and the
[verified cap](erdos1052-seven-layer-budget.md#prices-of-the-individual-layers)
1.182. If a noninitial layer returns \(7^h\), write its abundance as
\(7^h2^{-b}e^{-g_d}\) with integer \(b\). The values of \(h\) sum to
\(e\). The noninitial normalization factors multiply to
\((1+4^{-m})/(5/4)\), so the values of \(b\) sum to
\(1+\lfloor\log_2(7^e)\rfloor\).

The [seed sieve](erdos1052-seed-normalized-gaps.md#the-middle-mantissas-at-dyadic-part-two)
allows prime factors of \(m\) only at 3 and above 47, with at
most one factor 3. Thus every other prime factor is at least 53.
The Möbius terms in \(g_d\) with index lower than 53 are only
those at 1 and 3. For squarefree layers, keeping those terms gives
the following exact centres for \(e^{-g_d}\).

| Squarefree layer | \(3\nmid d\) | \(3\mid d\) |
| --- | ---: | ---: |
| Even number of primes | \(4/5\) | \(13/16\) |
| Odd number of primes | \(5/4\) | \(16/13\) |

For nonsquarefree layers the centre is 1, since the nonzero Möbius
indices are at least 53. In all cases the omitted log is bounded
by \(\epsilon=\sum_{j\ge53,\ j\text{ odd}}4^{-j}=1/(15\,4^{51})\).
Multiply each centre by the envelope \([1-\epsilon,1/(1-\epsilon)]\).
The layer at 3, when present, is exactly simple 13 of abundance
\(14/13\). It spends one unit and has \(b=3\). Also, among negative
squarefree layers with \(3\nmid d\), the
[cheap-layer restriction](erdos1052-seven-layer-budget.md#combining-the-budgets)
allows a one-unit return at most once if \(3\nmid m\), and never
if the layer at 3 is present.

The replay enumerates multiplicity profiles of \(m\) within the
previous budget. For each profile it counts the five layer types,
then enumerates the possible \((h,b)\) with their rational lower
abundance bounds. At each partial state it keeps the least product
of bounds for the given sums and count of cheap negative layers.
This is safe since future layers depend only on those state values.
Only allocations with the exact two final sums and product below
the strict upper bound survive. For \(2\le e\le80\) the only exponents
where an allocation survives and all surviving profiles force prime
\(m\) are 12 and 38.

## Splitting the prime layer

For these two exponents the mantissa exceeds \(8/5\). The odd and
high even phases are already excluded by the seed-normalized gap,
and the intermediate dyadic parts are impossible. Thus \(a=2m\);
the allocation forces prime \(m=\ell\ge53\), since the only
noninitial layer at \(m=3\) spends exactly one unit.

The prime layer splits using the
[Sophie Germain factors](erdos1052-pure-prime-square.md#the-split-seed-excludes-all-other-pure-negative-layers-at-k2).
Their normalized seed factors are near 2 and \(2/5\), so the two
abundance corrections have centres \(1/2\) and \(5/2\). Each centre
has multiplicative envelope \([1-2^{-24},1/(1-2^{-24})]\) since
\(\ell\ge53\). The two halves have disjoint simple forests, so the
same abundance and scale constraints apply. At both \(e=12\) and
\(e=38\) the only allocation has zero return in the half with
centre \(1/2\), and all \(e\) units in the other half. The latter
has scale \(b=2+\lfloor\log_2(7^e)\rfloor\).

At \(e=12\), the normalized abundance of the second half must
therefore lie within that envelope about
\(69206436005/68719476736\). This forest omits 3 and receives only
returns to 7. The exact terminal-tail search exhausts its entire
envelope in 1,233 states. This closes the transfer.

## The pure half at transfer \(7^{38}\)

Put \(B=(\ell-1)/2\) and \(x=2^B\). The pure half has total dyadic
cost \(\ell\), so its seed factor must be \(2x^2-2x+1\). The
other sign would give abundance below one. Its abundance is
\(2x^2/(2x^2-2x+1)\), and every simple vertex exceeds \(x-1\).
Every terminal therefore has cost at least \(B+1\). The total
cost \(2B+1\) leaves room for just one terminal, hence a single
unary chain.

For a pure unary chain the root equals a power of two minus a
sum of powers of two at distinct reverse costs. Here the difference
between \(2^{2B+1}\) and the root is \(2^{B+1}-1\), so those costs
are exactly \(0,1,\ldots,B\). The chain is forced to contain the
primes \((2x-2)2^i+1\) for every \(0\le i\le B\).

If 2 is primitive modulo a prime \(q\le B+2\) smaller than the
terminal, then \(q-1\) divides \(B\). Otherwise the nonzero coefficient
\(2x-2\) modulo \(q\) would give a multiple of \(q\) somewhere in
the first \(q-1\) chain positions. Starting at \(B\ge26\), the
replay first uses such primes through 28, forcing \(B\ge180\).
Using those through 182 gives \(B\ge1664044143054192900\).
Using those through 10,000 then gives \(B>10^{524}\). The theorem
allows larger \(m\) and leaves the transfer \(7^{38}\) open.
