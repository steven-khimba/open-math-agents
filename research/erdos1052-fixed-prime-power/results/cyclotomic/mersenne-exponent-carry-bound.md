# Cyclic carries bound the nonunit gaps in a unary component

Let the binary exponent be a Mersenne prime \(a=2^t-1>3\). In a
charge-free unary component above 5 with root in the binary seed,
write \(2^k-1\) for the Mersenne leaf and \(b_i>1\) for the nonunit
gaps along its path to the root. Count a gap with exponent \(b\) when
the parent label is \(2^b\) times its child label minus 1. Then
\[
       \sum_i(b_i+1)\ \ge\ (1-k)\bmod t,
\]
where the right side is the least nonnegative representative.
The bound allows arbitrarily many unit gaps between the nonunit gaps.

Consequently, under the root cutoff \(K\le\alpha\sqrt{a\log a}\)
for fixed \(\alpha<1\) in the
[unary dispersion theorem](odd-prime-unary-affine-dispersion.md),
there are \(\gg_\alpha\sqrt{a/\log a}\) distinct unary components
with \(\sum_i(b_i+1)\gg_\alpha t\). In particular, if the nonunit
gaps in those components stay bounded, they must occur in numbers
growing at least proportionally to \(\log a\).

## The carry argument

Set \(D=(x-1)/2\) at label \(x\). Its leaf value is \(2^{k-1}-1\),
and a gap \(b\) sends \(D\) to \(2^bD+2^{b-1}-1\). Let \(B\) be
the sum of all gaps and \(T_i\) the sum of the gaps after the
nonunit gap \(b_i\). The root is congruent to 1 modulo \(a\), so
\[
2^{B+k-1}+\sum_i 2^{T_i+b_i-1}\equiv
2^B+\sum_i 2^{T_i}\pmod{2^t-1}.
\]
Write \(m\) for the number of nonunit gaps and
\(L=\sum_i(b_i-1)+2m\). If \(L\ge t\), the desired bound follows
immediately. Otherwise reduce all exponents modulo \(t\). On each
side repeatedly replace two bits at the same cyclic position by one
bit at the next position. This takes at most \(m\) carries per side
because a carry reduces the number of bits by one. The final bit
sets have fewer than \(t\) ones, so their representatives lie in
\([0,2^t-2]\). The congruence implies that the two sets coincide.

On the cycle of \(t\) positions, keep the forward edge traversed by
every carry on either side. For each nonunit gap also keep the
forward path of \(b_i-1\) edges from \(T_i\) to \(T_i+b_i-1\).
There are at most \(L<t\) retained edges. Every connected component
is a path or a singleton. Lift its bit positions to consecutive
integer exponents, increasing by one along every forward edge.
Carries now preserve exact integer sums within each component.
Because the final sets coincide, the original signed sum of powers
is zero there as well.

Within each component, every nonunit gap contributes a strictly
positive difference. Thus the component containing the positive
special bit \(B+k-1\) also contains the negative special bit \(B\).
The positive bit has lifted exponent at most the lifted exponent
of the negative bit, or its difference alone would be positive.
Their difference in the reverse direction is at most \(L\) and is
congruent to \(1-k\bmod t\). This proves the bound.

## Counting components with small total gaps

The dispersion theorem supplies \(\gg_\alpha K/\log K\) unary
components with distinct prime leaf exponents \(k\le K\). Since
\(t=\log_2(a+1)\) and \(t\) is prime, Brun–Titchmarsh bounds each
nonzero class of \(k\) modulo \(t\) by
\(2K/((t-1)\log(K/t))\). The zero class contains at most one prime.
If \(L<\delta t\), the bound admits at most \(\delta t+1\) classes.
The resulting upper count is \(O(\delta K/\log K)+o(K/\log K)\).
Choosing \(\delta>0\) sufficiently small in terms of \(\alpha\)
leaves the asserted number of components with \(L\ge\delta t\).
[Montgomery and Vaughan, The large sieve, Theorem 2](https://doi.org/10.1112/S0025579300004708)

## Large prime factors of a Mersenne number

The same argument applies when the prime binary exponent \(a\) is
a divisor of \(2^t-1\). Put \(h=(2^t-1)/a\), let \(s\) be the number
of ones in the binary expansion of \(h\), and let \(w\) be the
difference of its largest and smallest occupied positions. With
\(m\) nonunit gaps, the bound is
\[
 (1-k)\bmod t\ \le\ \sum_i(b_i-1)+(m+2)w+2((m+1)s-1).
\]
To see this, multiply both sides of the original congruence by
\(h\) and work modulo \(2^t-1\). Each side now starts with
\((m+1)s\) bits. For each ordinary gap retain the path from the
lowest position in its negative group of bits to the highest
position in its positive group. For each special group retain the
path of width \(w\) joining its bits. The right side bounds the
number of all these edges and the carry edges. If that number is
below \(t\), both normalized supports have fewer than \(t\) ones
and each ordinary gap still contributes a positive integer in its
lifted component. The two special groups must lie in the same
component, and the negative group starts at least as high as the
positive one. Their starting positions differ by \(1-k\bmod t\).

## Fermat-prime binary exponents

If the binary exponent is instead a Fermat prime \(a=2^t+1>5\),
write \(D=\sum_i(b_i+1)\). Then the circular distance from \(k-1\)
to 0 modulo \(2t\) is at most \(D+1\). The same counting argument
forces \(\gg_\alpha\sqrt{a/\log a}\) unary components with
\(D\gg_\alpha t\) under the dispersed cutoff. Here \(t\) is a power
of 2, so the modulus \(2t\) has totient \(t\).

For the proof, denote the two sums in the original congruence by
\(A\) and \(B'\). Multiply their difference by \(2^t-1\) and
work on a cyclic bit array of length \(2t\). The two sides are
\(2^t A+B'\) and \(A+2^t B'\), so either side is the antipodal
translate of the other. Mirror the carry schedule, taking at most
\(2m+1\) carries on each side. Their normalized supports coincide
as before whenever \(D+1<t\). If \(D+1\ge t\), the asserted distance
bound already holds.

Keep the carry edges and the two antipodal paths for each nonunit
gap. On projecting this graph to the cycle of length \(t\), there
are at most \(\sum_i(b_i-1)+2m+1=D+1\) edges. Every connected
component of the projected graph is a path or singleton. In the
original graph it lifts to two separate copies. Within either
copy, the signed sums cancel as integers with the lifted
exponents, just as in the Mersenne case.

Every nonunit gap is \(1\bmod4\) by the
[unary gap restriction](odd-prime-unary-affine-dispersion.md), so
each ordinary difference is divisible by 15 in the local lift.
A component containing one special bit must then contain a second
one. It cannot contain the antipodal copy of the same original
bit. The two special bits in the component must have opposite
signs, since no sum of two powers of 2 is 0 modulo 15. The opposite
signs from the two original groups occur at positions whose
difference is \(k-1\) modulo \(2t\), as the translate by \(t\) was
applied to either both or neither. Both lie in a path of length
at most \(D+1\). This proves the claimed distance bound.

If the special component contains ordinary gap pairs, let \(g\) be
the gcd of their \(b_i-1\). Its ordinary differences vanish modulo
\(2^g-1\), so \(g\) divides the lifted difference of the two special
exponents. If there are no ordinary pairs, that difference is zero.

More generally, suppose the prime binary exponent \(a\) divides
\(2^t+1\) with even \(t\). Let \(h=(2^t+1)/a\) have bit count
\(s\) and width \(w\), with width defined as for the Mersenne
cofactor. The distance modulo \(2t\) is bounded by
\[
       \sum_i(b_i-1)+(m+2)w+2(m+1)s-1.
\]
Multiply by \(h(2^t-1)\) and keep each group of \(h\)-bits
connected as in the other cofactor proof. Mirrored carries again
pay only once in the projected graph. An isolated special group
has nonzero residue modulo 3, since \(3\nmid h\) for even \(t\).
The two starting positions of any special groups in a lifted
component have the same parity, because both \(k-1\) and \(t\)
are even. Their unsigned values therefore have equal nonzero
residues modulo 3, requiring opposite signs in the local sum.
This gives the same distance conclusion with the enlarged budget.

## A single nonunit gap at a Fermat-prime exponent

If the chain has exactly one nonunit gap \(b\), then
\(b\ge t/2+1\). For \(b<t\), write \(h\) for the number of unit
gaps before it, \(u=h+b\), and \(s=b-1\). Strip the terminal
unit gaps from the congruence and obtain
\[
       2^{u+k-1}-2^u\equiv1-2^s\pmod{2^t+1}.
\]
Here \(4\le s\le t-2\). Reduce each power to a signed power with
exponent less than \(t\). The signed difference can equal
\(1-2^s\) only as an integer, since its next congruent positive
value \(2^t+2-2^s\) lies strictly between the two largest sums of
two reduced powers, and its next congruent negative value is
below \(-2^t\). The only signed representation is \(1-2^s\)
itself, since replacing the positive 1 with a negative 1 requires
the other term to have magnitude \(2^s-2\). Matching the two
terms in either order gives
\[
 (h,k-1)\equiv(-1,-s)\quad\text{or}\quad(t-b,s)\pmod{2t}.
\]

In both cases let \(d_0=2^{v_2(k-1)}=2^{v_2(s)}\le t/2\).
The label after \(j\) initial unit gaps is
\(1+2^{j+1}(2^{k-1}-1)\). Modulo \(2^{d_0}+1\) this is
\(1-2^{j+2}\), so \(j=2d_0-2\) would give a composite label
strictly larger than the modulus. Thus \(h\le2d_0-3<t\).
Only the second congruence is possible, with \(h=t-b\).
If \(d_0=t/2\), then \(s=t/2\). Otherwise \(d_0\le t/4\), and
\(t-b\le2d_0-3\) gives \(b\ge t/2+3\). This proves the bound
in both cases. Values \(b\ge t\) already satisfy it.

## Almost all the counted chains need at least two nonunit gaps

For either prime exponent \(a=2^t-1\) or \(a=2^t+1\), chains
with zero or one nonunit gap contribute \(o(K/\log K)\) to the
dispersed unary count. The size of the single gap can be arbitrary.

For the Mersenne case use the single-gap notation above. On the
\(t\)-cycle the congruence equates two sums of two powers. Their
integer representatives before carries are between 2 and \(2^t\),
so their difference has magnitude less than \(2^t-1\). Equality
of integers means equality of the two multisets of power positions.
Matching directly gives \(k\equiv1\pmod t\). Matching across
gives \(h\equiv-1\pmod t\), so \(h\ge t-1\). The same initial
unit-run obstruction gives \(h\le2d_0-3\); hence the power of 2
\(d_0\) is at least \((t+2)/2\). In the second case \(k\) is 1
modulo the smallest power of 2 at least \((t+2)/2\). Each is
a single class of modulus comparable to \(t\) and totient
comparable to \(t\).

For the Fermat case reduce \(s=b-1\) modulo \(2t\). If it is
neither 0 nor \(t\), its power reduces to \(\pm2^v\) with
\(4\le v\le t-4\), since \(4\mid s\). In either sign the
same two-term matching applies. Any different congruent integer
would have magnitude greater than \(3\cdot2^{t-2}\) but
different from \(2^t\), or would be outside \([-2^t,2^t]\).
The representation using \(-1\) also fails, since its other
term would have magnitude \(2^v\pm2\). Thus \(h=t-b\pmod{2t}\)
and \(k-1\equiv s\pmod{2t}\), with \(h\le2d_0-3<t\).
Now \(h+1\equiv t-s\pmod{2t}\), so \(d_0\mid h+1\) and
\(1\le h+1<2d_0\). This forces \(h+1=d_0\) and
\(k\equiv1+t-d_0\pmod{2t}\). These are \(O(\log t)\) classes.

If the Fermat residue \(s\) is 0, the congruence gives
\(k\equiv1\pmod{2t}\). If \(s=t\), the signed sum equals 2 as
an integer by the same range test. The signed representation
\(4-2\) would have exponent difference 1, impossible since
\(4\mid k-1\). The representation \(1+1\) gives
\(k\equiv1+t\pmod{2t}\). Pure unit chains also fall in the
class \(k\equiv1\) modulo the order of 2. Finally Brun–Titchmarsh
gives \(O(K\log t/(t\log K))\) prime leaf exponents across the
listed classes, which is \(o(K/\log K)\).

## Prime geometric sums

The argument also gives dispersion for odd prime binary exponents
of the form \(a=(2^{st}-1)/(2^t-1)\), with \(s\ge2\) fixed.
If \(D+2m+2<t\), the distance from \(k-1\) to 0 modulo \(st\)
is at most \(D+2m+2\). Multiply by \(2^t-1\) as before, now using
the cycle of length \(st\). Keep the ordinary gap edges and both
carry schedules, and include all translates of those edges by
multiples of \(t\). This is a lift of a graph on the \(t\)-cycle.
Each pair of ordinary gap paths projects to the same path.
Each carry schedule has at most \(2m+1\) edges. The projected
graph has at most \(D+2m+2\) edges and lifts to disjoint paths.
No lifted component contains both copies of a special bit. The modulus-15
argument again pairs opposite signs from different original
groups in the same layer. Their exponent difference is congruent
to \(k-1\) modulo \(st\), proving the claim.

Primality of \(a\) forces \(s\) to be prime by factorization of
the geometric sum. It also forces \(t\) to be a power of \(s\):
if a prime \(\ell\ne s\) divides \(t\), the cyclotomic polynomial
\(\Phi_s(X)\) properly divides \(\Phi_s(X^\ell)\) at
\(X=2^{t/\ell}\). Thus \(\varphi(st)=(s-1)t\) and \(t\asymp_s\log a\).
The same prime-class count shows that, under the dispersed cutoff,
\(\gg_{\alpha,s}\sqrt{a/\log a}\) unary components have
\(D\gg_{\alpha,s}t\).
