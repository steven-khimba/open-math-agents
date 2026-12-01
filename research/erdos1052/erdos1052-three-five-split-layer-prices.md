# Split-layer prices at powers of three and five

Write \(a=2m\), where \(a=v_2(n)\) and \(m\) is odd. These
restrictions apply pointwise and allow arbitrary forks and terminals.

- At transfer \(T=3^u\), every prime \(\ell\ge53\) of \(m\) uses at
  least six copies of 3 in its prime-index layer. Every divisor
  \(d\mid m\) with \(d/\operatorname{rad}(d)\ge53\) uses at least
  four copies of 3 in its own layer. If there are \(r\) such
  large primes and \(N\) such divisors, then \(u\ge1+6r+4N\).
- At transfer \(T=5^u\), the prime-index layer of every
  \(\ell\ge73\) dividing \(m\) spends at least one copy of 5 in
  each of its two halves. At most one of those halves can have
  abundance at least \(151/100\).

The [exact replay](erdos1052-three-five-split-layer-prices.py)
also gives the following transfer exponents \(u\le80\) for which
these large prime divisors of \(m\) are impossible:

| Transfer | Excluded exponents \(u\) |
| --- | --- |
| \(3^u\) | 1–7, 9, 12, 14, 19, 24, 26, 31, 36, 38, 43, 48, 50, 53, 55, 60, 65, 67, 72, 77, 79 |
| \(5^u\) | 1, 2, 4, 5, 7, 10, 13, 16, 19, 22, 25, 28 |

The entries for \(3^u\) stay valid without the layer test whenever
the seed row 5 already exceeds the whole abundance allowance.
For example, the new test rules out large prime divisors at
\(3^9\), where the initial component alone still fits.
Each noninitial prime-power layer except the index 3 needs at
least one unit of return by the
[pure-layer obstruction](erdos1052-pure-prime-square.md#pure-negative-squarefree-layers-at-k2).
The initial layer already uses one unit, so \(\Omega(m)\le u\).
Consequently the table gives explicit bounds for the whole phase
\(a=2m\), namely \(a\le2\cdot47^u\) at the displayed powers of 3
and \(a\le2\cdot67^u\) at the displayed powers of 5. The latter
uses the residue restriction proved below.

## The first prime-index layer

At \(T=3^u\), the initial factor 5 is simple. Its successor is
\(2\cdot3\), so it contributes abundance \(6/5\) and uses one
copy of 3. No other layer has simple 3 or 5. At \(T=5^u\),
the initial factor 5 is repeated and directly spends one copy
of 5. Thus for either prime, at most \(u-1\) copies remain for
the other layers.

For \(\ell\ne5\), the [Sophie Germain split](erdos1052-pure-prime-square.md#the-split-seed-excludes-all-other-pure-negative-layers-at-k2)
gives two coprime factors of the \(\ell\)-layer. One is
\(S_\ell^\sigma=2^\ell+\sigma2^{(\ell+1)/2}+1\), and the other
is \(S_\ell^{-\sigma}/5\), where the sign is determined by the
location of the initial factor 5. Each half has a disjoint simple
forest. When it spends \(p^h\), its forest abundance is a dyadic
multiple of \(p^h/G\), where \(G\) is its seed factor. Normalizing
the seed factors by \(2^{\ell-1}\), their centres are 2 and \(2/5\),
with a common multiplicative envelope
\([1-2^{-25},(1-2^{-25})^{-1}]\) when \(\ell\ge53\).
When the envelope stays between one and two, the abundance
centres are therefore the dyadic mantissas of \(p^h\) and
\(5p^h\), respectively.

The undivided half cannot be pure, by the
[pure-half obstruction](erdos1052-seven-layer-allocations.md#the-pure-half-obstruction).
It applies with simple 5 present at \(T=3^u\) and at
\(\ell\ge73\) at \(T=5^u\). If the divided half is pure, its
abundance lies in \([1.245,1.252)\). This is below \(4/3\), so 3
cannot be simple there, and the
[pure no-3 gap](erdos1052-pure-prime-square.md#pure-negative-squarefree-layers-at-k2)
excludes it.

For \(p=3\), the undivided half with one or two copies has
abundance near \(3/2\) or \(9/8\). The replay excludes the full
radius-\(2^{-24}\) intervals in 66 and 268 states. Its enumeration
omits 3 and 5, keeps the indicated return budget, and uses the
existing [bounded-return search](erdos1052-one-return-layer-gaps.md#the-quantitative-layer-gap)
with unrestricted terminals and forks. Three copies instead give
a centre of \(27/16\), above the total noninitial abundance
allowance \(5/3\) even after applying the envelope. Thus this
half spends at least four copies. The divided half with one copy
has centre \(15/8\), also above \(5/3\), so it spends at least
two copies.

For \(p=5\), only one half can contain the simple vertex 3.
The [uncapped no-3 gap](erdos1052-four-terminal-three-gap.md#powers-of-five-and-the-position-of-3)
forces the half omitting 3 to have abundance below \(151/100\).

## Nonsquarefree layers for the power-of-three transfer

Let \(b=d/\operatorname{rad}(d)\ge53\) and
\(\alpha_c=2^{(1-c)/2}\). In the split normalization by
\(2^{\varphi(d)}\), the nonzero Möbius terms have \(c=b\) or an
odd multiple \(c\ge3b\). Their terms are powers of
\(1\pm\alpha_c+\alpha_c^2/2\). For \(c\ge b\) the absolute value
of its log is at most \(3\alpha_c/2\), and its log has the sign
of the choice of \(\pm\). Choose the half whose leading signed
log at \(c=b\) is positive. Its term is at least
\(\alpha_b/2\), while the absolute sum of all higher terms is
at most \((3/2)\alpha_b/(2^b-1)\). Thus this half has normalized
factor strictly greater than 1. Both halves have absolute log at
most \(2\alpha_b\le2^{-25}\) and lie in the same multiplicative
envelope as above, now about 1.

The half with normalized factor greater than 1 cannot be pure.
Its pure abundance would be near 2, exceeding the noninitial
allowance \(5/3\). If it spends one, two or three copies of 3,
the same three unit-normalized centre exclusions already proved
for the undivided first half apply. It therefore spends at least
four copies. This counts all such divisors, including those
containing small primes in addition to the repeated prime factors.

## The allocation test

For a single prime-index layer, enumerate the two positive
return exponents \((h_1,h_2)\) with \(h_1+h_2\le u-1\) and the
lower bounds above. For each half, take its centre times
\(1-2^{-25}\) as a lower abundance bound if the envelope remains
in \([1,2)\); otherwise take the bound 1. Reject the pair if the
product of these lower bounds is at least the noninitial abundance
allowance. This allowance is \(5W/6\) for \(p=3\) and \(W\)
for \(p=5\), with \(W=\operatorname{mantissa}(p^u)\).
For \(p=5\), also reject the pair if both lower bounds reach
\(151/100\). The table records the empty cases and the extra
exclusion at \(5^5\) below.

At \((p,u)=(3,8),(3,11),(5,3),(5,5)\), the test instead
forces \((h_1,h_2)=(4,3),(7,3),(1,1),(1,3)\), respectively.
These spend all remaining return, so \(m\) must equal \(\ell\).
Indeed, a higher prime-power layer or another prime-index layer
would have to be pure, and the only possible such layer at
\(k=2\) is the index-3 layer. Its seed 13 forces the chain
\(13\to7\), contributing \(16/13\), which would exceed the
remaining abundance allowance in each of the four cases.

At \(T=5^5\), the forced split puts the two abundances near
\(5/4\) and \(625/512\), both below \(4/3\). Neither half can
contain simple 3. Since \(m=\ell\) and the initial layer is
direct, these halves are the whole simple binary forest. Its
abundance is at least \(\operatorname{mantissa}(5^5)(1-5^{-5})\),
above \(151/100\), contradicting the uncapped no-3 gap.

## The residue of the prime index at powers of five

At \(T=5^u\), any simple seed prime congruent to \(2\bmod3\)
supplies simple 3, so at most one such prime occurs in the entire
binary forest. This extends the local
[sole repeated base argument](erdos1052-terminal-prime-bounds.md#seed-restrictions-for-a-sole-repeated-base)
to arbitrary repeated components outside the binary forest.

For a prime \(\ell\mid m\) other than 5, the two halves of its
layer are entirely simple at the seed. The undivided half has
sign \(-\chi_8(\ell)\) and the divided half has sign
\(\chi_8(\ell)\), where \(\chi_8(\ell)=1\) for residues 1 and 7
and \(-1\) otherwise. Modulo 3, removing the factor 5 reverses the
sign in the divided half. Both half factors have residue 1 for
\(\ell\equiv1,3\bmod8\) and residue 2 for \(\ell\equiv5,7\bmod8\).
The latter residues would require one seed prime congruent to
2 modulo 3 in each half, which is impossible. In the two surviving
residues neither half contains a seed prime congruent to 2 modulo
3, since one would change the product residue. If 3 is present
in one of these halves, it lies at least two edges below a seed
root. In particular this holds in the forced split at \(T=5^3\),
where the half with abundance near \(25/16\) must contain it.

## The small prime indices at powers of five

For all twelve displayed powers of 5, the \(a=2m\) phase
reduces to four exact seed indices. The only
candidates below 73 from the residue restriction are
\(3,5,11,17,19,41,43,59,67\). The indices \(17,41,43,59,67\)
are excluded by the respective seed prime divisors \(137,10169,
173,1181,15152453\), all \(2\bmod3\). The seed divisor 525313
at index 19 forces the child 262657, which supplies both 11 and
11939. Those two rows would each supply simple 3.

The remaining indices 3, 5 and 11 force seed primes 13, 41 and
2113, respectively. All three of those seed primes supply simple
7, so no two of the indices can divide \(m\). Their squares are
excluded as follows:

- At 9, the forced simple rows \(13,7,109,11,3\) already give
  abundance above \(25/16\), the largest mantissa in the displayed
  list. Here 13 and 109 are seed primes, and \(109\to11\to3\).
- The seed at 25 has exactly three factors of 5. Removing them
  leaves a product congruent to \(1\bmod3\) and divisible by 41.
  As \(41\equiv2\bmod3\), a second distinct simple prime must be
  \(2\bmod3\), duplicating the supply of 3.
- At 121, the simple seed prime 3389 supplies 3 and 113. The
  successor of 113 would supply 3 again.

Thus \(m\in\{1,3,5,11\}\). The replay verifies their complete
simple forests by exact factorizations of every successor, giving
transfer exponents \(1,1,2,4\), respectively. In particular,
**the whole phase \(a=2m\) is impossible at
\(u=5,7,10,13,16,19,22,25,28\)**. Within this phase the displayed
powers \(u=1,2,4\) leave only \(a\in\{2,6\},a=10,a=22\),
respectively, as far as the binary transfer is concerned.

## The small prime indices at powers of three

For all 27 displayed powers of 3, the only possible seed indices
are \(m=1,3\). The index 5 would put another copy of the simple
prime 5 in the seed, since \(25\mid4^5+1\). Each remaining
prime index below 53 forces a path to the same simple 5, which
is already supplied by the initial seed:

| Index dividing \(m\) | Path from a seed prime |
| ---: | --- |
| 7 | \(29\to5\) |
| 11 | \(397\to199\to5\) |
| 13 | \(157\to79\to5\) |
| 17 | \(26317\to13159\to5\) |
| 19 | \(229\to5\) |
| 23 | \(277\to139\to5\) |
| 29 | \(107367629\to5\) |
| 31 | \(5581\to2791\to349\to5\) |
| 37 | \(149\to5\) |
| 41 | \(10169\to5\) |
| 43 | \(173\to29\to5\) |
| 47 | \(3761\to19\to5\) |
| 9 | \(37\to19\to5\) |

The last row excludes every higher power of 3 from \(m\).
The replay verifies every prime and divisibility in the table.
At \(m=1,3\), only the simple seed prime 5 returns any 3.
The latter index adds the pure chain \(13\to7\). Thus the
**whole phase \(a=2m\) is excluded at every displayed power
\(3^u\) with \(u>1\)**. Within this phase \(u=1\) leaves only
\(a\in\{2,6\}\) at the level of binary transfer.
