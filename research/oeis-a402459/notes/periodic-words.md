# Repeated ternary words

No A402459 counterexample can be a repetition of a shorter
ternary word. The proof covers every total width, every
repeated block, and every repetition count greater than one.

## The squarefree condition

Write an entire ternary word as \(r>1\) copies of a block of
length \(t\) and integer value \(W\). Then the input and shift
are respectively \(WG\) and \((W+R_t)G\), where
\[
 S=3^t,\qquad R_t=(S-1)/2,\qquad G=\frac{S^r-1}{S-1}.
\]
If both are squares, the squarefree part of \(G\) divides both
\(W\) and \(W+R_t\), hence divides \(R_t\). Since \(G\equiv r
\pmod{R_t}\), its squarefree part divides \(r\) as well.

For every prime \(p\mid r\), group the blocks into \(p\) copies
of a block of length \(N/p=tr/p\). Below, use \(t\) and \(S=3^t\)
for this grouped block. Its multiplier \(G\) is either a
square or \(pH^2\). The square alternative for \(p=2\) gives
\(S+1=z^2\), since \(G\equiv1\pmod3\) rules out \(2H^2\).
Factoring \(3^t=(z-1)(z+1)\) into coprime positive odd factors
then gives \(t=1\) and the only possible input \(4\), whose
shift is 8. For \(p\) odd, the square alternative is classified
by Ljunggren: for integer \(|S|>1\) and length greater than two,
the only squares in the geometric quotient are at \((S,p)=(3,5)\)
and \((7,4)\). Only the first can occur here; its input is 121
and its shift is 242. The same theorem at negative \(S\) shows
that \((U^p+1)/(U+1)\) is never a square for \(U>1\) and odd
\(p>1\). [Bennett and Levin, Proposition 1](https://personal.math.ubc.ca/~bennett/BeLe-Mona-2015.pdf)

In the remaining case \(G=pH^2\), necessarily \(p\mid R_t\)
and \(p\equiv1\pmod3\). If \(t\) is even, write \(S=U^2\)
with \(U=3^{t/2}\). Then
\[
 G=\frac{U^p-1}{U-1}\frac{U^p+1}{U+1}.
\]
These factors are odd and coprime, since any common prime
would divide both \(U^p-1\) and \(U^p+1\). One of them must
be a square. Only the minus factor at \(U=3,p=5\) is square,
and its companion is \(61\), giving \(G=121\cdot61\), whose
squarefree part does not divide 5. Thus \(t\) and the total
width \(N\) would both be odd.

## Excluding the odd block lengths

For odd \(t\), \(S=3^t\equiv3\pmod4\). Put
\(G_j=(S^j-1)/(S-1)\). For positive odd coprime indices
\(m,n\), one has
\[
 \left(\frac{G_m}{G_n}\right)=1.
\]
This is the \(b=S+1\) even, \(c=-S\equiv1\pmod4\) case of
Rotkiewicz's Lucas-sequence identity. Here it follows directly
from the geometric sum. Every odd-indexed \(G_n\) is 1 modulo
4, so reciprocity swaps the indices without a sign. Reduce
\(m\) modulo \(2n\) using \(S^n\equiv1\pmod{G_n}\) and
\(G_{j+n}\equiv G_j\pmod{G_n}\). For \(n>1\) the odd residue
is of the form \(u\) or \(2n-u\) with \(0<u<n\), since a
residue of \(n\) would contradict coprimality. In the latter
case the geometric addition identity gives
\(G_{2n-u}\equiv-S^{-u}G_u\pmod{G_n}\). Its multiplier has
Jacobi symbol 1, since \((-1/G_n)=1\) and
\((S/G_n)=(G_n/S)=(1/S)=1\). Thus either reduction preserves
the symbol, and reciprocity reduces the denominator index to
\(u\). The induction ends at \(G_1=1\).
[Granville, §1c](https://www.impan.pl/shop/en/publication/transaction/download/product/82794)

If \(G_p=pH^2\) and \(p\mid R_t\), choose a positive odd
\(m\) which is a quadratic nonresidue modulo \(p\). The
period reduction \(G_{j+n}\equiv G_j\pmod{G_n}\) also gives
\(\gcd(G_m,G_p)=G_{\gcd(m,p)}=1\). Consequently the square
factor contributes Jacobi symbol 1 and
\[
 \left(\frac{G_m}{G_p}\right)=\left(\frac{G_m}{p}\right)
 =\left(\frac{m}{p}\right)=-1,
\]
since \(S\equiv1\pmod p\). This contradicts the odd-index
identity and completes the exclusion.

## Earlier necessary conditions and finite sieve

Now \(S\equiv3\pmod8\), so \(G\equiv2p-1\pmod8\) by
grouping consecutive terms of the geometric sum. Comparing
with \(pH^2\) gives \(p\equiv1\pmod8\), and together with
the mod-3 condition gives \(p\equiv1\pmod{24}\). In particular
\(o=\operatorname{ord}_p(3)\) is odd and divides the grouped
block length \(t=N/p\). When \(p\) is the smallest prime
divisor of the original repetition count, \(o\mid p-1\) is
coprime to that count. Then \(o\) divides the original block
length as well.

The squarefree condition for the original multiplier also
requires each prime absent from \(R_t\) to occur to even
valuation in \(R_N\). Such primes outside \(N\) are
base-3 Wieferich primes by lifting the exponent. In particular
this applies to every primitive prime of \(R_N\), because a
primitive prime exceeds \(N\) and cannot divide the shorter
repunit. No assumption about the complete list of Wieferich
primes is needed for the modular sieve.

### Testing the repetition prime

Let \(p\) be the prime of a grouped repetition, and put
\(o=\operatorname{ord}_p(3)\). An odd prime \(\lambda\ne3\)
with even order \(d=\operatorname{ord}_\lambda(3)\) dividing
\((p-1)o\) satisfies \(S\not\equiv1\pmod\lambda\) and
\(S^{p-1}\equiv1\pmod\lambda\), since \(t\) is an odd
multiple of \(o\). Hence \(G\equiv1\pmod\lambda\), and
\((p/\lambda)=1\) is necessary. The corresponding condition
when \(d\mid (p+1)o\) is \((p/\lambda)=(-3/\lambda)\),
since then \(G\equiv-S^{-1}\pmod\lambda\).

For every \(a\mid(p-1)o/2\), the odd primes of \(3^a+1\)
have such an even order dividing \(2a\). Quadratic reciprocity
therefore gives the cheap preliminary test
\((3^a+1\,/\,p)=1\). The contribution from 2 is also 1 because
\(p\equiv1\pmod8\). There is a companion condition with
\(a\mid(p+1)o/2\), which is always odd. In this case the odd
part of \(3^a+1\) is \((3^a+1)/4\equiv1\pmod3\), and the
product of the symbols \((-3/\lambda)\) over its prime
factors, with multiplicities, is 1. Hence the same
preliminary test applies to those divisors \(a\) as well.

### Exact check through one billion total digits

The first criterion alone, followed by its individual-prime
witnesses, suffices for this range. Any candidate must have
\(p\,o\le10^9\), where \(o\) is an odd integer and
\(3^o>p\). This bounds \(p\) by 58,823,529. The
[periodic sieve](../audit/oeis402459-periodic-sieve.py) with
argument `1000000000` enumerates these
primes, computes their orders, and finds 311 whose order and
size allow a block. The preliminary Legendre test leaves
four repetition primes. Their respective witnesses
\((p,o,\lambda)\) are
\[
 (4561,15,17),\quad(89329,1861,17),\quad
 (368089,21,19),\quad(797161,13,31).
\]
Each witness has even order dividing \((p-1)o\) and
\((p/\lambda)=-1\). None of the four primes remains.
An independent PARI calculation reproduced the count of 311
order-feasible primes, the four preliminary survivors and their
witnesses. The all-width proof above supersedes this finite sieve.
