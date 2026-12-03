# Unbounded defects for rational forests with a fixed prime palette

Let an infinite ordinary prime forest with unique suppliers have
rational total gain \(R=\alpha/\beta\). Allow every vertex to
supply binary and repeated factors from a fixed finite set of
primes. The total number of such odd factors may be infinite.
At a numerical cut, let \(Q\) be the product of the open ordinary
roots and \(W\) the product of all binary and repeated factors
supplied below the cut. Then the exact positive defects
\(d=\alpha Q-\beta W\) are at least \(Q^\eta\) at infinitely
many cuts for some \(\eta>0\). This holds regardless of whether
any ordinary root is permanent.

## A divisibility bound for smooth integers

Fix a finite prime palette and a real constant \(A>0\). For
positive smooth integers \(M,V>1\) with \(V\ll M^A\),
there are only finitely many pairs satisfying \(M-1\mid V+1\).
To prove this, use the rational S-unit pair \((M,-V)\). Its gcd
is \(M-1\), and its maximum logarithmic height is at most
\(\max(1,A)\log M+O(1)\). Thus the gcd is too large for
the bound in Corvaja–Zannier, Proposition 2, at any fixed
\(\epsilon<1/\max(1,A)\). The finitely many possible exceptions
and dependence relations account for all pairs. On a dependence
relation \(M^u=(-V)^v\), take \(u,v\) coprime. Both are positive
because both absolute values exceed one. Unique factorization
gives \(M=z^v\) and \(V=z^u\) for a positive integer \(z\). Now
\(z-1\mid M-1\mid V+1\), so \(z-1\mid2\). Thus only \(z=2,3\)
are possible on each relation. [Corvaja and Zannier, Proposition 2](https://arxiv.org/abs/math/0311030)

## A switch cannot be followed by two updates of the same arm

Suppose all sufficiently late defects are at most a fixed \(D\).
The [fixed-palette leaf and one-ray arguments](limiting-forest-defect-spikes.md#extensions-when-phantom-repeated-bases-receive-infinitely-many-copies)
give finitely many leaves and mergers, and at least two indefinitely
growing unary arms. Ignore initial updates of any arms that
eventually stop.

At the start of a run of one arm, let \(r\) be its old root,
\(T\) the product of the other roots, and \(C=\alpha T\). The run
begins immediately after a different arm was updated, so the
largest current label is among the spectators. In particular
\(r\le C\), and \(C\) tends to infinity at successive run starts.
For two steps at the beginning of a run, the exact recurrences are
\[
 M_1d_0=C+d_1,\qquad M_2d_1=C+d_2.
\]
If \(d_1\ne d_2\), their difference is a two-term inhomogeneous
S-unit equation with fixed coefficients after choosing the three
defects in \([1,D]\). These equations have only finitely many
solutions, so eventually \(d_1=d_2=e\). Then \(C=e(M_2-1)\).
[Evertse, Schlickewei and Schmidt, unit equations](https://annals.math.princeton.edu/2002/155-3/p04)

At the middle cut put \(y=M_1r-1\), and let \(W_1\) be its
numerator. Since \(Cy-\beta W_1=e\), the integer
\(V=\beta W_1/e\) satisfies
\[
           V+1=(M_2-1)y.
\]
Its palette may be enlarged by the primes in \(\beta\) and the
finite choices for \(e\). Moreover \(M_1\le C+D\), \(y\ll C^2\),
and \(M_2\asymp_D C\), so \(V\ll_D M_2^3\). The divisibility
bound excludes every sufficiently late run of length at least two.

## A return to a recently updated arm

The late numerical updates now always switch arms. Some arm is
updated twice in every block of \(m+1\) updates on \(m\) growing
arms. At the second update its root was set at most \(m\) steps
before. Each intervening update satisfies
\(y\le(\alpha+D)Q\) from the exact unary recurrence. With a fixed
number of roots this increases the largest root logarithm by
at most a fixed factor. Both labels involved in the switch thus
have at least a fixed positive fraction of the middle frontier's
logarithmic size. The [balanced-switch estimate](limiting-forest-defect-spikes.md#several-charged-paths-small-remainders-require-separated-heights)
excludes infinitely many such switches with bounded defects.

## The defects cannot have subpower size at every cut

Assume now \(d=Q^{o(1)}\) along the numerical cuts. In particular
\(W\asymp Q\) and \(d\le\sqrt Q\) eventually. At either a leaf or
a unary update, write \(M\) for its smooth multiplier and
\(Q'\) for the next frontier product. Then \(Q'\le MQ\) and the
exact recurrence gives \(M\le\alpha Q+d'\). It follows that
\(Q'\le \alpha Q^2+Q\sqrt{Q'}\), so \(Q'\ll Q^2\).

For any positive integers \(X,Y\), put \(G=\gcd(X,Y)\),
\(U=X/G\), \(V=Y/G\). If the factors of \(X\) and \(Y\) outside
the palette are bounded by \(B_X,B_Y\), the real forms
\(U-V,V\) and the finite-place coordinate forms give
\[
 |U-V|V\prod_{p\text{ in palette}}|UV|_p
 \le B_X B_Y\frac{|X-Y|}{X}.
\]
Indeed dividing by \(G\) contributes the factor
\(G_{\rm pal}^2/G^2\le1\). If \(Y/X\to1\), \(X\to\infty\),
and the right side is at most \(X^{-\epsilon}\) for a fixed
\(\epsilon>0\), the p-adic Subspace Theorem excludes infinitely
many unequal pairs. The primitive height is \(\ll X\), and each
of the finitely many rational lines has just one positive
primitive pair. [p-adic Subspace Theorem](https://doi.org/10.1515/crll.1976.288.86)

Apply this at a leaf with \(X=Md\) and \(Y=\beta W\), enlarging
the palette by the primes of \(\beta\). Their positive difference
is \(d+d'\). The product of the outside factors is at most
\(d\). Since \(Q'\ll Q^2\), the right side above is
\(Q^{-1+o(1)}\), so only finitely many leaves occur. Thus after
finitely many mergers only unary arms remain, and rationality
again excludes a single growing arm.

At a run start with two updates, use \(X=M_1d_0=C+d_1\) and
\(Y=M_2d_1=C+d_2\). The initial \(Q\ll C^2\) since \(r\le C\).
The next two frontier products are bounded by fixed powers
of \(C\), so \(d_0,d_1,d_2=C^{o(1)}\). The outside factors
are bounded by \(d_0,d_1\) and \(|X-Y|=|d_1-d_2|\). The
form estimate is \(C^{-1+o(1)}\), forcing \(d_1=d_2=e\)
eventually. In this case \(e\mid C\) and \(e\mid\beta W_1\).
Since \(T\) in \(C=\alpha T\) is squarefree and coprime to
\(W_1\), the divisor \(e\) is at most \(\alpha\operatorname{rad}(\beta)\).
So the previous S-unit divisibility bound applies with a fixed
palette and \(V\) bounded by a fixed power of \(M_2\).
It again forces all sufficiently late runs to have length one.

Finally an updated unary label \(y\) satisfies
\(y\ge \alpha Q/d-1=Q^{1-o(1)}\) from the exact recurrence,
where \(Q\) is the pre-update product. The logarithm of the
frontier product grows by at most a fixed factor per update
because \(Q'\ll Q^2\). In every block of \(m+1\) updates the
return to a recently updated arm therefore supplies a balanced
switch as before. Its three defects are \(Q_1^{o(1)}\) relative
to the middle frontier product \(Q_1\), so the balanced-switch
estimate excludes infinitely many of them. This contradicts
subpower growth at all cuts, proving the claimed power bound.

## An elementary bound when the remaining multipliers are dyadic

When only finitely many odd factors are supplied, absorb their
eventually constant product into \(\beta\), leaving \(W\) a power
of 2. At any pair of consecutive unary updates on a single arm,
let \(C=\alpha T\) as above, and let \(D\) be the largest of the
three defects across the updates. For large \(C\),
\(D\gg_\beta\sqrt C\). The pair can start anywhere in the run.

If \(D^2\ge C/(8\beta)\), this bound is immediate. Otherwise both
dyadic multipliers are at least \(C/D>D\). Their common smallest
power of 2 divides \(d_1-d_2\), forcing \(d_1=d_2=e\). Write the
second multiplier as \(M=2^\ell\); then \(C=e(M-1)\). Let
\(W_1=2^S\) and \(s\) be the residue of \(S\) in \([0,\ell)\).
The middle-cut defect gives
\[
       \beta2^s+e=n(M-1),\qquad n\ge1.
\]
Here \(e\le D<M/(8\beta)\) and \(n\le\beta+1\). Consequently
\(\beta 2^s\ge M/2\) for large \(M\). Also \(2^s\) divides
\(n+e\), so \(n+e\ge M/(2\beta)\). This contradicts
\(n+e\le\beta+1+M/(8\beta)\) for large \(M\).

## Bounded endpoints of a same-arm interval

Fix a defect bound \(D\) and a constant \(K\). Consider an
interval of unary updates on a single arm starting at its root
\(r\le C=\alpha T\), where \(T\) is the product of the spectators,
and with both endpoint defects at most \(D\). If the product \(A\)
of the intervening multipliers is at most \(C^K\), the starting
root \(r\) is bounded in terms of the fixed parameters. The
intermediate defects can be arbitrarily large. In particular,
intervals with a fixed maximum number of steps obey the
multiplicative bound with some \(K\): any defect above \(C\)
would strictly increase at every remaining step and could not
end at a defect at most \(D\). Thus every multiplier is at most
\(2C\) when \(C>D\).

Suppose instead such intervals have \(r\to\infty\). Write the
whole update as \(r\mapsto Ar-B\), with endpoint defects
\(d_0,d_1\). Then \(Ad_0-d_1=CB\) and
\(\beta W_0+d_0=Cr\). The pair of rational S-units
\[
       U=Ad_0/d_1,\qquad -V=-\beta W_0/d_0
\]
has maximum log height \(O_K(\log C)\). After enlarging the
palette by the prime factors of the bounded defects and fixed
coefficients, both \(U-1\) and \(V+1\) are divisible by the
part of \(C\) outside the palette. This part is \(\gg C\),
since the ordinary spectator product \(T\) is squarefree.
Corvaja–Zannier gives a dependence \(U=z^v,V=z^u\) with fixed
coprime positive \(u,v\) along an infinite subsequence and
\(z=P/L>1\) in lowest terms. Its denominator \(L\) is bounded
since \(U,V\) have bounded denominators.

The gcd of \(P^v-L^v\) and \(P^u+L^u\) is \(\gg C\).
It divides \(P^{\gcd(v,2u)}-L^{\gcd(v,2u)}\). For odd \(v\),
it therefore divides 2. Hence \(v\) is even and \(u\) odd.
In that case the gcd equals \(P+L\): after removing this factor,
the quotient \((P^u+L^u)/(P+L)\) is congruent to \(L^{u-1}\)
modulo \(P-L\), which is a unit. Thus \(P\gg C\), and
\(V\ll C^2\) forces \(u=1\).

Now \(U=V^v\) and \(v\) is even. The exact equality gives
\[
 d_0^{v}(Ad_0-d_1)=d_1\big((Cr-d_0)^v-d_0^v\big).
\]
The right side is divisible by \(Cr\). Since \(Ad_0-d_1=CB\),
the old prime \(r\) divides \(d_0^vB\), and so divides \(B\)
once \(r>D\). The larger endpoint label \(Ar-B\) would then
be composite. This proves the bounded-endpoint restriction.

## The endpoint defects may grow subpower

The restriction holds along any sequence with
\(d_0,d_1=C^{o(1)}\), \(A\le C^K\) and \(r\le C\). Apply the
moving gcd theorem to the smooth inputs \(A,W_*=\beta W_0\)
and the coprime linear polynomials \(d_0 X-d_1\), \(Y+d_0\).
Their gcd at the inputs is divisible by \(C\). Their coefficient
heights are \(o(\log C)\) and the maximum input height is comparable
to \(\log C\). On an infinite subsequence the two inputs lie
in a fixed proper subgroup with a translating parameter of height
\(o(\log C)\). This gives \(A^p/W_*^q=a/b\) with coprime positive
integers \(p,q\) fixed and \(a,b=C^{o(1)}\). Positivity of \(p,q\)
follows because both inputs have log size comparable to \(\log C\).
[Grieve and Wang, Theorem 1.2](https://arxiv.org/abs/1902.09109)

Reducing the character relation using the two cut congruences gives
\[
       C\mid b d_1^p-a d_0^p(-d_0)^q.
\]
The right side has size \(C^{o(1)}\), so it is zero. In particular
\(q\) is even and the relation becomes exactly \(U^p=V^q\) for
the normalized positive \(U,V\) above. Writing \(U=z^q,V=z^p\),
the same gcd proof now gives \(P\ge C^{1-o(1)}\) with denominator
\(L=C^{o(1)}\). Since \(V\ll C^2\) and \(p\) is odd, this still
forces \(p=1\). The binomial argument again proves \(r\mid d_0^q B\).
The ordinary prime \(r\) divides neither \(W_0\) nor the fixed
\(\beta\) once it is sufficiently large, so \(d_0=Cr-\beta W_0\)
is coprime to \(r\). The endpoint label is again composite.

For intervals of at most \(k\) updates it is enough to assume
that each endpoint defect is subpower in its own frontier product.
Indeed every intermediate defect is at most \(\max(C,d_1)\),
so \(A\le(2\max(C,d_1))^k\) and \(Q_1\ll C^2A\). If \(d_1>C\)
along a subsequence, \(d_1\le Q_1^\theta\) for any fixed sufficiently
small \(\theta>0\) would imply \(d_1^{1-k\theta}\ll C^{2\theta}\),
which is impossible. Thus \(A\) is polynomially bounded in
\(C\) and both endpoint defects are subpower in \(C\), as needed.

## Short intervals with a large shared frontier

The moving-gcd proof also allows arbitrary mergers, leaves, and
updates on several arms. Consider numerical intervals adding at
most \(k\) vertices. Write \(Q_0=TP\), with \(T\) the product of
the ordinary roots still present at the second endpoint and
\(P\) the product of the consumed roots. Suppose that a consumed
prime tends to infinity, and that \(T\ge Q_0^{1/3+\delta}\) for
a fixed \(\delta>0\). Then the two endpoint defects cannot both
be subpower in their respective frontier products.

To bound the growth inside such an interval, compare a numerical
cut with frontier \(Q\), its next cut with frontier \(Q'\), and
the final cut with frontier \(Q_1\), where \(Q\le Q'\le Q_1\).
If \(Q'\le (2Q)^{1/(1-\epsilon)}\) with \(\epsilon\le1/2\),
then \(Q'\ll Q^2\). Otherwise the final gain deficit is
\(d_1/(\beta Q_1)\le Q_1^{\epsilon-1}/\beta<1/(2\beta Q)\)
for late intervals. The current deficit is at least \(1/(\beta Q)\).
All remaining gains up to the final cut come from at most \(k\)
labels at least the next one \(y\), so their increase is
\(O_{R,k}(1/y)\). Therefore \(y\ll_{R,k}Q\), and in this case
also \(Q'\le yQ\ll Q^2\). Iterating bounds the final product by
a fixed power of \(Q_0\). The total smooth numerator multiplier
\(A\) is no larger than \(R Q_1/Q_0\) by the gain identity.

Put \(C=\alpha T\). The hypothesis gives \(P\le C^{2-\eta}\)
for some \(\eta>0\). Both \(A\) and \(Q_1\) are bounded by
fixed powers of \(C\). If \(P_1=Q_1/T\), the exact endpoint
identities are
\[
       Ad_0-d_1=C(AP-P_1),\qquad \beta W_0+d_0=CP.
\]
These are the same two congruences as before. In the moving-gcd
argument \(V=(CP-d_0)/d_0\ll C^{3-\eta}\), still forcing
the odd exponent \(p=1\) because \(z\ge C^{1-o(1)}\). The
binomial argument gives \(P\mid d_0^q(AP-P_1)\). A sufficiently
large consumed prime is coprime to \(d_0\), as it is coprime to
\(\beta W_0\). It then divides \(P_1\), contrary to unique
ordinary suppliers. This proves the claimed restriction on
short intervals with a large shared frontier.

## Comparing finite cuts without assuming containment

Take pairs of finite forests or cuts with the same rational
target \(R=\alpha/\beta\) and the same fixed prime palette. Their
numerator and squarefree ordinary frontier products are \(W_i,Q_i\)
and the positive defects are \(d_i=\alpha Q_i-\beta W_i\), for
\(i=0,1\). Suppose \(Q_0\to\infty\), \(Q_0\le Q_1\le Q_0^K\)
for fixed \(K\), and each defect is subpower in its frontier
product. If \(T=\gcd(Q_0,Q_1)\ge Q_0^{1/3+\delta}\) for fixed
\(\delta>0\), then eventually every prime in \(Q_0/T\) divides
the fixed \(\alpha\beta\). This comparison allows independently
constructed finite forests.

Put \(C=\alpha T\), \(P_i=Q_i/T\), and \(V_i=\beta W_i\).
Then \(C\mid V_i+d_i\), \(P_0\le C^{2-\eta}\) for some
fixed \(\eta>0\), and \(V_i\) have heights comparable to
\(\log C\). If infinitely many pairs violate the conclusion,
apply the moving gcd theorem to those pairs and the polynomials
\(X+d_0,Y+d_1\). As in the interval argument, the resulting
small-height character relation reduces modulo \(C\) to an
identity. Explicitly, \(V_0^m/V_1^n=a/b\) with coprime
positive \(m,n\) gives \(b(-d_0)^m=a(-d_1)^n\), since the
difference is divisible by \(C\) and is subpower in \(C\).
Thus \(m,n\) are both odd and
\((V_0/d_0)^m=(V_1/d_1)^n\).
[Grieve and Wang, Theorem 1.2](https://arxiv.org/abs/1902.09109)

Write \(V_0/d_0=(A/L)^n\) and \(V_1/d_1=(A/L)^m\) for
coprime positive integers \(A,L\). The two divisibilities give
\(C\mid d_0d_1\gcd(A^n+L^n,A^m+L^m)\). For coprime odd
\(m,n\), this gcd is \(A+L\): it divides \(A^2-L^2\), and
both quotients after removing \(A+L\) are coprime to \(A-L\).
Hence \(A\ge C^{1-o(1)}\), and \(L=C^{o(1)}\) because both
normalized units have subpower denominators. But
\(V_0/d_0\le CP_0\le C^{3-\eta}\), forcing \(n\le2\).
As \(n\) is odd, this gives \(n=1\) and
\(V_1/d_1=(V_0/d_0)^m\).

For any prime \(r\mid P_0\) with \(r\nmid\alpha\beta\), ordinary
primality and the fixed palette imply \(r\nmid V_0,V_1\).
The identity \(V_0+d_0=CP_0\) then gives
\(V_0/d_0\equiv-1\pmod r\). Its odd power is also \(-1\),
so \(r\nmid d_1\) and \(r\mid CP_1\). But \(P_0\) is coprime
to both \(T\) and \(P_1\), and \(r\nmid\alpha\), a contradiction.

This applies to a stabilized H2 limit whenever the limiting
gain remains rational and the repeated palette is fixed. It
controls the numerical cuts of that limiting forest. The
individual exact witnesses still need a mechanism connecting
their final cut defects to those numerical-cut defects.
In a stabilized family, each fixed numerical cut of the limit
occurs with the same roots, numerator and defect in all
sufficiently late members. Thus any fixed number of the
power-defect cuts transfer to the finite witnesses, at thresholds
chosen from the limiting forest.
