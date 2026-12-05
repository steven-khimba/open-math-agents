# A dyadic offset bound for split binary layers

Let \(n\) be unitary perfect and \(a=v_2(n)=Qm\), with \(Q\)
a power of two and \(m\) odd. Fix \(d\mid m\), and put \(L=Qd\ge2\).
Select any nonempty set of simple seed roots of exact order \(2L\)
for 2. Let \(U\) be their product. Retain all their simple
descendants, stopping at repeated bases. Let \(k\) be the number of
retained rows, \(C\) their dyadic cost, \(T\) their odd transfer to
repeated bases, and \(P\) their smallest row. The same layer may have
arbitrarily many unselected simple or repeated seed factors.

Write \(E=2^C T-U\). Then
\[
 \max(\log_2 T,\log_2 E)
 \ \ge\ \frac{(\log_2 U-1)^2}{9L}.
 \tag{1}
\]
In particular, writing \(\gamma=(\log_2 U-1)^2/(9L)\), either the
selected trees send transfer \(T\ge2^\gamma\) or they contain a row
\(P\le 2kU\,2^{-\gamma}\). If \(\log_2 U\ge cL\) with \(c>0\)
fixed, the exponent \(\gamma\) grows linearly in \(L\). The estimate
allows arbitrary degree, depth and repeated receiving support.

## A modular approximation inequality

Let \(U>1\) divide \(2^L+1\), and suppose \(B2^b\equiv A\bmod U\),
where \(A\ne0\) and \(B>0\) are coprime integers, \(B\) is coprime to \(U\),
and \(b\) is a nonnegative integer. Assume \(|A|/B\) is not an integer
power of 2. Set \(H=\max(|A|,B)\) and \(h=\log_2 H\). Then, for any
positive integer \(M\),
\[
 \log_2 U\le 1+L/M+Mh. \tag{2}
\]
Indeed the \(M+1\) residues \(ib\bmod L\), \(0\le i\le M\), placed
in \(M\) equal half-open intervals yield integers \(1\le v\le M\)
and \(u\) with \(r=vb-uL\) and \(|r|\le L/M\).
As \(2^L\equiv-1\bmod U\),
\[
 A^v/B^v\equiv (-1)^u2^r\bmod U.
\]
Clearing the denominator and any negative power of 2 gives an
integer divisible by \(U\), of absolute value at most
\(2^{1+|r|}H^v\). This integer is nonzero. Its vanishing would
imply \((|A|/B)^v=2^r\), and prime valuations would make
\(|A|/B\) an integer power of 2. This proves (2).
For \(h\le L\), use \(M=\lceil\sqrt{L/h}\rceil\) to obtain
\(\log_2 U-1\le 2\sqrt{Lh}+h\le3\sqrt{Lh}\).
For \(h>L\), the same lower bound \(h\ge(\log_2 U-1)^2/(9L)\)
already follows from \(U\le2^L+1\).

## Applying the bound to the exact forest

Every selected root divides \(2^L+1\). Distinct simple seed
roots have disjoint descendant trees because each simple row
has exactly one supplier. Cancellation within the trees gives
\[
 \mathcal A=\prod_{q\text{ retained}}(1+1/q)=2^C T/U\in(1,2).
\]
Thus \(E=U(\mathcal A-1)\) is positive and odd. The transfer \(T\)
uses repeated primes only, so \(\gcd(U,T)=\gcd(E,T)=1\).
We apply (2) to \(B=T\), \(A=E\), \(b=C\).
The only dyadic possibility for \(E/T\), a reduced ratio of
odd integers, is \(E=T=1\). This would give \(U=2^C-1\).
For any prime divisor of \(U\), its exact order \(2L\) would then
divide \(C\), whereas \(2^{2L}-1>2^L+1\ge U\) for \(L\ge2\).
This rules out the exception and proves (1).

Finally, \(\log\mathcal A\le k/P\) in natural logarithms and
\(\mathcal A-1\le2\log\mathcal A\) since \(1<\mathcal A<2\).
Consequently \(E\le2kU/P\), giving the stated alternative.
For a single retained giant root, a small transfer forces a
descendant shorter in logarithmic height than its root by
\(\gamma-\log_2(2k)\). This can be used without knowing which
low-height prime will occur.

## The complementary factor constrains the smallest row

Suppose \(U<2^L+1\). Put \(V=(2^L+1)/U>1\).
The abundance condition \(1<2^C VT/(2^L+1)<2\) forces
\(C<L\). Indeed, \(C=L\) would require an odd integer \(VT\)
strictly between \(1+2^{-L}\) and \(2+2^{1-L}\), which is
impossible for \(L\ge2\). For \(C\ge L+1\) the upper bound
requires \(VT<1+2^{-L}\), contrary to \(V>1\).

Write \(s=L-C\ge1\) and \(J=VT-2^s\). The lower abundance
bound makes \(J\) a positive odd integer, and
\[
 \mathcal A-1=\frac{2^C J-1}{2^L+1}
 \ \ge\ \frac{2J}{5\cdot 2^s}.
\]
Thus
\[
 P\le\frac{5k\,2^s}{J}<\frac{5kVT}{J}.
\]
The bound also applies when the transfer \(T\) is large and
allows all factors of the complementary divisor, including
earlier cyclotomic layers.

If \(V\) contains a prime of exact order \(2L\), then \(J\ne1\):
the congruence \(2^s\equiv-1\bmod V\) would force
\(s\equiv L\bmod 2L\), although \(1\le s<L\). Therefore \(J\ge3\),
and applying (2) to \(2^s\equiv-J\bmod V\) gives
\[
 \log_2 J\ge \frac{(\log_2 V-1)^2}{9L},
 \qquad
 P<5kVT\,2^{-(\log_2 V-1)^2/(9L)}.
\]
At the initial layer \(d=1\) every prime of \(V\) has exact
order \(2L\), since \(L\) is a power of two. In any layer, when
the unselected complementary factor and the transfer both have
polylogarithmic logarithmic height, the bound already forces a
descendant of polylogarithmic logarithmic height, regardless of
the original retained factor's size.

## An exact test when the exponents align

Under the same order condition on all prime factors of \(U\),
put \(j=2L/\gcd(2L,b)\) for any \(b\ge1\). If \(U\mid 2^b+\delta\)
for an integer \(\delta\), then
\[
 U\mid\Phi_j(-\delta).
\]
For \(q^s\mid U\), the residue \(-\delta\) is \(2^b\bmod q^s\),
so its \(j\)-th power is 1 modulo \(q^s\), while its order modulo
\(q\) is exactly \(j\). In the factorisation of
\((-\delta)^j-1\), no \(\Phi_i(-\delta)\) with proper \(i\mid j\)
is divisible by \(q\). Thus the entire \(q^s\) divides
\(\Phi_j(-\delta)\), also when that cyclotomic value vanishes.
This second test is strongest for small \(j\). Inequality (2)
requires no exponent alignment.

The forest estimate does not control branches whose transfer
already exceeds \(2^\gamma\). It also gives a weaker restriction
when the selected input is spread across many small factors,
or when the selected rows already reach the required height.
