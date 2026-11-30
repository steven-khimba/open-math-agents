# Balanced ternary blocks and the factors at even widths

Write \(R_t=(3^t-1)/2\). If \(X=B^2\) has width \(N=rt\)
and the shifted integer is \(Y^2=X+R_N\), the following
condition applies to any block size \(t\):
\[
 R_t\mid X\quad\Longrightarrow\quad
 \prod_{\substack{q\ {\rm odd\ prime}\\v_q(R_t)\ {\rm odd}}}q
 \ \mid r .
\]
In particular it applies if each column of the \(r\) consecutive
blocks of length \(t\) contains the same number of ones. For two
blocks it rules out complementary halves at every width, together
with any other word satisfying \(R_t\mid X\).

## The block condition

Put \(S=3^t\), and let the blocks have integer values \(W_0,\ldots,W_{r-1}\).
Then \(X=\sum_j W_j S^j\equiv\sum_j W_j\pmod{S-1}\).
If the common count of ones in each column is \(k\), this sum is
\(k R_t\), so \(R_t\mid X\). More generally it suffices that the
block sum be an integer multiple of \(R_t\).

If \(q\) is an odd prime dividing \(R_t\), then
\(v_q(R_{rt})=v_q(R_t)+v_q(r)\) by lifting the exponent.
If \(q\nmid r\) and \(v_q(R_t)\) is odd, divisibility of \(X\)
by \(q^{v_q(R_t)}\) makes both squares divisible by this odd
power and hence by the next power. Their difference \(R_{rt}\)
has exactly the given odd valuation, a contradiction.

There is also a parity test when every column count is \(k\).
Modulo \(2R_t\), the two squares are congruent to \(kR_t\)
and \((k+r)R_t\), respectively. If one of \(k,k+r\) is odd,
the corresponding square has valuation \(v_2(R_t)\).
This valuation must be even. The same argument works if the
block sum is \(kR_t\) without equal column counts.

## The odd part of a ternary repunit

The odd part of \(R_t\) is a square exactly at \(t=1,2,5\).
For even \(t=2m\), the odd parts of \(3^m-1\) and
\(3^m+1\) are coprime. When \(m\) is even the odd part of
the plus factor is \((3^m+1)/2\equiv2\pmod3\).
When \(m>1\) is odd, a square odd part would give
\[
 (2z-1)(2z+1)=3^m.
\]
The two factors would be coprime positive powers of three.
One therefore equals one, which gives \(m=1\). Thus the
odd part of \(3^m+1\) is nonsquare for every \(m\ge2\).
At \(t=2\), \(R_t=4\).

For odd \(t=2k+1\), \(R_t\) is odd. If \(R_t=B^2\), put
\(A=3^k\), so \(3A^2-2B^2=1\). All positive solutions of
this norm equation are
\[
 A\sqrt3+B\sqrt2=(\sqrt3+\sqrt2)^{2n+1}\qquad(n\ge0).
\]
Indeed the solution with \(A=1\) has \(B=1\). Otherwise \(A\)
is odd and at least three. From the equation,
\(A<B\), \(4B<5A\), and \(6A<5B\), by squaring the
positive sides. Multiplication by \(5-2\sqrt6\) gives
the positive solution \((5A-4B,5B-6A)\) with strictly
smaller first coordinate. Reverse the descent using
\(5+2\sqrt6=(\sqrt3+\sqrt2)^2\).

For odd \(m=2n+1\), write
\((\sqrt3+\sqrt2)^m=A_m\sqrt3+B_m\sqrt2\).
The binomial expansion modulo three gives
\(A_m\equiv m\,2^{(m-1)/2}\pmod3\).
If \(A_m\) is a positive power of three with \(m>1\),
it exceeds one and hence \(3\mid m\). Cubing the
expression with exponent \(j=m/3\) gives
\[
 A_m=3A_j(A_j^2+2B_j^2)
     =3A_j(2A_j-1)(2A_j+1).
\]
The last two factors are positive and coprime.
Since both divide a power of three, the smaller is one.
Then \(A_j=1\), so \(j=1\) by strict growth of the
first coordinate along the solutions. Thus \(m=3\)
and \(A_m=9\), giving \(t=5\). The case \(A=1\)
gives \(t=1\). This proof uses no classification of
the general Nagell–Ljunggren equation.

## Two blocks and the dyadic factors

At width \(2t\), if \(R_t\mid X\), the block sum is \(R_t\)
or \(2R_t\), because both blocks lie between zero and \(R_t\)
and the leading block is nonzero. In the second case both
blocks are all ones, so \(X=R_{2t}\) and \(X+R_{2t}=2X\)
cannot both be positive squares. In the first case the two
blocks are complementary, since per-column sums are at most
two and there are no carries. By the odd-part criterion
\(t\in\{1,2,5\}\). Set \(W\) equal to the leading block.
Then \(X=R_t(2W+1)\) with \(3^{t-1}\le W\le R_t\).
For \(t=1\), \(X=3\) is nonsquare.
For \(t=2\), \(X\) is 28 or 36, and 36 gives the nonsquare
shift 76. For \(t=5\), the only possible odd square values
of \(2W+1\) in \([163,243]\) are 169 and 225, and their
respective shifted quotients by \(R_t=121\) are 413 and
469, both nonsquares. Thus all complementary halves and,
more generally, all width-\(2t\) words divisible by \(R_t\)
are excluded.

For arbitrary \(N=2^s m\) with \(m\) odd, factor
\[
 R_N=R_m\prod_{i=0}^{s-1}(3^{2^i m}+1).
\]
The odd parts of these factors are pairwise coprime:
an odd prime dividing the \(i\)-th plus factor has
\(v_2(\operatorname{ord}_q(3))=i+1\), and a prime from
\(R_m\) has odd order. By the odd-part classification, every
plus factor except \(3^1+1\) supplies an odd prime of
odd valuation, as does \(R_m\) when \(m\notin\{1,5\}\).
Each such prime survives in \(D\), the reduced denominator
of \(B^2/(3^N-1)\), since if its entire odd power divided
\(B^2\) then the two squares' difference would have higher
valuation. In the layers \(i\ge1\), choose such a prime
with \(q\equiv2\pmod3\), which exists because the odd
part of the plus factor is 2 modulo 3.
The order already forces \(q\equiv1\pmod4\), so
quadratic reciprocity gives \((3/q)=-1\) and
\(v_2(q-1)=i+1\). This gives simultaneous constraints on
the prime allocations in every dyadic layer.

## The odd valuations detect the full width

For \(t\notin\{2,5\}\), the least common multiple of the
orders of 3 modulo the odd primes occurring to odd powers
in \(R_t\) is exactly \(t\). The empty least common multiple
is one. The proof concerns \(R_t\) alone.

For odd \(t>1\), let \(p\mid t\) be prime, \(u=t/p\), and
\[
 G=\frac{3^t-1}{3^u-1}=1+3^u+\cdots+3^{(p-1)u}.
\]
Suppose every odd prime of odd valuation in \(R_t\) divides
\(R_u\). Any prime of \(G\) not dividing \(R_u\) then has
even valuation because \(R_t=R_uG\). The only possible
common prime is \(p\), since \(G\equiv p\pmod{R_u}\).
If \(p\mid R_u\), it has valuation one in \(G\) by lifting
the exponent. Hence \(G\) is either a square or \(p\) times
a square with \(p\mid R_u\).

The \(p\)-times-square case is excluded by the odd-index
Jacobi argument in the repeated-word proof. It uses only
the geometric quotient and \(p\mid R_u\): choose an odd
index coprime to \(p\) that is a nonresidue modulo \(p\).
Its geometric quotient has Jacobi symbol one against
\(G\) by the odd-index identity, but the \(p\)-times-square
factorisation would make that symbol minus one.
The square case is possible only at \(3^u=3,p=5\)
by Ljunggren's square classification. Thus unless \(t=5\),
an odd-valuation prime \(q\mid R_t\) does not divide \(R_u\).
Its order divides \(t\) and not \(u\), so it contains the
full \(p\)-power in \(t\). Applying this for every \(p\mid t\)
gives the odd-width result.
[Bennett and Levin, Proposition 1](https://secure.math.ubc.ca/~bennett/BeLe-Mona-2015.pdf)

For \(t=2^s m\) with \(s\ge1\) and \(m\) odd, the top plus
factor supplies the full \(2^s\) by the dyadic argument
unless \(t=2\). The odd part \(m\) follows from the established
odd-width result for \(R_m\), whose odd valuations persist
in \(R_t\) by coprimality with the plus factors. The
case \(m=1\) needs no odd order. For \(m=5\), the prime
61 occurs once in \(3^5+1=4\cdot 61\) and has order
10, so it supplies the missing factor five.

## Consequences

For any representation \(R_N=Y^2-B^2\) with \(B>0\),
every odd-valuation odd prime in \(R_N\) survives in
the reduced denominator of \(B^2/(3^N-1)\).
Thus for \(N\notin\{2,5\}\) the order of 3 on the odd
radical of this denominator is exactly \(N\). This
deduction works for every difference-of-squares
representation of the repunit.

For the block-divisibility condition, these odd-valuation
primes of \(R_t\) must all divide \(r\). Consequently,
unless \(t=2,5\), the block width satisfies
\[
 t=
 \operatorname{lcm}_{\substack{q\mid \gcd(r,R_t)\\q\ {\rm odd\ prime}}}
 \operatorname{ord}_q(3)
 \ \mid\
 \operatorname{lcm}_{\substack{q\mid r\\q\ {\rm prime}\\ q\ne2,3}}
 \operatorname{ord}_q(3).
\]
The equality uses that all the orders in the middle
expression divide \(t\), and the selected odd-valuation
primes already supply \(t\).
This gives a finite, explicit list of possible block widths
from factoring \(r\). For \(r>1\) the least common multiple
is at most the product of the corresponding \(q-1\), so
\(t<r\) in these nonexceptional cases. If a prime \(p\)
divides \(t\), some order from a prime \(q\mid r\) is
divisible by \(p\), so \(q>p\). Thus the largest prime
factor of \(rt\) belongs entirely to \(r\). Moreover for each
\(2\le j\le v_2(t)\) there is a distinct \(q\mid r\) with
\(q\equiv2\pmod3\) and \(v_2(q-1)=j\). In particular,
a power-of-two block count permits only \(t=1,2,5\).
