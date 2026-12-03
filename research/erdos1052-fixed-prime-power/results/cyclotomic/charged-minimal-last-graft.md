# The last old-root graft in a short charged dyadic transition

Use the setting of [short transitions between minimal charged
cuts](charged-defect-minimal-cut-gaps.md). The cuts are taken after
all charged vertices and their existing suppliers. Suppose a short
transition survives its necessary conditions. It then misses one charge,
its start and end exponents have the form
\[
 s=ag<s'=\ell g<2s,\qquad
 g=\ell^{m-1},\qquad \ell\equiv1\pmod3,
 \qquad \ell\text{ prime},\quad m\ge2,
\]
with \(a\) odd and \(\ell\nmid a\). Let \(x=2^g\), \(\Delta=(\ell-a)g\),
and let \(B_i\) be the cumulative dyadic valuations on the unique new
path. Its last prime is
\[
 r=\frac{x^\ell+1}{x+1}.
\]
The persistent old terminal product is \(Q=(x+1)/3\). Divide each
unused terminal product \(Y_i\) by \(Q\) and put \(A_i=Y_i/Q\). These
products decrease by divisibility and run from
\(A_0=(x^a+1)/(x+1)\) to \(A_n=1\). The exact insertion ledger becomes
\[
 Z:=\frac{2^\Delta-1}{2^g+1}
   =\sum_i 2^{\Delta-B_i}A_i.
\]
The binary digits of \(Z\) comprise runs of \(g\) ones separated by runs
of \(g\) zeros, starting with ones at its least significant end.

## Location and primes of the last graft

At least one old root attaches strictly after the first step, as in the
original transition argument. Let \(j\ge2\) be the last step that
consumes any old roots, let \(R=A_{j-1}>1\), and write
\(B=B_{j-1}\), \(L=\Delta-B\). Before \(j\) the products \(A_i\) are
multiples of \(R\). At and after \(j\) they are 1, so that part of the
sum is exactly the lower \(L\) binary digits of \(Z\). The remaining
binary part gives the exact divisibility
\[
 R\mid\left\lfloor\frac{Z}{2^L}\right\rfloor
   =\left\lfloor\frac{2^B}{2^g+1}\right\rfloor.
\]
For the floor equality, the ratio on the left before taking the floor
is the ratio on the right minus \(2^{-L}/(2^g+1)\). The ratio on the
right is nonintegral with odd denominator dividing \(2^g+1\), so its
fractional part is at least \(1/(2^g+1)\).

All new valuations are odd. Consequently two consecutive 1 digits in
the lower suffix cannot be separated by a complete zero band of odd
length \(g\), which would give an even gap in the shifts. Therefore
\(L\le2g\), the last graft has shift valuation
\(b_j=L-\min(g,L)+1\), and all \(\min(g,L)-1\) remaining steps are
pure unit steps. In particular these are actual pure unit predecessors
of \(r\) in the sense that their labels are \(1+(r-1)/2^i\).

For an explicit constraint on graft primes write \(B=ug+v\) with
\(0\le v<g\). Polynomial division gives
\[
 \left\lfloor\frac{2^B}{x+1}\right\rfloor
 =2^v\frac{x^u-(-1)^u}{x+1}-\mathbf1_{u\text{ odd}}.
\]
If \(u\) is even and positive, each prime of \(R\) divides both
\(x^a+1\) and \(x^u-1\), hence divides \(x^{\gcd(a,u)}+1\). If
\(\gcd(a,u)=1\), this is impossible, since \(A_0\) and \(x+1\) have no
common ordinary prime. Indeed \(P_F=Q A_0\) is squarefree, and ordinary
3 is omitted. If \(u=1\), then \(R\mid2^v-1\), so the orders of 2 at
its prime divisors divide \(v<g\). These roots also divide
\(2^{s/\ell}+1\), since their even orders divide \(2s\) and have
\(\ell\)-valuation below that of \(s\).

In the band \(g<L\le2g\), the parity of \(b_j\) forces \(L\) odd, and
\(u=\ell-a-2\) is even. This band is impossible if
\(\gcd(a,\ell-2)=1\), by the preceding constraint.

## An actual prime obstruction when the target power is even

Suppose \(m\) is even. Put \(d=2^{v_2(\ell-1)}\) and \(M=2^d+1\).
Since \(m-1\) is odd, \(v_2(g-1)=v_2(\ell-1)\). Modulo \(M\) this
implies
\[
 x\equiv-2,\qquad x^{\ell-1}\equiv-1,
 \qquad r-1=\frac{x(x^{\ell-1}-1)}{x+1}\equiv-4.
\]
The second formal unit predecessor \(1+(r-1)/4\) is therefore a
proper multiple of \(M\). Properness follows from \(g\ge\ell>d\)
and \(r-1=x(x^{\ell-1}-1)/(x+1)\). This excludes \(L\ge3\), since
there would be at least two actual pure unit predecessors. If \(L=2\),
the first pure unit predecessor \(r_1=1+(r-1)/2\) is the last graft
vertex. Its shift \(r_1+1=2(1+(r-1)/4)\) is divisible by \(M\).
Every old terminal is coprime to \(M\), since \(x^a+1\equiv1-2^a\)
and each prime divisor of \(M\) has an even power-of-two order for 2,
which cannot divide odd \(a\). The actual preceding new prime in the
shift of \(r_1\) would then be divisible by the entire \(M\). It exceeds
\(2^s>M\) and cannot be prime. Thus **when \(m\) is even the last graft
is at the final vertex**, with valuation 1 and a nonempty old side.

This also bounds the primes on that last side for fixed \(\ell\).
They divide both
\[
 A_a(x)=\frac{x^a+1}{x+1},\qquad H(x)=x^\ell+x+2,
\]
the latter because each side prime divides \(r+1\). The polynomials
\(A_a\) and \(H\) have no common complex root. Every root \(z\) of
\(A_a\) lies on the unit circle and differs from \(-1\). The condition
\(z^\ell+z=-2\) would force both terms to equal \(-1\) by equality in
the triangle inequality. Hence the old side product divides the fixed
nonzero integer \(|\operatorname{Res}(A_a,H)|\), which is at most
\(4^{a-1}\) by the product formula for the resultant of a monic
polynomial. This integer bound is independent of \(g\).

It follows that in an exhausting chain, all sufficiently late short
transitions targeting an even power of a prime \(\ell\) from any fixed
finite set are impossible. There are finitely many possible \(a<\ell\)
and finitely many old root labels in the resultants. Every one of
those roots that has a supplier in the infinite forest is already
supplied once the cuts are sufficiently late.

## Other fixed bounds on the last pure suffix

The same resultant argument works whenever the last graft has bounded
\(L<g\), with
\[
 H_{\ell,L}(x)=x^\ell+(2^L-1)x+2^L.
\]
The last graft vertex is then \(1+(r-1)/2^{L-1}\), and its old side
primes divide its shift and hence \(H_{\ell,L}(x)\). The triangle
inequality again shows that the only possible common unit-circle root
is \(-1\), absent from \(A_a\). For instance, take a fixed prime
\(p\) with 2 primitive modulo \(p\). If \(r\not\equiv1\pmod p\), then
one of the first \(p-1\) formal unit predecessors of \(r\), including
\(r\) itself, vanishes modulo \(p\). Their labels exceed \(p\) for
large \(g\), so this gives a bounded \(L\). For \(5\le p<\ell\), the
condition \(p-1\nmid\ell-1\) suffices. The power
\(x=2^g\) has full order \(p-1\) since \(g\) is a power of
\(\ell>p\), so it cannot be \(-1\), and \(x^{\ell-1}\not\equiv1\).

The [checked primitive-prime set through 173](fresh-mersenne-constant-gap.md)
has least common multiple of its \(p-1\) equal to
\(18{,}697{,}125{,}202{,}856{,}100\). If \(\ell\) exceeds 173
and is at most that least common multiple, some \(p<\ell\) from
the set necessarily has \(p-1\nmid\ell-1\). For the possible prime
bases \(7\le\ell\le173\) with \(\ell\equiv1\pmod3\), this
condition is checked using \(p\) in \(\{5,11,19\}\). Ordered
by increasing \(\ell\), the checked pairs are
\[
 (7,5),(13,11),(19,5),(31,5),(37,11),(43,5),(61,19),(67,5),(73,11),
 (79,5),(97,11),(103,5),(109,11),(127,5),(139,5),(151,5),(157,11),(163,5).
\]
Consequently every sufficiently late short transition in an exhausting
chain has target prime base above that least common multiple, for both
parities of \(m\). The bounded suffix for each of the finitely many
smaller bases has finitely many possible resultant primes. This cutoff
is a finite obstruction, without a claim that the modulus set covers
all prime bases.
