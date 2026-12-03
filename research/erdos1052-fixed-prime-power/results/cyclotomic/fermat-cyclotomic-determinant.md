# A cyclotomic determinant bound for Fermat root labels

Let \(E=2^t\) and \(1<r<2^E+1\) divide \(2^E+1\).
Suppose \(r\) has a signed dyadic expression
\[
  r=\sum_{i=1}^{m} c_i\,2^{e_i},
  \qquad c_i\in\mathbb Z,\quad e_i\ge0.
\]
Let \(d\mid E\) and let \(W\) be the length of a circular interval
containing the residues of all the \(e_i\) modulo \(d\).
Then
\[
  \log_2 r\le\frac{E}{d}
        \left(W+\log_2\sum_i |c_i|\right).
  \tag{1}
\]
If the associated polynomial degrees below are distinct
modulo \(E/d\), the \(\ell^1\) norm \(\sum_i|c_i|\) can be
replaced by the \(\ell^2\) norm \((\sum_i c_i^2)^{1/2}\).
No assumption is needed on the shape of the root's ordinary
descendant tree.

## The exact divisor step

Write \(N=E/d\). Increase all the exponents by a common
nonnegative shift \(a<d\) so that their remainders \(u_i\)
are in \([0,W]\). With \(e_i+a=d b_i+u_i\), set
\[
  P(X)=\sum_i c_i2^{u_i}X^{b_i},\qquad x=2^d.
\]
Thus \(P(x)=2^ar\), while \(x^N+1=2^E+1\).
Reduce \(P\) modulo \(X^N+1\), obtaining \(Q\) with integer
coefficients of degree below \(N\). The remainder is nonzero.
A zero remainder would give \(2^E+1\mid 2^ar\), impossible
since \(2^E+1\) is odd and \(r\) is a proper divisor.

Let \(M_Q\) be the matrix of multiplication by \(Q\) on
\(\mathbb Z[X]/(X^N+1)\) with the power basis
\(1,X,\ldots,X^{N-1}\). The row \((1,x,\ldots,x^{N-1})\)
annihilates \(M_Q\) modulo \(r\): evaluation at \(x\) is a
ring map modulo \(r\) and \(Q(x)\equiv0\bmod r\).
Multiplying the row identity by the adjugate yields
\(r\mid\det M_Q\), using that the first entry of the row is 1.

The determinant is nonzero because \(X^N+1\) is irreducible
over \(\mathbb Q\). When \(N\) is a power of two, its shift
\((X+1)^N+1\) is Eisenstein at 2. Each column of \(M_Q\) is
a signed cyclic permutation of the coefficient vector of
\(Q\). Hadamard's inequality gives
\[
 r\le|\det M_Q|\le\|Q\|_2^N.
\]
The bound \(\|Q\|_2\le2^W\sum_i|c_i|\) gives (1).
If the degrees \(b_i\) are distinct modulo \(N\), no two
terms combine in \(Q\), giving the stated \(\ell^2\) version.
The same determinant also bounds the product of any
pairwise coprime divisors certified by the same \(Q\).

For the classical factor \(641\mid 2^{32}+1\), take
\(d=8\) and \(Q(X)=2+5X\), so \(Q(2^8)=2\cdot641\).
The multiplication determinant modulo \(X^4+1\) is
\(2^4+5^4=641\), attaining the exact divisibility bound
before the norm estimate.

## A distance obstruction for long unit chains

Consider a neutral unit chain from a Mersenne leaf
\(2^k-1\) to a proper Fermat root \(r\). Set
\[
  g=\text{number of unit steps},\qquad
  D=g+1,\qquad B=k+g,\qquad d=2^{v_2(k-1)} .
\]
Then \(r=2^B-2^D+1\). Since \(B-D=k-1\), both nonconstant
exponents lie in one residue modulo \(d\). The smallest
circle interval for these residues and zero has length
\(w=\min_{j\in\mathbb Z}|D-jd|\). Thus (1) gives
\[
  w+\log_2 3\ \ge\ \frac{(B-1)d}{E}.
  \tag{2}
\]
Here \(B<E\) for a proper root, since \(r>2^{B-1}\) and
its complementary divisor is at least 3. In particular
\(d\le k-1<E\), so \(d\mid E\). When \(w=0\) the
three degrees are distinct modulo \(E/d\), improving the
constant \(\log_2 3\) in (2) to \(\tfrac12\log_2 3\).

The [initial unit-run bound](fresh-mersenne-constant-gap.md)
gives \(D+1\le 2d-1\). The
[short polynomial bound](short-polynomial-root-mass.md)
applied to \(X-(2^D-1)\) gives
\[
  B/2-2\le (E/B+1)(D+1).
\]
For \(B\ge8\), these imply \(d\ge B^2/(16E)\), using
\(B\le E\). Substituting into (2) gives
\[
  w+\log_2 3\ \ge\ \frac{B^3}{32E^2}.
  \tag{3}
\]
Thus unit-chain roots whose terminal position \(g+1\) is
within a bounded distance of a multiple of \(2^{v_2(k-1)}\)
have bit length \(O(E^{2/3})\). More generally if
\(B\ge E^\alpha\) for fixed \(\alpha>2/3\), that distance
must grow at least on the scale \(E^{3\alpha-2}\).
The conclusion uses the exact Fermat divisor relation in
addition to the order and local chain constraints.

The proof is independent of the number and shape of the
other root components. It leaves unit chains whose terminal
positions are far from those multiples and root labels with
less constrained signed exponents.

## A common lattice across many unit arms

There is a version for a branching subtree without any bound
on its number of unit arms. Fix one divisor \(d\) of \(E\).
Compress the bottom of the tree into \(m\) disjoint neutral
unit arms, each extending from a Mersenne leaf exponent
\(k_i\) to \(p_i=1+2^{D_i}(2^{k_i-1}-1)\). Assume
\(d\mid k_i-1\) for each arm. The initial unit-run bound
makes this automatic if every \(D_i\ge d\).
Above the arms retain the \(n\) vertices needed to connect
them to the root. A retained vertex has shift
\(2^{b_v}3^{j_v}\prod p_{\rm child}\). Set
\[
  W=\sum_i \operatorname{dist}(D_i,d\mathbb Z)
     +\sum_v \operatorname{dist}(b_v,d\mathbb Z),
  \qquad J=\sum_v j_v .
\]
Then every proper Fermat root of this form satisfies
\[
 \log_2 r\le\frac{E}{d}\bigl(W+n+(J+m)\log_2 3\bigr),
 \qquad
 \frac{d^2m(m+1)}{2E}
       \le W+n+(J+m)\log_2 3.
 \tag{4}
\]

To prove this, write each indicated shift or length as a
nonnegative multiple of \(d\) plus a signed offset of
minimum absolute value. With \(X=2^d\), an arm has the
polynomial \(1+2^\delta X^b(X^{(k_i-1)/d}-1)\), where
\(D_i=db+\delta\). Its coefficient \(\ell^1\) norm is
at most \(3\cdot2^{\max(\delta,0)}\).
At a retained vertex with \(b_v=da+\beta\) use
\(2^\beta3^{j_v}X^a\prod P_{\rm child}-1\).
The parent adds a factor of at most
\(2\cdot2^{\max(\beta,0)}3^{j_v}\) to the product of the
child norm bounds, each chosen at least 1. This gives
a dyadic-coefficient polynomial evaluating exactly to \(r\).
Multiplying by the product of \(2^{-\delta}\) and
\(2^{-\beta}\) for the negative offsets clears the
denominators. The resulting integer polynomial has norm
at most \(2^{W+n}3^{J+m}\). Reduction modulo \(X^{E/d}+1\)
does not increase its coefficient \(\ell^1\) norm.
The determinant argument then gives the first inequality.

Each vertex above the arms is at least the product of
its ordinary children. Also \(p_i>2^{k_i-1}\), and the
distinct \(k_i-1\) are positive multiples of \(d\).
It follows that \(\log_2 r\ge d\,m(m+1)/2\), giving the
second inequality. The same proof summed over disjoint
proper root components with common \(d\) applies (4) with
total values of \(W,n,J,m\), since their leaf exponents
remain distinct.

For example, above the arms one may allow only forks
with shifts of valuation 1. Then \(n\le m-1\) in each
component, and those vertices account for \(n\) of \(W\)
when \(d\ge2\). The average arm distance must be at least
\(d^2(m+1)/(2E)-O_e(1)\). Fixed-width alignment of the
arms is therefore impossible when \(d^2m/E\) tends to
infinity, even with no bound on the number of forks.

The left-kernel determinant step and the corresponding
common-root divisibility of a resultant are checked in
[Lean](FermatCyclotomicDeterminant.lean). A
[finite replay](check_fermat_aligned_unit_chains.py)
uses (2) to restrict the spans of candidates with
distance at most four, then tests exact divisibility.
It found no proper unit-chain divisor in this range
for heights \(2\le t\le18\). The replay uses the
unit-run length bound and the necessary Fermat order
condition and allows all candidates that pass the
compositeness screen for \(k\).
[Replay output](fermat-aligned-unit-chains.out)

### Logarithmic mass of aligned branching components

Take any collection of proper root components of the last
type with the same \(d\), where all arm distances are at
most \(w\) and all vertices above the arms are forks of
shift valuation 1. If \(m\) counts the arms across the
collection, there are at most \(m\) forks above them.
The total power of 3 spent there has exponent at most
\(e\). Hence for nonempty collections the norm budget
in (4) is at most \(C m\), with
\(C=w+2+(e+1)\log_2 3\). Summing (4) and using the
distinct leaf exponents gives both
\[
  m\le \frac{2CE}{d^2},
  \qquad
  \sum_r\log_2 r\le\frac{2C^2E^2}{d^3}.
\]
In particular such components carry \(o(E)\) logarithmic
mass if \(d^3/(EC^2)\to\infty\). For fixed arm tolerance
\(w\), this holds as soon as \(d/E^{1/3}\to\infty\).
This bound allows the root and fork counts to grow with
the packet.
