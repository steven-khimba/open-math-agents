# Neutral odd-support packets at \(4\mid A\) and \(\gcd(A,15)=1\)

Write \(Y=2^A\). In the cyclotomic packet notation of
[seed-packet-bounds.txt](seed-packet-bounds.txt), no odd-support packet
with \(4\mid A\) and \(\gcd(A,15)=1\) is neutral. Consequently,
for any admissible \(a=2^t m\) with \(t\ge2\) and (m) odd,
\[
  \Omega(m)\le e.
\]
If the fixed core supplies any of the \(q\)-charge, its spent
charge can be subtracted from the right-hand side.

## Mass bound for linear portions

A neutral packet has gain \(W\) in
\[
  (1+u)\left(1-\frac{u^3}{1-u^2}\right)\le W<1+u,
  \qquad u=1/Y.
\]
Use the proof of the linear-position bounds in
[neutral-prime-power-branching.md](neutral-prime-power-branching.md),
which depends on the supplier structure and these gain inequalities,
rather than on a prime-power seed. Every ordinary prime exceeds
\(Y\), and hence is 1 modulo 3. Every leaf is a Mersenne prime
\(2^{A+d}-1\) with (d) a positive odd integer. In the portion
of a path whose vertices have only one descending leaf, write
\(p=2^D Y-C\) with \(0<C<2^D\). The leaf is at position \(D=d\)
and subsequent positions have odd gaps. Put \(S=\sum 2^{-D}\)
over all these linear vertices, retaining multiplicity when
different paths mark the same position.

Each linear reciprocal exceeds \(2^{-D}/Y\), so (S<1).
The graph argument for the first merge bounds the total reciprocal
mass of nonlinear vertices by \(Bu^2\), with
\(B=512/1395<3/8\) for \(Y\ge16\). Hence
\[
 log W\le\frac{S}{Y-1}+Bu^2.
\]
The lower gain bound implies \(log W\ge u-u^2/2-2u^3\)
for \(u\le1/16\), using (log(1-v)ge-v/(1-v)).
Combining gives (S>1-2/Y), since
(1+1/2+B+2u<2).

## The first two linear paths cannot provide enough mass

The mandatory leaf at offset 1 makes (A+1) prime. The case \(A=4\)
is already excluded by the short Mersenne cap for \(A=4\) in
[the packet bounds](seed-packet-bounds.txt). Hence \(A\ge16\), and
\(\gcd(A,3)=1\) forces \(A\equiv1\bmod3\). The previously checked
residue \(A\equiv6\bmod10\) excludes \(A\equiv1\bmod5\), and
(A+1) prime excludes \(A\equiv4\bmod5\).

If there is no leaf at offset 3, all other offsets are at least 7,
since (A+5) is a proper multiple of 3. The first path must miss
a position \(k\le5\). Otherwise its position-5 prime would be
(32Y-31), a proper multiple of 13 because \(A\equiv4\bmod12\).
A first missed position has a preceding mark at (k-1).
The next gap is odd, so the first path has mass at most
\[
  1-2^{1-k}+\sum_{j\ge k+2}2^{-j}\le61/64.
\]
The other paths contribute at most \(1/48\), by summing \(2^{1-d}\)
over odd \(d\ge7\). The total is too small. Thus offset 3 occurs.
This excludes \(A\equiv2\bmod5\), since (A+3) would be composite.
The only remaining residue is \(A\equiv3\bmod5\). In particular
\(Y\equiv1\bmod5\). Offsets 5, 7 and 11 are impossible, since
(A+5,A+11) are proper multiples of 3 and (A+7) of 5.
The contribution from all paths other than the first two is at most
\[
  L=1/192-1/1024.
\]
This sums \(2^{1-d}\) over all odd \(d\ge9\), omitting \(d=11\).

At the first two leaves, the residues modulo 5 are respectively
1 and 2. On their linear paths an odd gap \(b\) maps residue
\(r\) to \(2^b r-1\bmod5\). From residue 2 the gap class 3 modulo 4
is forbidden. From residue 3 only that class is allowed, and
it keeps the residue 3. Every missing mark in the following table
gives the indicated upper bound, plus \(L\), contradicting
(S>1-2/Y).

| Forced mark | Upper masses of the first two paths if absent |
| --- | --- |
| First path at 2 | (5/8+1/4) |
| Second path at 4 | (13/16+17/128) |
| First path at 5 | (49/64+3/16+1/112) |
| First path at 6 | (401/512+3/16+1/112) |
| Second path at 7 | (63/64+1/448+1/1792) |

Indeed, after the first path marks at 2 it still has residue 1
and cannot also mark at 3, since the partial mass would already
reach 1. Its next mark is at least 5. The second leaf at 3 has
residue 2, so if it misses 4 its next is at least 8. When it
marks at 4 it moves to residue 3 and its future minimum gap is 3.
If the first path misses 5 its next mark after 2 is at least 7.
At 5 it moves to residue 2 and if it misses 6 its next is at
least 10. At 6 it moves to residue 3, so its following marks
begin at 9 and have gaps at least 3. If the second path misses 7
its next mark after 4 begins at 11.

With all seven initial positions occupied, both paths now have
residue 3. The first begins its remaining marks at or after 9
and the second at or after 10, each with gaps at least 3. Thus
\[
 S\le127/128+1/448+1/896+L
   =21499/21504<1-2/2^{16},
\]
again impossible. The exact numerical comparisons are in
[NeutralManyResidues.lean](NeutralManyResidues.lean).

## Prime-power consequence

For a prime-power divisor \(d=\ell^j\) of (m) with \(\ell\ne3,5\),
one has \(A=2^t\ell^{j-1}\), which meets the hypotheses for \(t\ge2\).
For \(\ell=3\), the forced predecessor chain already excludes
neutrality at \(t\ge2\). For \(\ell=5\), the exact two-path
complement obstruction excludes neutrality by the preceding note.
Hence every prime-power divisor of (m) charges, and these
distinct packets number \(\Omega(m)\).

If \(x=2^{2^t}>q^e\), every even-support packet also charges.
Thus one can count all divisor labels whose exponents at 3 and 5
are either zero or one, with arbitrary exponents elsewhere.
Their odd-support packets have \(A\) coprime to 15 and their
even-support packets charge by the dyadic bound. Therefore
\[
  2^{\#(\{3,5\}\cap\operatorname{primeFactors}(m))}
  \prod_{\ell\mid m,\ell\ne3,5}(1+v_\ell(m))
  \le e.
\]
Again one can subtract the core's spent charge from \(e\).

For \(t=1\) and \(q\ne5\) a related bound is
\(\Omega(m)\le e+1\). At the first power of any \(\ell\ge5\)
the \(A=2\) prime-power computation excludes neutrality.
At higher powers for \(\ell\ge7\) use the positive Aurifeuillean
quotient in [t1-aurifeuillean-limits.md](t1-aurifeuillean-limits.md).
Its normalization is at most
\[
  \frac{1+1/Y'+1/(2Y'^2)}{1-1/Y+1/(2Y^2)},\qquad
  Y\ge8,\quad Y'>Y^\ell.
\]
This is strictly below \(6/5\). A neutral gain would then be
greater than \(5/3\), impossible because the separate Fermat
packet containing 5 contributes at least \(6/5\). The prime
\(\ell=5\) cannot divide (m) when 5 is ordinary, by lifting at 5.
For \(\ell=3\), all but possibly the first power charge by its
previous ladder obstruction. This leaves at most one neutral
prime-power packet. If \(q=3\), the separate Fermat packet
spends one charge and improves the bound to \(\Omega(m)\le e\).
