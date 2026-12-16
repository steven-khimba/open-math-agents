# Algebraic variation in the 23 family

Put K=ℚ(√23), η=24+5√23, c=5+√23 and u_k=t_k+s_k√23=cη^k.
Write x_k=P₂₃(t_k). An intruder is a powerful integer Q strictly between
(x_k−2)² and x_k²−2 other than (x_k−1)². All indices start at zero.

## Eventual periodicity for a fixed equation

Let G(t,s,Q) be a polynomial over ℚ whose restriction to the Pell conic
t²−23s²=2 is nonzero. Assume the homogeneous abc radical consequence in
[torus.md](torus.md). Then the set of k for which some intruder satisfies
G(t_k,s_k,Q)=0 is eventually periodic. This concerns an arbitrary fixed
algebraic relation, not the set of all intruders. The proof does not give
an effective starting index.

### Reduction to a power map

Decompose the curve over the algebraic closure. Vertical components meet
only finitely many indices. If infinitely many triples lie on a particular
component, the component is defined over ℚ, since a distinct conjugate
would have only finitely many points in common. Discard its finitely many
singular points. On the smooth projective model, [Siegel's theorem](https://link.springer.com/article/10.1007/s00209-022-03030-7)
forces genus zero and at most two geometric places at infinity. Here one
uses integrality of all three coordinates. Over K the regular function
u=t+s√23 is a unit with inverse (t−s√23)/2, so the nonconstant u must
have precisely one zero and one pole, both at infinity. Each is K-rational
by uniqueness. On this genus-zero curve take a K-coordinate v with this
zero and pole, so u=Cv^m for some m≥1. This degree is at most deg_Q G
since s,t are rational functions of u over K. As Q has no other poles,
Q is a Laurent polynomial in v over K.

Choose a nonsingular rational point in the infinite subset, at index k₀.
Scale v to equal 1 there. Now C=cη^k₀ and conjugation over ℚ sends v to
v⁻¹ as a function, since it exchanges zero and pole and preserves the
basepoint. Therefore at rational points v has norm 1 and v^m=η^(k−k₀).
Both v and its inverse are algebraic integers by these equations. The
positive norm-one units of K are η^ℤ. Indeed the ring of integers is
ℤ[√23], and for y=1,2,3,4 none of 1+23y² is square, while y=5 gives
24². Dividing by powers of the least unit proves generation. Thus all
these indices have k=k₀+m l, v=±η^l, with a negative sign allowed only
for even m. Conversely each such v gives the same Pell point and rational
Q by conjugation. There are finitely many resulting branches.

### Why the remaining tests become periodic

Fix a sign. As l tends to infinity each required strict inequality and
the disequality excluding the middle square become constant in truth
value, by the leading Laurent coefficient or identical vanishing. Keep
only branches that eventually satisfy them. Split l=2h+j for j=0,1 and
write a+b√23=η^h. Thus v=±η^j(a+b√23)/(a−b√23).

Multiplying the substituted Laurent expression by (a²−23b²)^N, with N
its maximum absolute exponent, gives a homogeneous polynomial L(a,b)
over ℚ by conjugation. On this orbit the multiplier equals one. No factor
a²−23b² occurs because an extreme Laurent coefficient is nonzero. Write
L=C' ∏ J_i^e_i with primitive integral irreducible homogeneous forms J_i
and nonzero rational C'. A simple factor precludes infinitely many hits
by the binary-form argument in [torus.md](torus.md): outside fixed primes
its value must be powerful, whereas applying the radical bound to
J_i(a,b)(a²−23b²) contradicts this for unbounded coprime a,b.

Thus for a branch having infinitely many hits every e_i≥2. Write L=N₀/D
with integral polynomial N₀ and positive integer D. Except at a finite
set of primes dividing the numerator or denominator of C' or D, every
prime of a nonzero integral value already occurs at least twice.
For exceptional p test v_p(N₀)≥v_p(D) and v_p(N₀)≠v_p(D)+1 by reduction
modulo p^(v_p(D)+2). The vector (a,b) is purely periodic modulo this
fixed product because the unit matrix has determinant 1. This proves
eventual periodicity, including the case of a finite union of relations.

## Exact indices for the two known relations

For m=7,15 let Q_m(T) be the explicit intruder from [density.md](density.md).
Eliminate T by taking the resultant of P_m(T)−X and Q_m(T)−Q. This is a
polynomial in X,Q of Q-degree m. [cover_test.py](cover_test.py) computes
its discriminant in Q and checks by exact real-root counting that it has
no zeros for X≥P₂₃(5). The discriminants have degrees 36 and 196 respectively.
Thus at every X=x_k all m images are distinct. If a rational Q solves this
relation then the unique T above that Q is fixed by Galois, hence rational.

In fact T is integral. Its denominator is a power of 2 by the leading
coefficient of P_m. If v₂(T)<0, the odd-index recurrence shows
v₂(P_j(T))=j v₂(T)+(j−1)/2 for every positive odd j: the term
2(T²−1)P_j(T) has strictly smaller valuation than P_{j−2}(T).
This contradicts integral X. Also T>√2 by the real Chebyshev bound
on [−√2,√2] and the sign to its left. Since X²−2 is 23 times a square,
the identity P_m(T)²−2=(T²−2) U_{m−1}(T/√2)² gives T²−2=23s² for
rational s, necessarily integral by squarefreeness of 23. Take s>0.
Then T,s are odd and (T+s√23)/c is an integral norm-one unit. Consequently
T=P_{2r+1}(5) for r≥0. Composition and strict growth give

    m(2r+1) = 23(2k+1).

Conversely if m divides 2k+1, the corresponding T gives the verified
intruder. Thus these two algebraic relations account for exactly 21 of
105 residue classes, including all their algebraic branches. This says
nothing about intruders satisfying neither relation.

## Limitation

No fixed G is known to capture all possible intruders. The unconstrained
equation Q=A²B³ has two additional integer variables and does not give a
nonzero relation in t,s,Q by elimination. In particular eventual periodicity
cannot be transferred to an infinite union by taking a common period.

## If only one of the two integer factors obeys an equation

Write Q=A²B³ using positive integers. Here B need not be squarefree.
Suppose along infinitely many hits a fixed nonzero relation on the Pell
conic holds for A alone, or holds for B alone with B tending to infinity.
The same is true if the relation is on a nonconstant rational function
of the constrained factor alone, by clearing denominators where defined.

Then, apart from finitely many hits, Q itself belongs to one of finitely
many Laurent formulas on the same degree-m covers as the constrained coordinate.
For the B case we mean the branches on which B tends to infinity, allowing
additional branches with constant B to be discarded. The following reduction
uses Siegel and the Subspace Theorem but does not itself require abc.

### Exponential approximation lemma

Let η=24+5√23. Suppose integers y_l have at most exponential growth on an
infinite set and are exponentially close to a fixed finite sum of algebraic
multiples of η^(j l/q), with j integral and q a positive integer. On each
class l=qn+i, all but finitely many y_l in the set agree with one of finitely
many Laurent polynomials in η^n with coefficients in K.

To see this, absorb the fixed shifts into the coefficients and take all
powers from −J to J including zero for some large enough J. Use a finite
Galois number field containing the coefficients and η. Apply the number-field
[Subspace Theorem](https://www.numdam.org/item/AST_2008__317__1_0.pdf)
to the vector (y_l, (η^(jn))_{−J≤j≤J}). At each infinite place take the
coordinate forms on the powers and one form subtracting the approximating sum
from the first coordinate. Choose the coefficients at each place by inverse
Galois transport of the desired complex coefficients, reversing the indices
when that embedding sends η to η⁻¹. This is possible since the field is normal,
and y_l is rational. The forms are independent and the product of the power
coordinates has absolute value one. At all finite places the maximum norm
is one since η is a unit. Thus the product of the forms at the infinite places
is exponentially small, and the projective height grows at most exponentially,
so the theorem applies with a fixed positive exponent (increase J to at least
one). See also [Corvaja and Zannier](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/2F6BB76838F610EB90B204764335ABCA/S0010437X02000258a.pdf/div-class-title-some-new-applications-of-the-subspace-theorem-div.pdf).
A proper subspace occurring infinitely often must give a linear equation
involving y_l since a nonzero Laurent polynomial has only finitely many zeros.
The coefficients in the resulting expression can be taken in K by solving
at distinct η^n using the Vandermonde matrix. This proves the lemma.

### Applying the lemma and descending to the original cover

The Siegel argument applied to the constrained coordinate gives finitely many
branches with v=η^l, k=k₀+ml (absorb the possible sign into the coefficients).
The given coordinate is Laurent in v. Write X(v) for x_k, with leading
growth v^(23m). If B is given and unbounded, write B asymptotic to c v^b
with b≥1. Then

    |A − X B^(−3/2)| < 2 B^(−3/2).

The function on the right of the subtraction has at infinity a convergent
Laurent expansion in v^(1/2), with algebraic coefficients, and its exponents
all agree modulo 1. Keeping the nonnegative powers gives the exponentially
accurate approximation needed above. If instead A is given, possibly constant,
the mean-value theorem on [(X−2)²,X²] yields

    |B − (X/A)^(2/3)| ≪ A^(−2/3) X^(−1/3).

Here the expansion has powers of v^(1/3), again in one congruence class
modulo 1. The height bound is immediate from Q<X².

For q=2 or 3 respectively put l=qn+i. The unknown integer now agrees on
an infinite subsequence with a Laurent polynomial Y in η^n. Since the values
are rational, coefficient conjugation followed by reversing exponents fixes
Y identically. Its nonnegative exponents must match those of the approximating
sum, since the error tends to zero. Consequently all its nonnegative exponents
are in the same class modulo q. For q=2 the negative ones are automatically
in that class as well. For q=3 there is a possible exception:
write A asymptotic to c v^a, and let L=(46m−2a)/3, the leading exponent of
the B approximation. If L is not integral, conjugation puts the negative exponents in the opposite residue class. The following restriction then applies.

Write Y=Y₊+Y₋ with strictly positive and strictly negative powers, assuming
L is nonintegral. There is no constant coefficient and the two pieces are
conjugate reversals. In A²Y³ the cross term 3A²Y₊²Y₋ has exponents in a
nonzero residue class modulo 3 in the variable η^n, disjoint from all other
terms. Its leading exponent in units of v is 2a+2L−h where h is the smallest
positive exponent of Y in units of v. Since h≤L, this is at least 2a+L.
Since X²−A²Y³ is O(v^(23m)), we must have 2a+2L−h≤23m, and hence
2a+L≤23m. Write A=c v^a C(1/v), Y₊=e v^L D(1/v), with
C(0)=D(0)=1 and e>0. Here C,D are ordinary polynomials, with degrees
2a (by conjugate reversal) and L−h. We get

    deg C + deg D = 2a + L−h ≤ 23m−L < 23m.

Moreover A²Y₊³ must agree with the leading term of X² down to errors
of order v^(23m), since the mixed terms are at most that order and the
next term of X² is constant. In the variable z=1/v this says
C²D³ ≡ 1 mod z^(23m). Differentiate and cancel the units C D² at zero.
The polynomial 2C′D+3CD′ has degree <23m−1 and is divisible by
z^(23m−1), so is identically zero. Thus both polynomials are constant and a=0.

Now A is a positive constant, and Y₊ is a single monomial. In the variable
η^n its coefficient e′ is positive. Its cube equals the square of the
leading coefficient of X divided by A², so its conjugate is positive too.
Consequently Y₋ is positive for real positive η^n. This makes A²Y³
strictly larger than the leading term of X². But X=U+1/(2U), where
U=u_k^23/4096 is its growing monomial. Thus X²−2=U²−1+1/(4U²)<U²
for large k, a contradiction.

Hence in both cases Q descends to a Laurent expression in v on the original
cover, even if the argument used a finer residue class to obtain it. Its
coefficients lie in K after absorbing the shift i; equality on infinitely
many rational outputs implies conjugate reversal. In particular on the
original orbit (m=1), the [two-coordinate exclusion](torus-finish.md)
rules out any fixed rational formula in t,s for A, or for B tending to
infinity, conditional on abc. A constant B remains outside this result.
No conclusion for pairs A,B both free to vary follows from this argument.

### A uniform consequence for unrestricted intruders

Even without assuming abc, the square coefficient in the cube-free decomposition
must escape every bounded set along any unbounded sequence of hits. Indeed write
Q=A²B³ and absorb all cube factors of A into B, so A is cube-free. This is
possible by reducing the exponent of A modulo 3 at each prime, transferring
each cube to a square in B. For fixed A the preceding approximation argument
applies on the original orbit with a=0, m=1, L=46/3 nonintegral. It reaches
a contradiction without using the fixed-formula theorem. Hence each fixed A
occurs only finitely often. In particular any proposed infinite obstruction
must involve infinitely many different primes in this cube-free coefficient.

## Excluding zero or two odd roots on every cover

The degree-two argument in [torus.md](torus.md) admits a uniform simplification.
On a branch write v=η^l, absorb the sign, n=23m, C=(cη^k₀)^23/4096,
so x=Cv^n+C′v^(−n), CC′=1/2. For an infinite branch the monic polynomial

    W(v)=v^(2n) Q(v)/C²

has degree 4n and constant (C′/C)²=η^(−46(2k₀+1)). The coefficients at
distances 1 through n−1 from both ends vanish by the gap and conjugation.
As proved above under the homogeneous abc estimate, W=F²D³ with F,D monic
over K and D the squarefree product of odd-multiplicity roots. Its degree d
is even. This d is unchanged by the invertible projective substitution
used in [large-cores.md](large-cores.md).

If d=0 the gaps force Cv^(−n)F=Cv^n+a±C′v^(−n). This square root lies
in K at every index, with rational integral square. In the plus case a
must be rational since the alternative of zero trace cannot persist.
Then the only possible square is the excluded middle one. In the minus
case a must have zero trace since the irrational part of Cv^n−C′v^(−n)
is unbounded. Both this difference and the proposed positive square root
are then integer multiples of √23, by integrality of their squares.
Their positive separation is less than 2, impossible.

Suppose d=2 and write D=v²+bv+q, q≠0. Substitute v=√q Y and make all
factors monic. Write A for the new F of degree 2n−3, and h=b/√q.
The two gaps force, with g_j=[T^j](1+hT+T²)^(−3/2),

    A_(2n−3−j)=g_j,   A_j=A_0 g_j,   0≤j≤n−1.

The two overlapping indices imply g_(n−2)=A_0 g_(n−1) and the reverse
equation. Neither coefficient can vanish, by the recurrence in torus.md
and g_0=1. Hence A_0²=1 and the normalised W has constant 1. It follows
that q^(2n)=η^(−46(2k₀+1)).

But q is a square in K already, since F(0)² q³=(C′/C)². Thus q>0,
and its square root is a unit by the power equation. Every unit in K
has norm +1, since norm −1 would give a square congruent to −1 modulo
23. Hence q=η^(2j) for an integer j. Comparing exponents forces
2mj=−(2k₀+1), a parity contradiction.

Consequently any infinite algebraic intruder branch has d≥4. In particular
on a fixed degree-m cover its canonical squarefree cube factor grows at
least as x^(2/(23m)−o(1)). The dependence on m matters. This statement
does not bound the degrees of covers for arbitrary intruders.
