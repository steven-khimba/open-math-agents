# The exact carry across a partition of Fermat seed roots

Split the ordinary seed roots of a pure Fermat packet \(2^E+1\),
\(E=2^t\), into two nonempty groups. Write their products as
\[
 C=2^A+u,\qquad D=2^B-v,\qquad A=\lfloor\log_2 C\rfloor,\quad
 B=E-A.
\]
Both deviations \(u,v\) are positive odd integers. Indeed the root
products are proper odd divisors and \(2^A<C<2^{A+1}\) gives
\(2^{B-1}<D<2^B\). The lower exponent is at least \(t+2\) since both
products contain a Fermat seed prime. No charge or arity assumption
is needed for the identities. Put \(L=\max(A,B)\) and \(h=|A-B|\).

## Exact carry and discriminant

Expansion of \(CD=2^E+1\) gives
\(2^Bu-2^Av=uv+1\). Consequently there is a positive integer \(m\)
with the following formulas.

| Case | Exact carry | Exact quadratic |
|---|---|---|
| \(A\ge B\) | \(m=u-2^hv\) | \(mD=2^hv^2+1\) |
| \(B\ge A\) | \(m=2^hu-v\) | \(mC=2^hu^2+1\) |

Completing the square in either case gives
\[
 \boxed{\ Y^2=m2^{L+2}+m^2-2^{h+2}\ },
\]
where \(Y=2^{h+1}v+m\) in the first case and \(Y=2^{h+1}u-m\)
in the second. Its sign is immaterial. The even exponent \(h\) means
that the quadratic \(2^h w^2+1\) in the table is a primitive sum of
two squares. Thus every odd prime dividing \(m\) is 1 modulo 4.
Also
\[
 m\equiv1+2^h\pmod{2^{t+2}},\qquad
 m\equiv(-1)^A\pmod3 .
\]
For the first congruence, both seed products are 1 modulo \(2^{t+2}\),
so \(u\equiv1\) and \(v\equiv-1\). For the second, \(A,B\) have the
same parity and \(C,D\) are 1 and 2 modulo 3 in some order. Either
order gives the stated residue for \(u-v\), which equals that of
\(m\) because \(h\) is even.

The larger dyadic scale therefore has an unconditional square-root
separation from its bounding power of two. In fact both relative
errors satisfy, with absolute constants,
\[
 \frac{u}{2^A}\asymp\frac{v}{2^B}\asymp \sqrt m\,2^{-L/2}.
\]
For \(A\ge B\), the table and \(2^{B-1}<D<2^B\) give
\(v/2^B\asymp\sqrt m\,2^{-A/2}\), and
\(u=(2^Av+1)/D\) gives the other comparison. For \(B\ge A\) use
\(2^A<C<2^{A+1}\) and \(v=(2^Bu-1)/C\). In particular the signed
absolute deviation on either side at scale \(L\) is at least a
constant times \(2^{L/2}\). This statement holds for grouped
products, even if neither factor is prime.

## The least congruence carry is absent in central splits

First suppose \(h>0\). The candidate \(m=2^h+1\) is impossible.
At that candidate the discriminant becomes
\[
 (Y-(2^h-1))(Y+(2^h-1))=(2^h+1)2^{L+2}.
\]
Use \(Y>0\). The two factors are positive even integers differing
by twice an odd integer, so one is divisible by \(2^{L+1}\). But
\(L-h=\min(A,B)\ge2\) and
\[
 Y+(2^h-1)\le 2\sqrt{(2^h+1)2^L}+2(2^h-1)<2^{L+1}.
\]
The final strict inequality follows from \(2^h+1\le(3/2)2^h\)
and \(h\le L-2\). This is a contradiction.

If \(0<h<t+2\), Fermat congruence and this elimination therefore give
\(m\ge 1+2^h+2^{t+2}\). If \(h\ge t+2\), the least possible carry
is 1. It is excluded when \(A\) is odd by the modulo-3 congruence.
If \(A\) is even, then \(L\) is even. For \(h<L/2\), the putative
square \(2^{L+2}-(2^{h+2}-1)\) for \(m=1\) lies strictly between
\((2^{L/2+1}-1)^2\) and \((2^{L/2+1})^2\). Thus
\[
 \boxed{\ h<L/2\quad\Longrightarrow\quad m\ge 2^{t+2}+1\ }
\]
for every nonempty partition. At \(h=0\), the least congruence
candidate \(m=2\) is impossible directly from the same discriminant,
which would give a pure power of 2 with odd exponent. The
[stronger exact balanced bound](fermat-multiple-signed-splits.md)
also applies to any grouped split in this case. Its Gaussian
factorization only needs the two factors to be coprime, which is
automatic from squarefree distinct seed roots. When the deviations
are not already below \(2^{E/2}/4\), the balanced large-deviation
conclusion is immediate; the congruence proof of the balanced lower
bound on \(m=u-v\) still applies via the square identity.

When \(D\) is a product of neutral root components with total
subtree dyadic valuation \(B\), it has exactly the indicated form
with positive \(v\), by ordinary cancellation in its components.
The gain of this group minus one is \(v/D\asymp\sqrt m2^{-L/2}\).
In a central split \(h<L/2\), this is at least a constant times
\(2^{t/2}2^{-L/2}\). If all its Mersenne leaves have exponents at least
\(K\), the [path gain bound](primitive-root-deficit-mass.md) instead
gives gain minus one \(O(2^{-K})\), so necessarily
\(K\le L/2-t/2+O(1)\). This applies to every such neutral subgroup
of a putative witness, not just to a charged root and its complement.

## Stronger central bounds under a carry squareclass hypothesis

Write \(m=\delta z^2\) with \(\delta\) squarefree, and
\(L=2a+e_0\) with \(e_0=0\) or 1. Set \(X_0=2^{a+1}\) and
\(\alpha=\sqrt{2^{e_0}\delta}\). The discriminant relation gives
\[
 \left|\alpha-\frac{|Y|}{X_0z}\right|
 \ll_\delta (m+2^h/m)2^{-L}.
\]
If the reduced fraction has denominator \(Q\), and the reduction
cancels a factor \(g\), then \(Q=X_0z/g\) and
\(|Q|_2\le g/X_0\). With the single prime 2 the weighted approximation
error multiplied by \(Q^{2+\epsilon}\) is consequently bounded by
\[
 O_\delta\bigl((m^2+2^h)2^{-L/2}Q^\epsilon\bigr).
\]
Fix \(\eta>0\) and a squareclass \(\delta\). When
\(h\le(1/2-\eta)L\), this excludes \(\log_2 m\le(1/4-\eta)L\)
for large \(L\), by
[Ridout's theorem](https://doi.org/10.1112/S0025579300001182).
One can pass to a fixed parity of \(L\). If the target is rational,
the corresponding leading term is a perfect square, and the same
size assumptions put the nonzero correction \(m^2-2^{h+2}\) below
the gap to the adjacent square. The correction cannot be zero:
for \(h>0\) the carry is odd; for \(h=0\) the zero value would be
\(m=2\), already excluded. Thus a fixed carry squareclass on
central splits forces \(m\ge2^{L/4-o(L)}\), and neutral group gain
minus one at least \(2^{-3L/8-o(L)}\).

If \(m\) is instead supported in a fixed finite set of primes, the
reduced denominator is smooth and the target has finitely many
possible squareclasses. The approximation exponent threshold
reduces to \(1+\epsilon\). Multiplying the error by
\(Q^{1+\epsilon}\) now gives
\[
 O_\delta\bigl((m^{3/2}+2^h/m^{1/2})2^{-L/2}Q^\epsilon\bigr).
\]
For central splits this excludes \(m\le2^{(1/3-\eta)L}\) for any
fixed \(\eta>0\). Hence under that extra smoothness hypothesis the
neutral gain minus one is at least \(2^{-L/3-o(L)}\). These
Diophantine refinements depend on fixed support or squareclass;
the exact carry elimination and congruence bounds above do not.
For imbalanced central splits, the [dyadic square-root argument](fermat-multiroot-dyadic-square-root.md)
gives an exponential carry lower bound without either hypothesis.

## A dyadic defect bound at every divisor scale

Let \(p>1\) be any proper divisor of \(2^E+1\), expressed as
\(p=2^B\pm r\) with \(r>0\) odd. If \(E=nB+s\),
\(0\le s<B\), direct reduction modulo \(p\) gives both
\[
 p\mid (\mp r)^n2^s+1,
 \qquad
 p\mid (\mp r)^{n+1}+2^{B-s}.
\]
For \(s>0\), when \(r\le2^{B-2}\) the second expression yields
\(r^{n+1}\ge p-2^{B-s}\ge2^{B-2}\). The expression cannot vanish:
that would equate an odd power of \(r\) in magnitude with a
positive power of 2 of exponent at least 1. For \(s=0\), the first
expression yields at least the same bound, and in fact uses exponent
\(n\). Its only possible zero is the positive signed residue \(r=1\)
with \(n\) odd. This would give a proper divisor \(2^B+1\) of the
Fermat seed with \(E/B\) odd, impossible when \(E=2^t\).
If \(r>2^{B-2}\), the desired bound is immediate. Thus at every
nontrivial scale \(B\le E\),
\[
 \log_2 r\ge\frac{B-2}{\lfloor E/B\rfloor+1}
              \ge\frac{B^2}{E+B}-2.
\]
In the nonzero case the first reduction also gives
\(\log_2r\ge(\log_2(p-1)-s)/n\), which can be stronger when \(s\)
is small. In particular a proper positive dyadic excess is never 1.
At a scale \(B\ge t+2\) it is at least \(2^{t+2}+1\), since the
product of any seed subset is \(1\pmod{2^{t+2}}\).

For neutral and complementary groups \(2^B-v\), \(2^A+u\), this
bounds both deviations simultaneously. If every leaf in the neutral
group has exponent at least \(K\), its relative gain excess is
\(O(2^{-K})\) by the path bound. The size of either signed deviation
is thus at most a fixed multiple of its scale times \(2^{-K}\),
up to the harmless case of a group nearly as large as the full seed.
When both \(A,B\) grow and \(K\le A+O(1)\) (forced already by the
positive integer excess), the exact relation gives
\[
 K\le\min\left(\frac{BE}{E+B},\frac{AE}{E+A}\right)+O(1).
\]
Indeed \(u/2^A=(1+2^{-E})\rho_D-1\), so its extra \(2^{-E}\)
is harmless. The square-root and congruence bounds above can be
stronger for balanced groups.

## A factor-two gain in the global root overhead

The same two reductions improve the overall dyadic budget for
individual components, including their charged components. For a
root \(p\), let its subtree span be \(B_p\), charge \(J_p\), and
\(A_0=q^{J_p}\). Put \(\Delta=A_0 2^{B_p}-p>0\). Ordinary
cancellation shows this is positive, and the subtree gain is below 2,
so \(p>A_0 2^{B_p-1}\). With \(E=nB_p+s\), we have
\[
 p\mid \Delta^n2^s+A_0^n,
 \qquad p\mid\Delta^{n+1}+A_0^{n+1}2^{B_p-s}.
\]
The odd coefficient \(A_0\) is bounded by the fixed total charge.
It follows uniformly that
\[
 \boxed{\ \log_2\Delta\ge \frac{B_p^2}{E+B_p}-O_{q,e}(1)\ }.
\]
To check this, write \(a=\log_2A_0\). If
\(B_p\le 2\sqrt{(a+1)E}\), the right-hand main term is bounded,
so there is nothing to prove. Otherwise \(na\le B_p/4\) and
\(A_0^n\le p/2\), for large \(E\). If the fixed term
\(A_0^{n+1}2^{B_p-s}\) in the second reduction is at most \(p/2\),
it gives \(\log_2\Delta\ge B_p/(n+1)-O(1)\). Otherwise it forces
\(s<na+2\), and the first reduction gives
\(\log_2\Delta\ge B_p/n-a-O(1)\). Both bounds imply the claim.
The case \(B_p>E\) is immediate from the budget \(B_p\le E+1\)
and \(p\le2^E+1\).

Let \(k_p=\log_2(r_p+1)\) for the smallest ordinary leaf \(r_p\) in
that component. The [uniform path cover](primitive-root-deficit-mass.md)
gives \(\log_2\Delta\le B_p-k_p+O_{q,e}(1)\), allowing charged leaves.
Thus for \(N\) ordinary seed roots and total dyadic sum
\(\sum_p B_p=E+O_{q,e}(1)\), Cauchy–Schwarz gives
\[
 \sum_p(B_p-k_p)
 \ge\sum_p\frac{B_p^2}{E+B_p}-O_{q,e}(N)
 \ge\frac{E}{N+1}-O_{q,e}(N).
\]
This doubles the main-term overhead in the earlier
[short-polynomial bound](fermat-unit-root-mass.md#aggregate-span-overhead-with-no-restriction-on-the-trees).
It holds across neutral and charged components without any leaf,
arity, or path-length cap.

## Separation between different equal-span splits

There is an exact interaction between the carries of different neutral
subsets, even if the subsets overlap. Let \(D_1,D_2\) be distinct
products of neutral root components with the same dyadic span
\(B\le E/2\), and write \(h=E-2B\). Their carries satisfy
\[
 m_i=\frac{2^E+1}{D_i}-2^{E-B+1}+2^hD_i.
\]
Set \(G=\gcd(D_1,D_2)\), \(A_i=D_i/G\), and
\(K=(2^E+1)/\operatorname{lcm}(D_1,D_2)\). Exact subtraction gives
\[
 m_1-m_2=(A_1-A_2)(2^hG-K).
\]
Here \(K>2^hG\) because \(D_1D_2<2^{2B}\), and
\(|A_1-A_2|\ge2^{t+2}\) because the two quotients are different
products of Fermat seed roots.

For disjoint groups \(G=1\), put \(L_0=2^{t+2}\). Then
\(K-2^h\ge L_0/2\). If \(h<t+2\), this follows from
\(K\ge L_0+1\). If \(h\ge t+2\), its difference is 1 modulo \(L_0\)
and cannot equal 1, since \(2^h+1\) is not a proper divisor of the
Fermat seed. So two disjoint groups have carries separated by
at least \(L_0^2/2\). The divisor-scale bound further gives
\(K-2^h\ge2^{h^2/(E+h)-2}\) when applicable, unless the signed
difference is already larger than the assumed near-dyadic regime.

For \(N\ge2\) disjoint neutral groups of common span \(B\), sorting
their carries gives \(m_i\gg(i-1)L_0^2\) for \(i\ge2\). The total
of their gain excesses is therefore
\(\gg N^{3/2}L_0 2^{-(E-B)/2}\), by the square-root law above. If
all their leaves have exponent at least \(K_0\), the disjoint path
cover bounds the same sum by \(O(2^{-K_0})\), giving the explicit
joint restriction
\[
 K_0\le (E-B)/2-(t+2)-\tfrac32\log_2N+O(1).
\]
This is a simultaneous constraint across subsets of roots. It does
not require that the neutral groups exhaust the full packet or that
any group contain only one root.
