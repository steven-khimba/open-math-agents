# Exact layer allocations for powers of seven

**Binary transfers \(7^6\), \(7^{12}\) and \(7^{38}\) are impossible.**
None of these exclusions imposes a terminal or fork cap. The
[exact replay](erdos1052-seven-layer-allocations.py) checks the
allocation sieve, the two complementary abundance estimates, and
the arithmetic in the pure-half obstruction.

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
the strict upper bound survive. The prime-index obstruction below
also makes each index \(\ell\ge53\) spend at least six copies of 7.
For \(2\le e\le80\) the only exponents where an allocation survives
and all surviving profiles force prime \(m\) are 6, 12 and 38.

## Splitting the prime layer

For all three exponents the mantissa exceeds \(8/5\). The odd and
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
centre \(1/2\), and all \(e\) units in the other half. This is
impossible by the pure-half obstruction below. At \(e=6\), the
only other split is five units in the half with centre \(1/2\) and
one in the other half, with the latter at scale \(b=4\).

Independently, at \(e=12\) the abundance of the second half would
lie within its envelope about
\(69206436005/68719476736\). This forest omits 3 and receives only
returns to 7. The exact terminal-tail search exhausts its entire
envelope in 1,233 states. This closes the transfer.

## The pure-half obstruction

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

For \(B\ge9\), use the first ten positions modulo 11. Since 2 is
primitive modulo 11, a nonzero coefficient \(2x-2\) makes one
of those vertices divisible by 11, below the size of every vertex.
Hence \(2^B\equiv1\pmod{11}\) and \(10\mid B\). In particular,
write \(x=y^5\). The penultimate vertex is \(x^2-x+1\), now
divisible by \(y^2-y+1\). This follows from
\(y^2-y+1=0\) implying \(y^5=1-y\) and \(y^{10}=-y\).
The divisor is proper for \(y\ge2\), a contradiction.

The [Lean proof](erdos1052-pure-half-chain.lean) checks this chain obstruction
for every \(B\ge2\). It adapts the modular period lemma from
[A214791](https://github.com/lefttosolve2/open-math-agents/pull/119795)
to reduce the power of 2 modulo 11 to its residue within one period.
It also checks the finite residue table and the penultimate factorization.
The cyclotomic argument forcing this chain from a unitary perfect number
is given above as a mathematical proof.

This also gives a general statement for any transfer support. If
\(a=2m\) and \(\ell\mid m\) is prime, the half of the first
prime-index layer with normalized seed factor near 2 must return
whenever \(\ell\ge73\), or whenever \(\ell\ge7\) and simple 5 is
present. For the minus factor the argument above covers \(B\ge9\).
When \(B<9\), the odd \(B>1\) make the terminal composite, and
the possible even cases \(B=2,6,8\) have composite vertices
25, 253 and 511 respectively. For the plus factor, a pure half
has abundance \(2^{\ell+1}/(2^\ell+2^{(\ell+1)/2}+1)\). For
\(\ell\ge73\) it falls in the
[global pure-forest gap below two](erdos1052-terminal-prime-bounds.md#a-strict-abundance-gap-for-pure-forests).
If 5 is simple, the plus factor instead contradicts the total
abundance bound since its own abundance is at least \(256/145\)
for \(\ell\ge7\), and the initial layer contributes at least \(6/5\).

For support \(\{7\}\), the other half of a prime-index layer at
\(\ell\ge53\) must return too. If pure, its abundance nearest above
one is close to \(5/4\), above 1.182. Both halves therefore spend
return. The negative-squarefree budget then forces at least six
copies of 7 in the layer, as used in the replay.

## The single-return half at transfer \(7^6\)

After ruling out a pure half, the split forces one return in the
half with abundance near \(35/32\). The verified cap 1.086 for a
forest omitting 3 and 13 forces simple 13. Its successor spends the
one available copy of 7, so all other rows in that half are pure.
Prime 13 cannot be a seed root since \(\ell\ge53\) is prime and
the order of 2 at 13 is 12. Terminal 31 is impossible because the
factors of 13 and 31 already exceed the abundance upper bound.

The parent of 13 is 103 or at least 1,663. Below 1,663 the unary
options at odd costs are 25, 103 and 415. A fork needs another
simple child at least 31, and the candidates below 67 with residue
1 modulo 3 are 31, 37, 43 and 61. The paths from 37 and 43 would
supply an extra 5 and 3 respectively. The other two give composite
fork parents at cost one, and larger costs exceed 1,663.

If 103 is the parent, terminal 127 would overshoot. Also, 103
cannot be a seed root, since the order of 2 there is odd. Its
parent is at least 823. If the parent of 13 is at least 1,663,
allow terminal 127, but its parent, if present, is at least 3,301.
All further possible terminals are Mersenne primes with odd
exponent at least 13, since \(2^9-1\) and \(2^{11}-1\) are
composite. The path-deficit sum for these terminals is at most
\(\sum_{u\ge13,\ u\text{ odd}}2/2^u=1/3072\).
The [chain abundance bound](erdos1052-direct-fermat-pure-forest.md#exact-abundance-and-leaf-bounds)
then bounds the two cases respectively by
\[
 \frac{112}{103}\frac{824}{822}\frac{3072}{3071},\qquad
 \frac{14}{13}\frac{1664}{1662}\frac{128}{127}
       \frac{3302}{3300}\frac{3072}{3071}.
\]
Both bounds lie below the lower envelope about \(35/32\), closing
the final split at \(7^6\).
