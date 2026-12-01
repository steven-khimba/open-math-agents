# Odd factors in the exponent on 5 for the pair (13, 29)

Write the exponent on 5 as \(e=2^s m\), with \(m\) odd. The surviving pair has \(e\ge7\), requires \(11^2\), and has a unique source containing 5, 61 and the central prime. The central prime is 641, or 205441 after removing a possible \(641^2\) singleton. The [pair verifier](erdos1052-residual-641-square-thirteen-twentynine.py) establishes these prerequisites.

## An odd prime divisor requires a large recipient

Let \(r\ge257\) be an odd prime dividing \(m\), and set \(X=5^{2^s}\). The odd integer \((X^r+1)/(X+1)\) divides \((5^e+1)/2\). Every prime divisor \(q\) of this block other than \(r\) has \(X\) of order \(2r\) modulo \(q\). In fact if \(X\equiv-1\pmod q\), the block is \(r\bmod q\). Otherwise the order divides \(2r\), but divides neither \(r\) nor 2. Thus \(q\ge2r+1\). The possible factor \(r\) occurs at most once. If \(-X\equiv1\pmod r\), expanding \(\sum_{j=0}^{r-1}(-X)^j\) gives \(r\bmod r^2\). If \(-X\not\equiv1\pmod r\), Fermat's congruence gives a block congruent to 1 modulo \(r\).

After removing that possible factor, the block is greater than \(5^{r-1}/(2r)\). This grows with \(r\), and at 257 it is greater than \((10^{16})^{11}\). No fixed base can receive a factor \(q\ge515\). Neither 61, 641 nor 205441 can be such a factor, since none of 60, 640 or 205440 has a prime divisor at least 257. At most eleven rows can therefore receive factors of the block. At least one recipient has row value at least \(10^{16}\). Below the possible singleton there are at most ten recipients, so the same bound holds.

If \(r^2\mid m\), apply the same argument to \(X^r\). Its block belongs to primes where \(X\) has order \(2r^2\), after again removing at most one factor of \(r\). These primes are disjoint from the order-\(2r\) primes. This forces two distinct recipient rows each of value at least \(10^{16}\).

If the source is proper, its size is five through seven before the singleton, or five through six after it. Its outgoing product is less than \(5\cdot10^8\): for source size \(k\ge5\), the bound before the singleton is \(2^{14-k}\cdot3\cdot7\cdot11^2\cdot13\cdot29\), and it is smaller after the singleton. Dividing the block by the source outgoing product leaves a product handled by at most four internal recipients, or at most three after the singleton. Some internal recipient therefore has row value at least \(10^{41}\), or at least \(10^{55}\) after the singleton. Independently, 5 also needs at least 253 additional incoming factors of 5. The central prime and 61 are both 1 modulo 5 and cannot supply any. In a proper source at least one internal donor therefore supplies at least 64 powers of 5, or at least 85 after the singleton. These two large rows may coincide.

For \(r\ge250,000,000\), no prime of order divisible by \(r\) can occur in the outgoing product of a proper source. Write \(m=r^u v\) with \(r\nmid v\). Each of the \(u\tau(v)\) divisors of \(m\) that are multiples of \(r\) has a distinct primitive recipient, by the [layer argument](erdos1052-fermat-exponent-layer-budget.md). These recipients must all be internal. They cannot fill all four ordinary internal slots, or all three after the singleton. Otherwise every ordinary row is at least \((500000001)^2\). Apart from the abundance of the row on 61, the source abundance then differs from 1 by at most the product of the caps for those rows, the central row and \(5^{32}\). With that product, the exact dyadic output interval has no integer for exponent two through eight on 61. The cap for exponent at least nine also has no output above 1. Thus \(u\tau(v)\le3\) for a proper source before a singleton, or \(u\tau(v)\le2\) after one.

## Odd divisor counts for every phase

Each divisor \(d\mid m\) needs a distinct recipient with order \(2^{s+1}d\). The baseline successor at \(d=1\) may use several recipients, all distinct from those for \(d>1\). The same [layer argument](erdos1052-fermat-exponent-layer-budget.md) gives the count as in the other Fermat branches.

An odd exponent divisible by three would overfill 3, since \(5^3+1\) is divisible by 9. Thus 7 and 61 cannot receive from 5 in an odd phase. The possible fixed recipients are 3 and 29 for odd exponents, only 13 at valuation one, and none thereafter. The central prime can receive at valuation five for 641, or at valuation two for 205441. The remaining ordinary recipient slots number eleven or ten, respectively. If 641 was already removed as a singleton, valuation five on 5 is impossible because the successor at \(5^{32}\) necessarily sends to the saturated base 641.

| \(s\) | Before removing a singleton | After removing a singleton |
| ---: | ---: | ---: |
| 0 | 13 | 12 |
| 1 | 12 | 11 |
| 2 | 11 | 11 |
| 3 | 10 | 9 |
| 4 | 10 | 9 |
| 5 | 10 | impossible |
| at least 6 | 11 | 10 |

The table bounds \(\tau(m)\). In particular \(m\) cannot have four distinct odd prime factors. The [finite verifier](erdos1052-fermat-five-layer-budget.py) checks the orders, baseline factors and numeric bounds. The exploratory anonymous-recipient searches have not excluded exponents with a large odd prime factor.

## Finite exponent bounds

Use the [ordered next-value bound](erdos1052-residual-641-square-sixteen.py) on an exact source abundance target. If its current reduced fraction is \(N/D>1\), there are \(k\) rows left, and the least row value is \(x\), then \(x+1\le kN/(N-D)\). Indeed, the product of the reciprocals of the remaining abundances is at least \((1-1/(x+1))^k\), which by Bernoulli is at least \(1-k/(x+1)\). Since the ratio stays at most the initial total abundance \(R\), this bounds \(x+1\) by \(\lfloor kRD\rfloor\). The next reduced denominator divides \(D(x+1)\). Starting with the source input product as the denominator bound, iterate \(D\mapsto D\lfloor kRD\rfloor\). For the last row, its value is at most the current bound on the denominator. This bounds every row value in the ordered source, including \(5^e\).

| Source size | Upper bound on \(e\) before the singleton | Upper bound after the singleton |
| ---: | ---: | ---: |
| 5 | 246 | 239 |
| 6 | 497 | 484 |
| 7 | 1,003 | source size excluded |
| full component | 132,512 | 64,284 |

Consequently a proper five-row source cannot have an odd prime divisor \(r\ge257\) on the exponent of 5. At size six, the exponent can only be \(r\) in this class, since \(2r\) already exceeds the bound. At size seven before the singleton, only \(r\) or \(2r\) are possible: \(3r\) is an odd multiple of three, and \(4r>1,003\).

The same bounds pin down the order of the row on 5 in these cases. The penultimate row of a six-row source has value below \(5^{250}\) before the singleton and below \(5^{243}\) after it. Thus \(5^e\) must be the last row when \(r\ge257\). In a seven-row source, the third-largest row is below \(5^{252}\) and the penultimate row is below \(5^{502}\). Hence \(5^e\) is among the last two rows, and is last when \(e=2r\) or \(e\ge502\).

The obligatory fixed destination narrows the finite ranges further. If \(e=r\), the source output is an odd multiple of 3, and if \(e=2r\) it is an odd multiple of 13. For source input \(I\), the first permissible \(2^kO-I>0\) is then larger than 1. Dividing the first ordered-value bound by this minimum gap and repeating the recurrence gives:

| Source | Exponent form | Upper bound on \(e\) |
| --- | --- | ---: |
| six rows, before singleton | \(r\) | 453 |
| six rows, after singleton | \(r\) | 440 |
| seven rows, before singleton | \(r\) | 874 |
| seven rows, before singleton | \(2r\) | 844 |

In the seven-row odd class, \(5^r\) is last for \(r\ge438\). In the even class \(5^{2r}\) is always last. An odd exponent on 5 also saturates 3, so any surviving 641 exponent is even in that class.

## Exact exclusions in the proper source

In a six-row source, the exponent is exactly \(r\), and the row \(5^r\) is last. The odd successor supplies the fixed base 3, so the source outgoing product is divisible by 3. At least one of the three rows other than the original input bases has value at least \(10^{55}\), by the cyclotomic block bound above. The [ordered verifier](erdos1052-fermat-five-large-odd-source.py) reserves this row until a row attaining the bound has been found, and restricts the last exponent on 5 to the appropriate prime range. It excludes 40,211 outgoing products before the singleton and 20,081 after it, in 284,415 and 141,686 states respectively.

In the seven-row source with exponent \(2r\), the row on 5 is again last. It supplies the fixed base 13, so the outgoing product is divisible by 13. Applying the block argument with \(X=25\) gives an internal recipient with value greater than \(10^{86}\): the upper bound on the external output multiplied by \((10^{86})^4\) is less than \(5^{512}/514\). Reserving that recipient rules out all 5,743 outgoing products in 399,828 states.

Thus a large odd prime divisor after the singleton requires the full thirteen-row source. Before the singleton it requires either the full source or a seven-row source with exponent \(r\) itself, where \(257\le r\le874\).

## Large factored primes in the seven-row source

For this seven-row source the outgoing product is at most
\(2^{14-7}\cdot3\cdot7\cdot11^2\cdot13\cdot29=122618496\).
Any factor of \((5^r+1)/6\) above 123 million must therefore be an
internal recipient. Three distinct such primes occupy at least three
of the four ordinary rows. To prove their existence it suffices to
verify two documented large primes, strip all of their powers, and
remove every possible smaller factor. A prime of \((5^r+1)/6\) is
\(1\bmod 2r\), so the small-factor scan is finite and complete.
Any cofactor that remains gives a third distinct large prime.

The fourth ordinary row must have abundance in a short rational
interval for each possible outgoing product. To construct the interval,
bound the three large row abundances between 1 and
\(A(123000001^2)\), and the row on 5 between 1 and \(A(5^{257})\).
The row on 641 has even exponent because the odd power on 5 already
saturates 3. Treat exponent four exactly and bound larger even exponents
by \(A(641^6)\). Treat exponents two through eight on 61 exactly, and
bound higher exponents by \(A(61^9)\). The resulting intervals admit
no possible prime-power value for the fourth ordinary row.

The optional verifier checks 120 primes in 60 pairs, their divisibility
and the nontrivial cofactors, and the common abundance-interval proof.
Candidate pairs come from the Cunningham Project for exponents at
most 600 and FactorDB above 600. This excludes 60 of the 96 possible
prime exponents \(257\le r\le874\) in the seven-row odd class.
[Optional verifier](erdos1052-fermat-five-cunningham.py),
[Cunningham Project table](https://homes.cerias.purdue.edu/~ssw/cun/pmain1126a.txt),
[Example FactorDB entry](https://factordb.com/index.php?id=1100000000002087172),
[PARI/GP primality documentation](https://pari.math.u-bordeaux.fr/dochtml/html-stable/Arithmetic_functions.html#isprime)

## The remaining seven-row odd exponents

For 34 of the other 36 exponents, strip every possible prime factor
at most 123 million from \((5^r+1)/6\). The cofactor has a base-two
Fermat compositeness witness and is not a perfect power, so it has
two distinct prime factors above the threshold. Neither can leave the
source. This uses no further table data.

For \(r=293,347\) the stripped cofactor is a single proved prime
\(Q>10^{100}\), occurring only once in the output of the row on 5.
The row on \(Q\) is repeated, so it requires another input from inside
the source. Direct modular checks for all exponents below 2,000 show
that neither 641 nor 61 can send to it. This covers all possible
exponents on those rows by the exact row-value horizon. The additional
donor is therefore another ordinary row, of value at least \(2Q-1\).

Both situations leave at most two ordinary rows besides the two
large rows. The same abundance enclosures now give a finite interval
for the smaller ordinary row, then an exact interval for the larger
one after fixing the smaller. The verifier obtains 32 pairs of
prime-power values. In every pair either the successors already
exceed some fixed outgoing capacity, or they require an internal
recipient below 123 million that is neither a seeded nor a selected
ordinary base. This rules out the cases with two large prime bases.
In the \(Q\) cases, every pair that passes the capacity test instead
requires at least two such unidentified bases below \(10^{100}\).
They cannot equal \(Q\), and the additional large donor row can host
at most one. These cases are therefore excluded too.

All 96 large-prime exponents in the seven-row odd class are excluded.
Together with the other proper-source replays, an odd prime divisor
at least 257 on the exponent of 5 now forces the full source component
in either stage. The full-component cases remain open.
