# Simultaneously large incomparable shifts in a Fermat packet

Let the ordinary seed be \(F=2^E+1\), where \(E=2^t\ge32\), in a
pure Fermat matching forest. Suppose two incomparable ordinary vertices
have shifts
\[
 u+1=2^bK,\qquad v+1=2^cL,\qquad 3\le b\le c,
\]
with \(K,L\) positive odd integers. Then
\[
 \boxed{\ 2b+c\le E-3\ }. 
\]
The vertices may lie in the same seed component or in different
components. There is no bound on arity, leaf count, or total subtree
size. In particular two incomparable shifts that are both near half
the available dyadic budget are impossible. Nearly equal incomparable
shifts are bounded by one third of the budget, with a strict offset.

## The two-variable integer identity

If the vertices have a common seed root, take their lowest common
ancestor \(z\), and let \(x,y\) be its two children containing \(u,v\).
If they lie in different components take \(x,y\) to be their seed
roots. In either case absorbing the other branches into the affine
upper path maps gives
\[
 x=G_1 u-H_1=U2^b-T,\qquad y=G_2 v-H_2=V2^c-W,
\]
where \(U=G_1K\), \(V=G_2L\), \(T=G_1+H_1\), and \(W=G_2+H_2\).
Let \(a_i=v_2(G_i)\), \(\alpha=T/G_1\), \(\beta=W/G_2\). The offsets
\(T,W\) are odd, including the empty-path case \(G_i=1,H_i=0\).
Every upper path step is \(x\mapsto Mx-1\) with even \(M\ge2\),
so
\[
 1\le\alpha\le2-2^{-a_1},\qquad 1\le\beta\le2-2^{-a_2}.
\]
Indeed \(H_1/G_1\) is the sum of the reciprocals of the successive
prefix products of the step multipliers, taken from the lower
vertex upward. It is at most \(1-2^{-a_1}\). An empty path has
ratio exactly 1.

Let \(P\) denote the product of the other seed roots, excluding the
common root or the two separate ones, respectively. In the common
component case use [exact transport](fermat-exact-seed-transport.md)
\(2^E=A_z z-C_z\), and write \(z+1=M_zxy\). Put
\(\Lambda=A_zM_z\), \(Q=A_z+C_z\). Then \(P\mid\Lambda\) and
\(P\mid Q-1\), since \(C_z\equiv1\pmod P\). In the separate components
case put \(\Lambda=P\), \(Q=1\). In both cases
\[
 2^E=\Lambda xy-Q,
 \qquad 0<Q\le\Lambda.
\]
In the common component case \(C_z\le A_z\) and \(M_z\ge2\) give
this last inequality.

The constant \(Z=\Lambda TW-Q\) is strictly positive. In the
separate components case \(T,W\equiv7\pmod8\) because Fermat seed roots
are \(1\pmod8\). In the common component case equality would require
\(T=W=1\), \(M_z=2\), and \(C_z=A_z\). The last equality, by the
transport recursion, means \(P=1\) and every upper step above \(z\) is
pure unit. This makes \(z=2^n+1\) a prime for some \(n\ge2\). Such
\(n\) is a power of 2, and \(xy=(z+1)/2=2^{n-1}+1\). No positive odd
divisor of \(2^m+1\) is \(7\pmod8\). If \(m\) is even, all its prime
factors have order for 2 with 2-part at least 4, so they are 1 modulo
4. If \(m\) is odd, all its primes have quadratic character of
\(-2\) equal to 1, so they are 1 or 3 modulo 8. Both classes of
allowed residues are closed under products. This contradicts
\(x=u\equiv7\pmod8\) in the equality case.

Put \(q=v_2(\Lambda)\), which is at least 1 for a common component
and zero for separate components. Modulo powers of 2 the identity
gives
\[
 2^{q+\min(b+a_1,c+a_2)}\mid Z.
\]
The exponent is at most \(E\). Indeed \(xy-1>2^{b+a_1+c+a_2-1}\)
for \(b,c\ge3\), by the two affine lower bounds, and
\(2^E\ge\Lambda(xy-1)\). Therefore the two nonconstant cross terms
and \(2^E\) all vanish modulo the indicated power. Define
\[
 X=2^b,\quad h=c-b,\quad d=E-2b-c,\quad m=Z/X,\quad
 k=q+\min(b+a_1,c+a_2)-b.
\]
Then \(m\) is positive and \(2^k\mid m\). Always \(k\ge1\): in the
common component case \(q\ge1\), while in separate components both
upper paths are nonempty because genuine seed roots have shift
valuation 1.

## Size and complementary-factor bounds

The exact real bound used below is
\[
 m KL<\frac{2^d\alpha\beta}{\chi},\qquad
 \chi=\left(1-\frac{\alpha}{K2^b}\right)
       \left(1-\frac{\beta}{L2^c}\right)-\frac1{UV2^{b+c}}.
\]
It follows from \(Z<\Lambda TW\) and
\(\Lambda\le2^E/(xy-1)\). For \(b,c\ge3\) we have \(\chi>1/2\),
so \(mKL<8\cdot2^d\). In particular \(d\ge-1\).
If \(-1\le d\le2\), the [single shift half bound](fermat-half-span-transport.md)
gives \(c\le E/2-1\), and hence \(b\ge E/4\ge8\). In this range the
stronger uniform estimate \(\chi>63/64\) holds.

There is an exact complementary-factor congruence, useful for all
\(d\ge0\). Expand the whole seed as
\(F=A X^2-BX+C\). All three coefficients are multiples of \(P\), and
\(C-1=Xm\). Taking the next two carries gives
\[
 C=Xm+1,\qquad B=Xn+m,\qquad A=2^{h+d}X+n
\]
for an integer \(n\). Indeed \(2^{E-b}=AX-B+m\), and reducing
modulo \(X\) gives the second identity. Substituting it gives the
third. Eliminate \(X\) modulo \(P\) to obtain
\[
 P\mid m^2-n,\qquad P\mid mn-2^{h+d},\qquad
 \boxed{P\mid m^3-2^{h+d}}.
\]
The last difference is nonzero, because \(h+d=E-3b\) is not divisible
by 3. In particular
\[
 P<\max(2^{3d+9},2^{h+d}).
\]
This bounds the seed mass outside the one or two distinguished
components. For example, bounded imbalance \(h\) and bounded deficit
\(d\) force \(P=1\) at sufficiently large \(t\). Also, in the range
\(0\le d\le2\), whenever \(m\) is 2 or 4, the congruence forces
\(P=1\): an ordinary factor of \(P\) would have order \(2E\) for 2
and divide a difference of two distinct powers of 2 of exponent
less than \(2E\).

For separate components there is an even sharper rule: \(m\) cannot
be any power of 2, because \(C=PTW=mX+1\) would then be a number
\(2^n+1\) divisible by \(T\equiv7\pmod8\).

## Excluding deficits −1, 0, 1, and 2

For this small-deficit argument use \(mKL<(64/63)2^d\alpha\beta\),
with the upper path bounds above.

**Deficit −1.** The bound gives \(m=2\). Separate components are
excluded by the power-of-two rule, which does not need the carry
congruence. In a common component \(k=1\), so one path is empty.
Then \(\alpha\beta\le2\) gives \(m<2\), a contradiction.

**Deficit 0.** We have \(m=2\) or 4. Separate components are
excluded, and in a common component \(P=1\). A direct branch at the
full Fermat prime root is impossible, since no immediate child of
that root is 7 modulo 8. If \(m=2\), then \(k=1\) would force exactly
such a direct branch at the root. If \(m=4\), a direct branch would
also be impossible at a deeper LCA, because a direct branch gives
\(m<3\). Thus both paths are nonempty, \(k=2\), and the LCA must be
the full root with at least one upper path of dyadic cost 1. In that
branch \(x=2D u-1\) for odd \(D\). The prime \(x\) is a child of the
full Fermat root and hence 1 or 3 modulo 8. Since \(u\equiv-1\pmod8\),
this forces \(D\equiv3\pmod4\), giving \(T/G_1\le7/6\). The size
bound now gives \(m<3\), a contradiction.

**Deficit 1, separate components.** If \(k\ge3\), either \(k\ge4\)
already contradicts \(m\le8\), or \(k=3\) means one upper path has
cost at most 3, giving a ratio at most \(15/8\) and forcing \(m<8\).
If \(k=2\), one upper path has cost at most 2, giving a ratio at most
\(7/4\), so \(m<8\) and \(m=4\). If \(k=1\), a path has exactly one
unit step to a Fermat seed root. The root is 1 modulo 8, forcing the
odd multiplier \(D\equiv3\pmod4\) as above. Its ratio is then at
most \(7/6\), giving \(m=2\) or 4. Both powers of 2 are impossible.

**Deficit 1, common component.** If both paths are empty then
\(m=2\), \(P=1\), and \(k=1\) forces the LCA to be the full Fermat
root, which cannot have either immediate child 7 modulo 8.
If exactly one path is empty, the bound gives \(m=2\) or 4, so
\(P=1\). The case \(m=2\) again forces a direct branch at the full
root. For \(m=4\), we have \(k\le2\) and \(KL=1\). The LCA is then
one level below the full Fermat root. Write \(A_z=2R,C_z=2\), so
\(R\) contains the charge 3 from that root. The constant identity
gives \(R(M_zTW-1)=(m/2)X+1=2X+1\). But \(K=L=1\) makes \(u\) a
Mersenne prime and \(b\) odd, so \(3\nmid2X+1\), a contradiction.

If both paths are nonempty, \(k\ge2\). A value \(k\ge4\) is
impossible by \(m\le8\), and \(k=3\) gives an upper path of cost at
most 2, forcing \(m<8\). Thus \(k=2\), the LCA is the seed root and
one upper path has cost 1. Using its ratio at most \(3/2\) gives
\(mKL<7\), so \(m=4,KL=1,P=1\). At the full root the identity
now gives \(RTW=2X+1\) with \(3\mid R\), again impossible for odd
\(b\).

**Deficit 2.** The size bound gives \(mKL\le16\). If \(m\ge6\), then
\(KL=1\), making both shifts Mersenne prime exponents and thus odd.
But then \(d=E-2b-c\) would be odd. Hence \(m=2\) or 4. Separate
components are excluded, and the common component has \(P=1\).
The case \(m=2\) forces a direct branch at the full root. In the
case \(m=4\), parity excludes \(KL=1\), so \(KL=3\). A direct branch
would give \(mKL<9\), impossible. Both paths are then nonempty,
\(k=2\), the LCA is the full root, and one path has cost 1.
Its ratio is at most \(7/6\) by the root-child residue as above,
giving \(mKL<10\), again a contradiction.

The proof uses the full squarefree seed factorization and primality of
ordinary labels. In particular the Mersenne parity steps do not hold
for a mere finite residue sieve. All arguments concern incomparable
vertices. They leave comparable large shifts open.
