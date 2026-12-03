# Exact Fermat seed transport and a shallow high fork

Let \(r\) be an ordinary prime dividing \(2^E+1\), with \(E=2^t\),
and let \(P=(2^E+1)/r\) be its exact complement. Consider any
ordinary path from \(r\) downward in its supplier tree. Write its
labels as \(p_0=r,p_1,\ldots\), and at step \(i\) put
\[
 M_i=2^{b_i}3^{j_i}\prod_{c\text{ off the path at }p_i}c,
 \qquad p_i=M_i p_{i+1}-1.
\]
All side subtrees and arities are allowed. Set \(A_0=P,C_0=1\), and
recursively put \(A_{i+1}=A_iM_i\), \(C_{i+1}=C_i+A_i\). The exact
relation transported down the path is
\[
 2^E=A_i p_i-C_i.
\]
In particular at *every* vertex on the path, any immediate child
\(u\) satisfies
\[
 2^E\equiv-C_{i+1}\pmod u.
\]
The constant controlling these quadratic characters does not depend on
which immediate child is chosen. It bundles all the ancestors' side
products but needs no information below the current vertex.

For \(t\ge1\), the quantity on the right is a nonzero square modulo
\(u\). If the odd part of \(C_{i+1}\) is a square, then no child can
be \(7\pmod8\), because 2 is a square and \(-1\) a nonsquare at such
primes. In particular every folded child that is \(-1\) at three or
more bits of local precision is excluded. More generally if the odd
square class is a power \(3^v\), a \(7\pmod8\) child requires \(v\)
odd and the child neutral. This is quadratic reciprocity for
\(\bigl(\frac3u\bigr)=-\bigl(\frac u3\bigr)\) at \(u\equiv3\pmod4\).

There is also a limitation on exact power-of-two transport. Every
positive-depth \(C_i\) is \(1\pmod P\). If \(P>1\) and \(C_i=2^a\),
then every prime of \(P\) has order \(2E\) for 2, forcing \(2E\mid a\).
In particular a proper Fermat factor cannot yield a transported pure
dyadic constant \(2^a\) at a positive exponent \(a<E\). At a full
Fermat prime \(P=1\), exact transport sometimes does reach pure dyadic
constants and allows another reduction to a shifted seed.

## A high fork within the first two levels of a full Fermat prime

Assume \(r=2^E+1\) itself is prime, with odd \(t\ge5\). In a matching
forest for core \(3^e\), it has an actual fork at depth at most two
whose two ordinary children are each greater than \(2^{t/2}/16\).
This does not assume a bound on the number or size of other branches.

At the root, using \(E-1\equiv1\pmod3\), the shift is
\[
 r+1=2(2^{E-1}+1),\qquad
 \prod_{u\text{ ordinary child of }r}u=(2^{E-1}+1)/3.
\]
The latter product is odd and squarefree. Use the following elementary
dichotomy for any such product \((2^a+1)/3\) with odd \(a>3\) and
\(3\nmid a\).

- If \(a\) is prime, each ordinary prime divisor has exact order
  \(2a\) for 2. Its label is at least \(2a+1\). Thus either there is
  a fork with two children of this size or the ordinary shift is
  completely unary.
- If \(a\) is composite, take \(d=a/u\) where \(u\) is its smallest
  prime divisor. Then \(\sqrt a\le d\le a/5\), and split
  \(2^a+1=(2^d+1)V\). The first factor has exactly one factor of 3,
  and the quotient \(V\) has none. Their ordinary parts are disjoint
  squarefree products since the original shift is. They have binary
  logarithms at least \(d-\log_2 3\) and \(a-d-1\), respectively.
  Each therefore has a prime divisor at least \(d/8\) for \(d\ge4\).
  For this last bound, the elementary estimate
  \(\sum_{p\le x}\log_2p\le4x\) follows by bounding the product of
  primes in each dyadic interval with a central binomial coefficient.
  Thus a squarefree product of binary logarithm at least \(d/2\)
  has some prime at least \(d/8\).

Apply the dichotomy at \(a=E-1\). If there is no high fork there, the
root is completely unary and its single child is
\(p=(2^{E-1}+1)/3\). This prime is neutral. Its shift is
\(p+1=4(2^{E-3}+1)/3\), with ordinary prime product again of the same
type because \(E-3\equiv2\pmod3\). Apply the dichotomy at \(a=E-3\).
If again there is no high fork, this vertex is completely unary with
child \(q=(2^{E-3}+1)/3\), and
\[
 q+1=4(2^{E-5}+1)/3.
\]
Now \(E-5=3b\) with odd \(b\ge9\). The two factors
\(2^b+1\) and \(2^{2b}-2^b+1\) in \(2^{3b}+1\) have gcd dividing
3. The second has exactly one factor 3, and the 3-part of the first
is at most \(3b\) by lifting the exponent. After removing 3, both
still have binary logarithm at least \(b/3\). Squarefreeness and
\(\sum_{p\le x}\log_2p\le4x\) give a largest ordinary prime at least
\(b/12\) in each factor. They give a high fork at \(q\). In all cases
the threshold \(2^{t/2}/16\) follows from \(E\ge32\).

## Ordered-prime refinement for core \(3^{11}\)

For this core the verified odd-exponent restrictions say that every
admissible odd exponent is prime. In the original pure Fermat branch
at \(t\ge94\), every ordinary charged label other than the unique
charged seed root is below \(2^{95}\). See the
[fixed-core odd-lane summary](desk-limit-e11.txt) and
[pure Fermat charge cutoff](../scouting/fermat-e11-reserved-cuts.md).

Deleting the full Fermat prime \(r\) from the unitary-perfect balance
produces a witness at odd exponent \(E-1\) with the same core, using
\(r+1=2(2^{E-1}+1)\). Hence \(E-1\) is prime and all ordinary children
of \(r\) have primitive order \(2(E-1)\). If \(r\) is unary, its
child is \(p=(2^{E-1}+1)/3\). Deleting \(p\) from the derived witness
also gives an exact smaller odd witness at exponent \(E-3\) with the
same core, using \(3(p+1)=4(2^{E-3}+1)\). Therefore \(E-3\) is prime,
and all ordinary children of \(p\) have primitive order \(2(E-3)\).
If \(p\) were also unary, its unique child
\(q=(2^{E-3}+1)/3\) would be charged because \(E-3\equiv2\pmod3\).
For odd \(t\ge95\), that label is above \(2^{95}\), contrary to the
charge cutoff in the original pure Fermat witness. Thus at \(r\) or its first
child there are two ordinary children of size at least \(2E-5\).

This result applies to a prime full Fermat seed. It does not give the
same high-fork bound at an arbitrary proper prime factor of a
composite Fermat seed.

## Transported constants cannot stay smooth at a nondominant root

For each prefix we have \(1\le C_i\le A_i\). The upper bound follows
from \(C_0=1\le P\) and \(C_{i+1}=C_i+A_i\le2A_i\le A_{i+1}\).
Since \(p_i\ge3\), the exact relation then gives \(A_i\le2^{E-1}\).
For every positive-depth prefix \(C_i>1\) and
\[
 P\mid\gcd(2^{2E}-1,C_i-1),\qquad C_i\le2^{E-1}.
\]
Fix a finite set of rational primes containing 2. If the transported
constants have support within that fixed set, the two arguments
\(2^{2E}\) and \(C_i\) are positive integral \(S\)-units of logarithmic
height \(O(E)\). When \(C_i\) is not a pure power of 2 these two
\(S\)-units are multiplicatively independent. Corollary 1 of
[Corvaja and Zannier](https://arxiv.org/abs/math/0311030) bounds the
logarithm of their gcd of differences by \(o(E)\), uniformly for the
fixed prime set. Therefore \(\log_2P=o(E)\). The dependent case of a
pure power of 2 is already impossible for proper \(P\) by the exact
order argument above.

Equivalently, for any fixed \(\delta>0\), whenever
\(\log_2r\le(1-\delta)E\), every positive-depth transported constant
in its ordinary component has a prime divisor outside any prescribed
fixed finite set for all sufficiently large \(t\). There is no bound
on the length of the chosen path or on the number of its side
subtrees. At depth one this constrains \(P+1\) itself, independently
of how the root's ordinary shift factors. The conclusion depends on
the fixed prime set, as the gcd estimate does.

## High forks from transported norm factorizations

At any path vertex \(p_i\), let \(C=C_{i+1}\), let \(a=v_2(C)<E\),
and let \(D\) be the odd part of \(A_i\). Write \(C_{\mathrm{odd}}=C/2^a\) for the odd part of the current
transported constant. From
\(p_i+1=(2^E+C)/A_i\), the ordinary child product at \(p_i\) is exactly
\((2^{E-a}+C_{\mathrm{odd}})/(D3^{j_i})\). This integer is squarefree in a matching
forest.

Suppose \(C_{\mathrm{odd}}=y^m\) for an odd \(m>1\) dividing \(E-a\), and set
\(X=2^{(E-a)/m}\). The normalized numerator factors as
\[
 X^m+y^m=\prod_{d\mid m}\Phi_{2d}(X,y),
\]
where \(\Phi_{2d}(X,y)\) is the homogenized cyclotomic polynomial.
All factors are odd because \(X\) is even and \(y\) odd. The factor
at \(d=1\) is at least \(X\). For \(d>1\), every primitive \(2d\)-th
root \(\zeta\) differs from \(\pm1\) and
\[
 |X-y\zeta|\ge X|\sin\arg\zeta|\ge 2X/m.
\]
If \(X\ge m/2\), each whole factor is therefore at least \(2X/m\).
Allocate the denominator \(D3^{j_i}\) among these factors prime by
prime. Each residual factor then has binary logarithm at least
\[
 L=\frac{E-a}{m}-\log_2(m/2)-\log_2D-j_i\log_2 3.
\]
If \(L>0\), the residual factors are \(\tau(m)\) disjoint nonempty
ordinary-prime blocks, because their entire product is squarefree.
The elementary estimate \(\sum_{p\le x}\log_2p\le4x\) gives one
child of size at least \(L/4\) in every block.

There is a second norm condition with an even exponent. If
\(C_{\mathrm{odd}}=y^4\) and \(E-a\equiv2\pmod4\), put
\(X=2^{(E-a-2)/4}\). Sophie Germain's identity gives
\[
 2^{E-a}+C_{\mathrm{odd}}=(y^2-2yX+2X^2)(y^2+2yX+2X^2).
\]
Both odd factors are at least \(X^2\), by completing the square.
Allocating the denominator as before gives two distinct ordinary
children of size at least
\(( (E-a-2)/2-\log_2D-j_i\log_2 3)/4\) when this bound is positive.
These exact norm criteria apply at arbitrary depth to proper Fermat
factors as well as a prime full seed. They require a power structure
in the transported constant, which the seed equation alone has not
been shown to force.

## A global quadratic-character restriction

Assume the Fermat seed is squarefree, as it is in a matching forest.
Fix a finite set \(S\) of odd primes, and consider transported
constants whose squarefree odd part is supported on \(S\). Represent
that square class by its exponent vector \(v\) over \(\mathbb F_2\).
For every seed prime \(p\), let \(\chi_p\) be the row vector on \(S\)
encoding its Legendre signs. At large \(t\) no seed prime is in \(S\),
since every seed prime exceeds \(2^{t+2}\). The factor 2 can be omitted
from the character vectors because it is a square at all such primes.

If \(v\) occurs at any positive-depth transport below a seed root
\(r\), then \(C_i\equiv1\pmod p\) for every other seed prime \(p\).
Thus
\[
 \chi_p\cdot v=0\quad(p\ne r).
\]
In particular the evaluation vector of any class that is a nonsquare
at some seed prime is exactly the coordinate vector at \(r\). The
number of seed components at which such an exceptional class occurs
is therefore at most the rank of the full character matrix, hence at
most \(|S|\). This bound holds simultaneously for all the transported
constants in those components, with no bound on path length or arity.

If the character matrix has full column rank, then every transported
constant with square class supported on \(S\) below a nonexceptional
root has square odd part. At all such vertices the exact seed
character excludes negative folded children. The exceptional
components have negligible log mass if the largest seed root has
logarithm \(o(E)\), because there are only boundedly many. Full rank
is a hypothesis of this implication, and is not needed for the rank
bound itself.

A useful unconditional test is the Jacobi symbol of the class at
the entire seed. A fixed class \(v\) with Jacobi sign \(-1\) can occur
below at most one seed root, which must be the sole seed prime where
it is a nonsquare. A sign \(+1\) class can occur only if it is a square
at *all* seed primes, since it cannot have exactly one nonsquare.
For \(t\ge2\),
\[
 \left(\frac3{2^{2^t}+1}\right)
 =\left(\frac5{2^{2^t}+1}\right)
 =\left(\frac7{2^{2^t}+1}\right)=-1.
\]
Indeed quadratic reciprocity reduces these signs to the seed residues
2 modulo 3 and 5, and 3 or 5 modulo 7. Consequently among all seed
components, at most three can have transported odd squareclass in
\(\{3,5,7,105\}\) at any depth. Every other component forbids negative
folded children at vertices with odd squareclass in
\(\{1,3,5,7,105\}\), the non-square alternatives being excluded there.
Similarly squareclasses \(15,21,35\) in this basis can occur only when
split at every seed prime. For the basis \(S=\{3\}\), the rank is
unconditionally one. The only possible component supporting an odd
squareclass 3 is the uniquely charged seed component, if there is
one. With more than one charged seed prime, no such transported
constant occurs anywhere.
