# Residual exponent parity from a simple binary prime

If the binary group contains simple 3, every residual base
\(q\equiv2\pmod3\) has an even exponent. This improves the
[omitted-prime bound](erdos1052-residual-omitted-prime-mass.md)
and excludes transfer families even when all small primes
in that residue class are omitted. The ordinary residual
product congruences give a weaker restriction on the number
of odd-exponent bases. In an explicit congruence model one
odd-exponent base suffices at every finite 2-adic precision.
The [exact replay](erdos1052-residual-parity.py) checks the
finite cap arithmetic and the row ratios through ten bits.

## The stronger abundance bound

Write \(T\) for odd binary transfer, \(W\) for its dyadic
mantissa, and \(b\) for its residual dyadic cost. A simple
prime in the binary forest already has its unique supplier.
Thus if simple 3 is in that forest, no residual successor
\(q^e+1\) can contain 3. Since no residual base equals 3,
every residual row satisfies \(q^e\equiv1\pmod3\), proving
the even-exponent condition. More generally, if simple \(r\)
is in the binary forest and \(q\equiv-1\pmod r\), a
residual exponent at \(q\) must be even.

In the quantitative reciprocal-mass inequality, the optional
residual bases congruent to \(2\bmod3\) can therefore be
counted with weight \(p^{-2}\) instead of \(p^{-1}\).
For mandatory bases in this class, use the least even exponent
at least \(\max(2,v_p(T))\). The bound on large residual bases
from distinctness and the dyadic cost is unchanged.

Here is an asymptotic consequence. Consider transfers \(T_x\)
with \(\log T_x\le x^{1+o(1)}\), omitting 3 and each prime
\(2\bmod3\) that divides a Fermat number. The
[seed argument](erdos1052-residual-omitted-prime-mass.md#omitting-fermat-factors-that-could-absorb-the-supply-of-3)
forces simple 3 in every binary phase. Suppose all primes
\(p\le x\) congruent to \(1\bmod3\) divide \(T_x\). Every
residual base at most \(x\) now contributes at most
\(1+p^{-2}\): it is either mandatory repeated or in the
even-exponent class. In particular this still holds if
**every prime congruent to \(2\bmod3\) is omitted**.

The large-base abundance is \(1+o(1)\) by the
[dyadic prime tail bound](erdos1052-residual-primorial-bound.md#the-asymptotic-cap-across-a-larger-family).
For the small bases, the following three possibilities give
the stated eventual exclusions. The last column also removes
the factor \(1+5^{-2}\), since dyadic part 2 forces simple 5
in the binary forest.

| Small-base hypotheses | Mantissas excluded in every phase | Mantissas excluded at dyadic part 2 |
| --- | ---: | ---: |
| All primes \(1\bmod3\) through \(x\) divide \(T_x\) | \(W\le91/50\) | \(W\le1183/625\) |
| The above valuations grow at each fixed prime | \(W\le47/25\) | \(W\le1222/625\) |
| Every remaining prime through \(x\) outside \(\{3\}\cup\mathcal F_-\) also divides \(T_x\), with growing valuations at every fixed eligible prime | \(W\le191/100\) | \(W\le2483/1250\) |

For the first line the square product over odd primes other
than 3 is below \(100/91\). For the second, the mandatory
product tends to one by domination by \(\sum p^{-2}\),
leaving only the square product over \(p\equiv2\pmod3\),
below \(50/47\). The replay bounds these products at 101
using respectively the remaining odd integers and the
remaining integers \(5\bmod6\). For an arithmetic progression
of step \(d\) beginning at \(n\), its reciprocal-square sum
is at most \(n^{-2}+1/(dn)\), by an integral bound.

In the third line, the only eligible optional small primes
are Fermat divisors congruent to \(2\bmod3\). In Fermat level
\(s\ge6\), the
[reciprocal sum bound](erdos1052-residual-omitted-prime-mass.md#omitting-fermat-factors-that-could-absorb-the-supply-of-3)
is \((1+s/4)/2^{s+2}\), and every prime exceeds \(2^{s+2}\).
The reciprocal-square sum over these levels is therefore at
most
\[
 \sum_{s\ge6}\frac{1+s/4}{4^{s+2}}=\frac{31}{9\cdot4^8}.
\]
Combining it with the five early prime factors gives a square
product below \(200/191\). All the cap inequalities have
strict margins, so the \(o(1)\) tail does not affect the
stated mantissa endpoints.

For a concrete family in the second line, put
\(P_x=\prod_{p\le x,\ p\equiv1\bmod3}p\) and take
\(T=P_x^{\lceil\log x\rceil}7^j\), \(0\le j\le x\), with
\(x\) running through primes \(1\bmod3\). The support
omits the required set and \(\log T=O(x\log x)\).
Uniform equidistribution of the phase \(j\log_2 7\)
gives limiting proportion \(\log_2(141/100)\) in the
excluded interval \((4/3,47/25]\), disjoint from the
elementary seed obstruction \(W\le4/3\). The proportion
is measured within these transfer blocks.

### A wider set of permitted omissions at dyadic part 2

If \(3,5\nmid T_x\) and the dyadic part is 2, the seed
forces simple \(5\to3\), without a restriction on the other
Fermat factors in the support. Every residual base congruent
to \(-1\) modulo either 3 or 5 therefore has even exponent.
It suffices to require transfer at every small prime outside
these classes, namely at primes \(1,7,13\bmod30\). The
other allowed residue classes \(11,17,19,23,29\bmod30\) can
all be omitted. Without exponent growth the cap of the
first line, with 5 removed, still applies. If the valuations
at fixed primes \(1,7,13\bmod30\) grow, the square product
of the five optional classes is below \(400/391\), checked
through 101 with the integral tail in each progression.
Thus the dyadic-part-two phase is eventually excluded for
\(W\le391/200\) under this weaker coverage hypothesis.

## What the finite congruences force

For each residual row \(w=q^e\), put \(c=v_2(w+1)\),
\(U=(w+1)/2^c\) and \(f(w)=w/U\). The residual identity
is \(T=\prod f(w)\). An even exponent gives \(w\equiv1
\pmod8\), \(c=1\), and \(f(w)\equiv1\pmod4\). Thus
\(T\equiv3\pmod4\) forces an odd exponent. When simple 3
is binary, all residual rows are \(1\pmod3\), and the same
identity yields
\[
 T\equiv2^{b-\ell}\pmod3,
\]
where \(\ell\) is the number of residual components.
In particular \(T\equiv2\pmod3\) forces an odd exponent at
a row with even cost, since the total excess cost
\(\sum(c-1)\) is then odd.

There is a converse for this modular relaxation. Suppose
\(3\nmid T\), 7 and 19 divide \(T\), and \(b\ge\omega(T)+2\).
For every precision \(h\ge1\), there is a choice of distinct
residual bases with exactly **one** odd exponent that satisfies
all of the following necessary conditions:

- Every base dividing \(T\) occurs with exponent at least
  \(\max(2,v_q(T))\), and every row is \(1\pmod3\).
- The dyadic costs sum to \(b\), and
  \(\prod f(w)\equiv T\pmod{3\cdot2^h}\).

Choose the single odd exponent at 7 if \(T\equiv1\pmod3\)
and at 19 otherwise. These bases are both \(1\pmod3\),
with costs \(c=3,2\), respectively. For either base \(q\),
\(v_2(q^{2t}-1)=c+1+v_2(t)\) by lifting. Thus \(q^2\) has
order \(2^{h-1}\) modulo \(2^{h+c}\), the size of the
subgroup of residues congruent to 1 modulo \(2^{c+1}\).
The odd powers of \(q\) therefore run over the whole
congruence class \(-1+2^c\bmod 2^{c+1}\)
modulo \(2^{h+c}\). Their odd successors \(U\) therefore run
over all odd residues modulo \(2^h\). The row ratio
\(f(w)=2^c-U^{-1}\) runs over those same residues, so the
odd exponent can be chosen to realize \(T\bmod2^h\), and
increased within its class to meet its lower bound. Its
residue modulo 3 is \(2^{c-1}\), exactly the required one.
Give every other base an even exponent divisible by \(2^h\),
large enough for its valuation bound. Then \(w\equiv1\bmod
2^{h+1}\), so \(f(w)\equiv1\bmod2^h\), and the cost is one.
Use distinct optional primes other than 3 to fill the spare
cost, also with these even exponents.

This construction verifies compatibility only with the
displayed congruences and cost. It leaves the exact odd
successor identities and abundance equation to be imposed.
Any lower bound forcing more odd-exponent bases in these
families must use such additional constraints.
