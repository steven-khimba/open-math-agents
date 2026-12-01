# Exact pairing and semiprime exponent shapes

Write \(a=km\) with \(k\) a power of two and \(m\) odd.
Let \(D_d\) be the odd transfer spent in the binary
cyclotomic layer at \(d\mid m\), so \(\prod D_d=D\).
A pure layer has \(D_d=1\). These results use no terminal
cap and allow the transfer to vary.

## Exact pairing for arbitrary transfer

Write
\[
  \omega_d(k)=\frac{F_d}{2^{k\varphi(d)}}
            =\prod_{c\mid d}(1+2^{-kc})^{\mu(d/c)}.
\]
Its logarithm has sign \((-1)^{\omega(d)}\), where
\(\omega(d)\) counts the distinct prime divisors of \(d\).
If \(\ell\nmid d\) is prime, the Möbius product gives
\[
   \omega_d(k)\omega_{d\ell}(k)=\omega_d(k\ell).
\]
In a pure layer the abundance is exactly \(1/\omega_d(k)\)
for negative sign or \(2/\omega_d(k)\) for positive sign.
Both follow from the dyadic numerator and the constraint
that abundance lies in \([1,2)\). The signs of \(d\) and
\(d\ell\) are opposite. If both are pure, their combined
abundance is therefore \(2/\omega_d(k\ell)\). This exceeds
2 for a negative base \(d\), and is at least \(16/9\)
for a positive base, since \(\ell\ge3\) and
\(\omega_d(k\ell)\le1+2^{-k\ell}\le9/8\).

In fact there is at most one pure pair in the entire
divisor set. Two disjoint pairs would have combined
abundance at least \((16/9)^2>2\). Two pairs sharing the
negative endpoint include a second positive pure layer
of abundance at least \(4/3\), again impossible. If the
pairs share their positive base \(d\), put
\(x=2^{k d/\operatorname{rad}(d)}\). The other negative
mate has the same reduced index. Its log abundance is
at least \(\log(1+1/x)-x^{-3}/(1-x^{-2})>x^{-3}\) for
\(x\ge2\), using \(\log(1+1/x)\ge 2/(3x)\).
Meanwhile \(\log\omega_d(k\ell)\le x^{-\ell}\le x^{-3}\).
Thus this mate and the first pair together exceed 2.

For each \(\ell^e\Vert m\) the disjoint pairs \(d,d\ell\)
with \(d\mid m/\ell^e\) give
\[
    \tau(m/\ell^e)\le\Omega(D)+1.
\]
For \(r=\omega(m)\ge2\), match the squarefree divisor cube
along a prime coordinate other than that of the possible
pure pair. This gives
\[
    2^{r-1}\le\Omega(D).
\]
In particular a prime transfer forces a prime-power
odd index, and a semiprime transfer allows at most two
distinct odd index primes.

With at least two index primes, choose two coordinates,
at least one avoiding the possible pure pair. The two
divisor counts are at most \(\Omega(D)\) and
\(\Omega(D)+1\). Their product is at least \(\tau(m)\),
so \(\tau(m)\le\Omega(D)(\Omega(D)+1)\). For a prime
power \(m\), every noninitial index spends transfer
except possibly index 3 at \(k=2\), giving
\(\tau(m)\le\Omega(D)+2\). In particular the quadratic
bound holds for every \(m\) when \(\Omega(D)\ge2\).

## A subquadratic divisor count for arbitrary transfer

Let \(J=\Omega(D)\), \(T=\tau(m)\), and \(M=3^3 5^2 7^2\).
For \(k\ge4\), put \(\tau(m/M)=0\) if \(M\nmid m\).
Then
\[
  T-\tau(m/M)\le J.
  \tag{1}
\]
In particular \(T\le J\) unless \(M\mid m\).

The [negative-layer sieve](erdos1052-pure-prime-square.md)
requires \(315\mid d/\operatorname{rad}(d)\) for a pure
negative layer. This means \(M\mid d\). The
[positive-layer replay](erdos1052-pure-prime-square.md#positive-layers-must-spend-transfer-at-even-reduced-exponent)
excludes every pure positive layer for \(k\ge4\).
Consequently all divisors of \(m\) outside the multiples
of \(M\) spend positive transfer.
Each such layer spends a prime factor of \(D\) counted with
multiplicity. This gives (1).

Suppose \(M\mid m\). Write \(m=3^u 5^v 7^w m_0\) with
\(\gcd(m_0,105)=1\), and put \(t=\tau(m_0)\). In the
divisor set, the counts with the exponent at 3 below 3,
at 5 below 2, and at 7 below 2 are, respectively,
\[
  \frac{3T}{u+1},\qquad \frac{2T}{v+1},\qquad
  \frac{2T}{w+1}.
\]
Each count is at most \(J\) by (1). Multiplying gives
\[
  12tT^2\le (J)^3 .
  \tag{2}
\]
Thus any fixed upper bound on one of \(u,v,w\) gives a
linear bound on \(T\) in terms of \(J\). Without that
restriction, \(T\le (J)^{3/2}/\sqrt{12t}\) in this case.

One can retain all three restrictions together. Set
\(z=(12t/T)^{1/3}\). For
\(x_1=3/(u+1)\), \(x_2=2/(v+1)\) and \(x_3=2/(w+1)\),
we have \(0<x_i<1\) and \(x_1x_2x_3=z^3\).
Concavity of \(s\mapsto\log(1-e^s)\) for \(s<0\) gives
\(\prod_i(1-x_i)\le(1-z)^3\). By (1),
\[
  J\ge T\bigl(1-(1-z)^3\bigr).
  \tag{3}
\]
This uses the union of the three divisor restrictions, including
their intersections.

The negative-layer proof also forces the terminal
\(2^{k b+1}-1\) at every pure negative layer of reduced index
\(b=d/\operatorname{rad}(d)\). Distinct layers cannot share
a terminal. The reduced indices divisible by \(315\) number
\((u-2)(v-1)(w-1)\prod_{p\mid m_0}v_p(m_0)\): for
\(p\mid m_0\) of multiplicity \(e\), the exponent in \(b\)
can be any of \(0,\ldots,e-1\). This yields the sharper count
\[
  T-(u-2)(v-1)(w-1)\prod_{p\mid m_0}v_p(m_0)\le J.
  \tag{4}
\]

At \(k=1\) the noninitial layers all spend transfer, so
\(T\le J+1\). At \(k=2\) there is at most one pure positive
layer by the same abundance argument, and only index 3
can be pure negative, so \(T\le J+2\). The
[existing replay](erdos1052-pure-prime-square.md#extending-the-cutoff-for-larger-dyadic-parts)
gives \(T\le J\) throughout \(4\le k\le8192\), even
when \(M\mid m\). The subquadratic bound for larger \(k\)
allows arbitrarily many binary terminals and arbitrary odd
transfer support.

## Near-linear divisor counts from auxiliary primes

For \(k\ge4\), two elementary bounds hold without a
terminal cap. Writing \(J=\Omega(D)\), they are
\[
 \tau(m)\le31\,J^{12/11},
 \qquad \tau(m)\ll J\min\{k,\log(2J)\}.
\]
The first has the explicit constant 31. The second uses
the least omitted odd prime and the positive layer count.

Let \(T=\tau(m)\). Fix a prime \(p>7\) for which at least
one of \(3,5,7\) is a primitive root, and call that base \(g\).
We claim
\[
 J\ge \frac{T}{4(p-1)(v_p(m)+1)} .
 \tag{5}
\]
Put \(u=v_g(m)\). If \(u<2p\), the slice \(v_g(d)=0\)
of the divisors of \(m\) already gives \(J\ge T/(u+1)\)
by (1). This implies (5). Otherwise take the slice
\(v_p(d)=0\). Fix all other coordinates of \(d\) except
\(e=v_g(d)\), and vary \(e\) from \(p\) to \(u\).
Then \(b=d/\operatorname{rad}(d)=b_0g^{e-1}\), where
\(p\nmid kb_0\). Exactly one \(e\) in each full block of
\(p-1\) consecutive exponents gives \(kb\equiv-1\pmod p\).
In those cases \(kb+1>p\) is composite, so
\(2^{kb+1}-1\) is composite. This rules out a pure
negative layer, which requires that number as a terminal,
and a pure positive layer is already impossible.
There are at least
\(\lfloor (u-p+1)/(p-1)\rfloor\ge(u+1)/(4(p-1))\)
such exponents. Counting the fixed coordinates proves (5).

For distinct auxiliary primes \(p_1,\ldots,p_s\), multiply
(5) and the three inequalities from the divisor slices at
3, 5 and 7. When \(M\mid m\) their corresponding numerator
factors are 3, 2 and 2, as in (2). The product of all selected
\(v_p(m)+1\) is at most \(T\), so
\[
 T^{s+2}\le \frac{\prod_{i=1}^{s}4(p_i-1)}{12}\,J^{s+3}.
\]
If \(M\nmid m\), the stronger bound \(T\le J\) holds
already. The pairs \((p,g)\)
\((11,7),(13,7),(17,3),(19,3),(23,5),(29,3),(31,3),(37,5),(41,7)\)
give the stated exponent \(12/11\). For each pair the powers
\(g^e\) with \(0\le e<p-1\) are distinct modulo \(p\).
The resulting product \(\prod_i4(p_i-1)/12\) is
20,090,783,268,864,000, below \(31^{11}\).

### The least omitted prime

Write \(R=T/J\), and suppose \(R>4\) since otherwise the
desired bound is immediate. Put \(e_q=v_q(m)\) and
\(r=\omega(m)\). The difference between the counts of
positive and negative divisor layers is
\(\prod_{q\mid m}(1-e_q)\). Each coordinate contributes
one positive choice at zero and \(e_q\) negative choices
at positive exponent. Every positive layer spends
transfer. Its count
\(\bigl(T+\prod_{q\mid m}(1-e_q)\bigr)/2\) can be at most
\(J\) only if \(r\) is odd, every \(e_q\ge2\), and
\[
 \prod_{q\mid m}\left(1-\frac2{e_q+1}\right)
 \ge1-\frac2R>\frac12 .
\]
Taking logarithms gives
\[
 \sum_{q\mid m}\frac1{e_q+1}
 \le -\tfrac12\log(1-2/R)\le 2/R ,
\]
with the sharper upper bound \((\log 2)/2\) also valid.

Let \(p\) be the least odd prime absent from \(m\).
Since \(R>4\), (1) gives \(M\mid m\), so \(p\ge11\).
The odd primes below \(p\) generate the whole multiplicative
group modulo \(p\). They generate every positive odd
residue below \(p\) by factorisation. A proper subgroup
containing them would have to be exactly those
\((p-1)/2\) residues. But for an odd \(t\) strictly
between \(p/3\) and \(2p/3\), the product \(3t\) has an
even, nonzero residue. Such an odd \(t\) exists for
\(p\ge11\), proving the claim.

Vary the divisor exponents \(v_q(d)\) at all odd
primes \(q<p\) in full blocks of length \(p-1\), fixing
all other exponents. Keep only positive exponents, and
at 3 require \(v_3(d)\ge p\). Drop the final incomplete
block from each coordinate. These restrictions remove
at most \(2p\) choices in each coordinate, so at most
the following fraction of all divisors is discarded:
\[
 2p\sum_{q<p,\ q\mid m}\frac1{e_q+1}\le\frac{4p}{R}.
\]
If \(R\ge8p\), at least half the divisors survive.
On each Cartesian block, the product
\(b=d/\operatorname{rad}(d)\) is uniform modulo \(p\)
over its nonzero residues. This follows from the
surjective product map from the exponent residues
modulo \(p-1\), since the primes below \(p\) generate
the group. Thus at least \(T/(2(p-1))\) divisors have
\(kb+1\equiv0\pmod p\). The lower exponent at 3 ensures
\(kb+1>p\). The compulsory terminal of a pure negative
layer would be composite in every such case. With pure
positive layers already excluded, all these divisors
spend transfer, contradicting \(R\ge8p\). Hence
\(R<8p\).

The arithmetic–geometric mean inequality applied to
the reciprocal sum gives \(T\ge(2r/\log 2)^r\).
Using \(T\ll J^{3/2}\) from (2) yields
\(r\ll\log(2J)/\log\log(4J)\). Since every odd prime below
\(p\) divides \(m\), the elementary Chebyshev lower
bound for the prime count gives
\(p\ll(r+2)\log(r+3)\ll\log(2J)\). This proves the
logarithmic bound.

For the bound in \(k\), suppose \(R>8\). If every odd
prime through \(2k-1\) divided \(m\), then requiring each
of their exponents in \(d\) to be at least two would remove
at most \(2\sum_{q\mid m}1/(e_q+1)\le4/R\) of all divisors.
More than half would remain, with \(B=kb\) divisible by
every odd prime through \(2k-1\). Each odd offset
\(j\in[3,2k-1]\) shares a prime factor with \(B\), making
\(B+j\) composite. The
[compulsory second terminal](erdos1052-pure-prime-square.md#a-second-terminal-close-to-the-first)
can therefore occur at none of those offsets.
Every retained layer spends transfer, contradicting
\(R>8\). Thus \(p\le2k-1\) and \(R<8p<16k\).
The same bound for \(R\le8\) is immediate.

In particular, if \(T/J\) tends to infinity, every
fixed odd prime eventually divides \(m\). Its exponent
also tends to infinity by the reciprocal-sum bound.
One can quantify the size of \(m\) required for a large
ratio: all odd primes through \(R/8\) divide \(m\).
Writing \(S\) for that set, Cauchy's inequality gives
\[
 \log m+\sum_{q\in S}\log q
 \ge \frac R2\left(\sum_{q\in S}\sqrt{\log q}\right)^2
 \gg \frac{R^3}{\log R}
\]
for sufficiently large \(R\), by the Chebyshev bounds.
Consequently \(R\ll(\log(2m)\log\log(3m))^{1/3}\).

## Pointwise shapes when \(\Omega(D)=2\)

Here \(\ell\) denotes an odd prime. The possible odd
indices \(m\) are bounded as follows.

| Condition | Necessary forms of \(m\) |
| --- | --- |
| \(k=1,\ 3\mid D\) | \(1,\ell\) |
| \(k=1,\ 3\nmid D\) | \(1,\ell,\ell^2\) |
| \(k=2\) | \(1,\ell\), or \(9\) with \(D=4033\) |
| \(k\ge4\) | \(1,\ell\), with \(m=1\) mandatory at \(k=64\) |

For \(k=1\) use the
[proof that every noninitial layer charges](erdos1052-pure-prime-square.md#every-noninitial-layer-at-k1-spends-transfer).
If \(3\mid D\), the initial factor 3 is repeated and
already spends one unit. Otherwise the noninitial
layers number at most two.

For \(k\ge4\), the
[initial layer](erdos1052-fork-and-layer-bounds.md#pure-binary-layers-without-a-terminal-cap)
and every prime-power index spend a unit. Thus at most
one prime-power index exists. At \(k=64\) a single initial
unit is insufficient. The seed contains the verified
prime \(67280421310721\), which would supply \(3^2\) if
simple. Repeating it consumes the unit. The other seed
root then forces the simple chain \(274177\to137089\to13709\).
The last two vertices both supply 5, requiring a second
unit to repair the collision.

For \(k=2\), the
[split-seed argument](erdos1052-pure-prime-square.md#the-split-seed-excludes-all-other-pure-negative-layers-at-k2)
forces every negative layer to spend transfer except
possibly index 3, whose pure chain is \(13\to7\).
If \(5\nmid D\), noninitial pure layers omit 3. It is
either repeated or supplied by the initial simple 5.
The no-3 cap \(1.319\) rules out a pure positive layer,
which would have abundance at least \(8/5\).

If \(5\mid D\) the initial seed spends one unit directly.
If \(3\mid D\) but \(5\nmid D\), the initial 5 spends one
unit at 3. In either case only one noninitial unit
remains. If \(m\) has distinct primes, they must be
\(3,\ell\), since every prime-index layer except 3
charges. Then \(d=3\) and \(d=3\ell\) would both be
pure, which the exact pairing excludes. For a prime
power \(m\), two consecutive prime-power indices charge
unless its prime is 3 and its only charged index is 9.
At \(d=9\), the seed \(4033=37\cdot109\) supplies 5
from 109 and along \(37\to19\). If 5 is simple, both
supplies are forbidden since it already has a supplier.
If 5 is repeated with only one noninitial unit, keeping
both supplies exceeds that unit, and stopping either
path requires another repeated factor. So \(m=9\) also
fails in this case.

If \(D\) is coprime to 15 the initial chain \(5\to3\)
is pure. Every noninitial layer except index 3 charges,
so \(\tau(m)\le3+\mathbf{1}_{3\mid m}\). The extra
possibilities are \(3\ell\) and a power of 3 through
\(27\). As above, \(d=9\) consumes two units, since 109
and either 37 or 19 must be repeated. Hence \(m=27\)
is impossible. For \(m=9\) the only possible transfers
are \(109\cdot37\) and \(109\cdot19\). The latter has
mantissa below the initial abundance \(8/5\).
The former gives the binary closure at \(a=18\) with
simple vertices \(3,5,7,13\). Any completion needs [at least four repeated odd primes](erdos1052-residual-4033.md),
including two additional bases below the explicit residual cutoffs.

## Excluding \(\ell^2\) and \(3\ell\) at \(k=2\)

The remaining composite indices \(\ell^2\) and \(3\ell\)
have \(D\) coprime to 15. Each has exactly one unit
in layer \(\ell\). By the
[split-seed formula](erdos1052-pure-prime-square.md#the-split-seed-excludes-all-other-pure-negative-layers-at-k2)
the prime 5 and the two signs are placed according to
\(\chi_8(\ell)\). If \(\ell\equiv\pm3\bmod8\), the two
coprime factors of \(F_\ell\) are \(S_\ell^+\) and
\(S_\ell^-/5\). For \(\ell\ge5\), the former lies
between \(2^\ell\) and \((41/32)2^\ell\), and the
latter between \(2^{\ell-3}\) and \(2^{\ell-2}\), below
\(2^\ell/5\). Either would force subforest abundance
greater than \(5/4\) if pure, incompatible with the
initial \(8/5\). Thus \(\ell\equiv\pm1\bmod8\), so
the low-layer halves are \(S_\ell^-\) and \(S_\ell^+/5\).

Put \(z=2^{(\ell-1)/2}\), \(t=1/z\), and write
\(f^\pm(t)=1\pm t+t^2/2\) for the normalized signed factors.
Here \(z\ge8\). The following observation applies to
each pure half used below. If it has
\(A<1/(1-t)\) and \(z\log A\ge1-1/z\), every vertex exceeds \(z\): the vertices are odd, and
\(z\) is even. If the exponent of \(z\) is odd, the
Mersenne terminal-path bound gives
\(z\log A\le2z/[3(z-1)]<1-1/z\). If the exponent is
even and \(2z-1\) is absent, the other terminal paths
give \(z\log A\le z/[3(z-1)]<1-1/z\). Hence such a
half forces the exponent of \(z\) even and requires
the terminal \(2z-1\). In particular \(\ell\equiv1\bmod8\)
and \(\ell\ge17\).

If \(m=\ell^2\), the high layer's factors are the
same-sign quotients \(S_{\ell^2}^{\pm}/S_\ell^\pm\),
because \(\chi_8(\ell)=1\). The minus quotient has
normalized size strictly above 1 and at most
\(1/f^-(t)\le32/25\). Purity would force its abundance
at least \(25/16>5/4\), so it spends the sole high
unit. The plus quotient is pure with abundance
\[
  \frac{f^+(t)}{f^+(\beta)},\qquad \beta=2^{(1-\ell^2)/2}.
\]
It is below \(1/(1-t)\), and its log is at least
\(t-t^2/2-2\beta\ge t-t^2\). It therefore requires
terminal \(2z-1\).

If the low minus half is pure, its abundance is
\(1/f^-(t)\), which is at least \(1+t\) and below
\(1/(1-t)\). It would require the same terminal,
contrary to disjointness. Otherwise the low divided
plus half is pure with abundance \((5/4)/f^+(t)\).
Since \(\ell\ge17\), this lies in the pure no-3 gap
\([1.245,1.252)\), which is also impossible.

If \(m=3\ell\), the pure layer at 3 and the initial
chain together contribute \(128/65\). Thus any other
subforest must have abundance below \(65/64\).
The low divided plus half, if pure, has abundance
\((5/4)/f^+(t)\ge(5/4)/(145/128)>65/64\), so it
spends the low unit and the low minus half is pure.

Since \(\chi_8(3)=-1\) and \(\chi_8(\ell)=1\), the
factors of \(F_{3\ell}\) are
\[
  S_{3\ell}^+/(13S_\ell^-),\qquad S_{3\ell}^-/S_\ell^+.
\]
The factor 13 comes from \(S_3^+\), and does not
divide \(4^\ell+1\) when \(\ell\ne3\). Relative to
\(2^{2\ell}\), the first quotient lies between
\(1/16\) and \(1/8\): its normalization is
\(f^+(t^3/2)/(13f^-(t))\) for \(0<t\le1/8\).
Its normalized size is at most
\((9/8)/(13(7/8))=9/91\), so its pure abundance
would be at least \(91/72>65/64\). It must spend
the high unit. The other quotient is pure with
abundance \(f^+(t)/f^-(t^3/2)\). This is at least
\(1+t\) and below \(1/(1-t)\), since
\((1-t)f^+(t)=1-t^2/2-t^3/2<f^-(t^3/2)\).
It forces the same terminal \(2z-1\) as the low
minus half. This contradicts disjointness and
excludes \(m=3\ell\).

## Excluding high mantissas for \(D=3q\) at \(k=2\)

Suppose \(q\ne5\). The initial simple 5 supplies the
first 3. Remove terminal 5 and the path returning
the other prime \(q\). The remaining pure forest omits
3, so its abundance is below \(1.319\). The path loss
is at most \(q/(q-1)\) by the
[charged-path estimate](erdos1052-prime-transfer-spectrum.md#removing-charged-paths).
Thus the full binary abundance is less than
\((6/5)(1319/1000)q/(q-1)\).

For \(q\ge97\) this upper bound is below
\((8/5)/(1+2^{-14})\). If the mantissa is at least \(8/5\),
then \(a<14\), leaving only \(a=2,6,10\) at \(k=2\).
At \(a=2,6\) the binary closure can only reach odd
primes below 97. At \(a=10\) the seed contains \(5^2\),
which would put 5 in the transfer. For \(q<97,\ q\ne5\),
the replay checks that every mantissa at least \(8/5\)
already exceeds the upper bound after division by
\(1+2^{-6}\). This leaves \(a=2\), which only spends
one unit. Transfer 15 is excluded by the existing
[exact small-transfer check](erdos1052-compressed-suppliers.md#fixing-the-binary-transfer-makes-the-other-groups-finite).

## Exact carry at \(k\ge4\) and \(m=\ell\)

Let \(r\) be the prime transfer of the initial layer
and \(s\) that of the prime-index layer. Put
\(f=1+2^{-k}\), \(g=f/(1+2^{-k\ell})\), and let
\(T_r,T_s\) be their dyadic mantissas. Their abundances
are \(2^\alpha T_r/f\) and \(2^\beta T_sg\), where
\(\alpha=1\) exactly when \(T_r<f\) and
\(\beta=-1\) exactly when \(T_sg\ge2\); otherwise those
offsets are zero. Since \(D=rs\), the sum of the offsets
is \(-1\) if \(T_rT_s\ge2\), and zero otherwise.

If \(T_r\ge f\), this leaves only
\[
  T_s<2/T_r \quad\text{or}\quad T_s\ge2/g.
\]
If \(T_r<f\), it requires \(2/g\le T_s<2/T_r\).
For \(k=4,8,16,32\), the necessary initial returns
are respectively
\[
 \{17\},\quad\{11,43,257\},\quad\{65537\},\quad\{107,641\}.
\]
They follow by closing the small initial seeds with at
most one repeated factor: 17 and 65537 would otherwise
supply \(3^2\); \(257\to43\to11\) must stop before a
second supply of 3; and \(641\to107\) must stop before
107 supplies \(3^3\). All equality cases \(T_r=f\)
allow an empty simple initial layer with direct return.

Run the finite checks with:

~~~sh
python3 erdos1052-semiprime-shapes.py
~~~
