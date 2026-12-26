# A third of the primes must be simple when splits are scarce

**Conditional result for review.** Use the rational-point truncated
Vojta inequality of [SaturatedPaths](SaturatedPaths.md) for products
of lines and curves, including rational abc. The external proof and
applications have not been independently verified. Let m count the
odd primes of a unitary perfect n, U those occurring to exponent
one, k the odd primes with more than one supplier, counting 2 as
a possible supplier. Then for fixed η,ε>0,

    m ≤ (3+η) U + O_{η,ε}(2^(ε k)).                                 (1)

This gives the same count as the revised [Order10](Order10.md)
by a different curve argument, again without a number-field input. In particular k=O(log m) forces
U≥(1/3−o(1))m. The matching and prefix interpretations there
persist. The new ingredient is a prohibition on two consecutive
small squarefree parts, even at a branching vertex.

## A local lemma

Write D(x) for the squarefree part of x²+1, so x²+1=D(x)y².
For every δ>0 there exist c>0 and P₀ such that for distinct
odd primes p>P₀, q≥p^δ,

    q | p²+1   ⇒   max(D(p),D(q)) ≥ p^c.                            (2)

Suppose otherwise. Take a sequence with both D values of log
o(log p). Measure heights in units of log p. Write b for the
limiting log rate of q after extraction, so δ≤b≤2. The two
coordinates have to be algebraically dependent over the rationals.
Indeed on the product of lines marked at the poles and all zeros
of x(x²+1) in their respective coordinates, the log canonical
height has rate 2+2b. At the integer points the union of prime
supports costs at most

    log p + log rad(p²+1) + log rad(q²+1)
      ≤ (2+b+o(1)) log p,

since q is already counted, and rad(x²+1) ≤ √(D(x)(x²+1)).
The strictly positive gap gives a fixed proper exceptional set
by the stated height inequality with sufficiently small fixed
error. Pass to an irreducible curve containing infinitely many
of these points. Both projections are nonconstant.

Write f,g for the two coordinates on its smooth projective
normalisation C over the rationals. The lifted points are generic,
so C is geometrically integral (otherwise rational points would
lie in intersections of distinct conjugate components). As in
[Merge6](Merge6.md), the height rate per degree λ is positive.
Let B be the reduced union of the poles of f,g. By integrality
the truncated count of B is negligible. Mark also the reduced
set Z outside B of points at which f²+1 or g²+1 has odd order.

At all but a fixed finite set of primes these marked points
have disjoint reductions over the algebraic closure, and the
orders of the two functions at a specialising point are their
divisor orders times its local intersection multiplicity.
This follows by spreading out the smooth curve, the reduced
support of both divisors and the two maps after inverting
finitely many primes. A contact of multiplicity one with Z
therefore costs a prime dividing D(p)D(q). These primes have
negligible log weight. All remaining counted contacts cost at
most half their ordinary local height. Consequently the truncated
height inequality, with errors tending to zero, gives

    2 genus(C) − 2 + deg B + (deg Z)/2 ≤ 0.                          (3)

Here the sum of finite local heights of Z is at most its global
height plus O(1), by the lower bound at infinity. Since deg B≥1
we have genus zero, and the rational points give C ≅ ℙ¹ over ℚ.

If deg B=1 use a rational parameter with that pole at infinity.
Then f,g are polynomials. Each of f²+1 and g²+1 has at least
two distinct odd-multiplicity zeros. Indeed with none it would
be a square over the algebraic closure, impossible by factoring
the difference of the two squares, and the number is even.
By (3) the two pairs coincide. Their ratio is thus a square in
ℚ(C) by factorisation over ℚ and the square ratio of leading
coefficients.

If deg B=2 then Z is empty. Neither function squared plus one
can vanish at a point of B. For two rational poles this follows
from the absence of rational square roots of −1, and for conjugate
poles each nonconstant coordinate has poles at both. Thus both
functions squared plus one are squares up to rational constants,
say f²+1=A R² and g²+1=B' S². The function f+√A R on the
geometric curve is a nonconstant unit away from B with inverse
−f+√A R. Its divisor is a nonzero multiple of the difference
of the two poles. Galois interchanges those poles precisely
when it negates √A, since in that case the unit goes to its
negative inverse. The same holds with B' in place of A, so the
quadratic characters agree, including the trivial case. Again
(f²+1)/(g²+1) is a square over ℚ(C).

At the rational points this gives D(p)=D(q). If the common
label is greater than two this contradicts the elementary
[negative Pell descent](PellSupply.md#parity-labels-and-negative-pell-descent).
Label two is impossible by [Order8](Order8.md#the-exceptional-pell-label),
since no odd factor of a label-two successor is the base of
another label-two row. Label one is impossible for positive p.
This proves (2).

## Applying the lemma to a forest

Use the repeated-row forest of [Order10](Order10.md). Put
S={2} together with the k open targets. Choose an integer J≥2.
Mark each repeated row X having a simple closed child or sending
at least c₀ log X bits to S. In the latter test use full valuation
weights. Also mark the bounded initial range X≤X₀. By Order10 (4)
the marked count a₀ satisfies

    a₀ ≤ U + O_{c₀,ε,X₀}(2^(ε k)).

Indeed without a simple closed child every factor outside S of
X+1 occurs at least twice. For an unmarked row X=p^e, all
remaining primes in X+1 are powers of exponent at least two,
and the S part Z_X is ≤X^c₀. By rational abc,

    (1−o(1))log X ≤ (1/e + 1/2 + c₀/2) log X + O(1).

Hence e=2 for small fixed c₀ and sufficiently large X₀.
Furthermore D(p) divides the product of Z_X and the odd-exponent
closed children bases. If these children have combined log full
height L, their contribution to the radical of X+1 is at most
L/3 instead of L/2. Repeating the inequality gives

    L ≤ (3c₀+o(1)) log X,       log D(p) ≤ (2c₀+o(1))log X.

All errors can be fixed smaller than c₀ by enlarging X₀.
If the number of repeated closed children is at most J, one
of them has height at least (log X)/(2J), by cancellation
of the S part. If this child were unmarked it would be q² with
q≥p^(1/(2J)), q<p, and both squarefree parts would be smaller
than p^(6c₀). Choose c₀<1/12 and 6c₀ strictly below the
constant of (2) at δ=1/(2J), then choose X₀ sufficiently large.
This is impossible. Each such unmarked row therefore selects a
marked child, and the selections are distinct by unique supply.

Write R for the number of repeated rows. The number of rows
with more than J repeated closed children is at most R/(J+1)
by counting their distinct children. Consequently

    R ≤ 2a₀ + R/(J+1),      m=U+R ≤ (3+2/J)U + O_{J,ε}(2^(ε k)).

This gives (1) by choosing J large. It applies without change
to prefixes by full power, since closed children are smaller.
As in Order10 one can replace k by the size of a maximum matching
from repeated rows without a simple closed child to open odd
targets. Unmatched marked rows of this kind have no open
recipient outside the matched targets, while matched rows add
at most the matching size to the count. The same argument after
erasing j targets replaces k by j plus the remaining matching
size. In particular U≤(1/3−δ)m forces a matching growing faster
than log m even after erasing O(log m) targets.

A positive density of simple rows remains possible. This is a
counting deduction, not an unrestricted finiteness argument.

## A stronger conclusion for each child outside label two

Assume p tends to infinity through odd primes with

    2 < D(p) = p^o(1),       q prime,       q | p²+1,       q≥p^δ

for fixed δ>0. For every fixed positive integer e,

    log rad(p(p²+1)(q^e+1)) = 2 log p + e log q + o(log p).          (4)

Thus the next shift has nearly full distinct prime weight outside
the entire preceding row. In particular for e=2 we get
log D(q) = (2+o(1))log q. This requires no condition on D(q).

In fact no fixed nonzero rational polynomial in p,q vanishes
infinitely often under these assumptions. Suppose one does and
form C as above. Apply (3) with only the odd zeros of f²+1
outside the pole set. If there are two poles then f²+1 has no
odd zeros, since any pole of g alone must be rational and
cannot be such a zero. So f²+1 is a fixed rational constant
times a square. This forces fixed D(p)>2, impossible by Pell
descent on distinct prime values.

In the one-pole case choose that pole at infinity. Let d=deg f.
The polynomial f²+1 has exactly two odd-multiplicity zeros by
(3). Hence it has at most d+1 distinct zeros. Its repeated
part divides f′, so it has at least d+1. Equality forces two
simple zeros and all others double, with f′ vanishing exactly
at the double zeros and simply there. In particular f′ has no
real root, so d is odd. With R the monic quadratic on the
simple zeros, comparison of leading coefficients gives

    d²(f²+1)=R (f′)²,       d² f = (R′/2) f′ + R f″.

Translate by the rational centre of R so R=T²+c. In the
second equation the even part of f would be a solution too.
If nonzero of degree h<d, its leading coefficient would give
d²=h². Thus f is odd about that centre and has a rational
linear factor. It is irreducible up to a scalar because it
takes prime values at rational arguments of bounded denominator
and unbounded absolute value. Bounded denominator follows from
the rational root theorem applied to f(T)−p. Any factorisation
with two positive degrees would give two growing numerators
with bounded denominators multiplying to a prime. Hence d=1.

Now g is a polynomial in f with rational coefficients. Since
q≥p^δ cannot divide the small D(p), it occurs at least twice
in p²+1. Thus q≤√(p²+1), forcing g linear as well. A linear
polynomial over ℚ is coprime to f²+1 here, so evaluated Bézout
and bounded denominators contradict q dividing p²+1. This
proves the independence assertion.

Finally use the same marked product as before, marking the
second coordinate at zero, infinity and the roots of x^e+1.
Its log canonical height is 2 log p + e log q + O(1). Since
q is already counted, the truncated inequality gives the lower
bound in (4). The reverse bound follows from the estimate on
rad(p²+1). For e=2 use rad(q²+1)² ≤ D(q)(q²+1).

[Finite checks](check_pell10.py) and [output](pell10.log) compare
5,598 prime pairs and test the forest arithmetic on known
examples and 8,784 synthetic marked forests. No unmarked unary
case occurred in the actual examples. The tests do not address
the uniform constants or the limiting geometry.

## Label two also satisfies (4)

Here the independence claim must allow q equal to the full Pell
companion. Suppose D(p)=2, write p²+1=2y² and assume p,q have
a fixed algebraic relation along an infinite subsequence. Use
the same normalisation with f,g as above. The one-pole argument
did not use D>2, so the two poles must be conjugate. We have
f²+1=2R² for a rational function R over ℚ by the same square
class argument and evaluation. Choose its sign so R=y on a
subsequence. Set K=ℚ(√2), ε=1+√2, t=f+√2 R. The poles are
defined over K by the character argument. The function t has
a zero of order d at one pole and pole of order d at the other,
where d=deg(f)/2. Over K choose a parameter V with these same
zero and pole of order one. Then t=cV^d for fixed c in K*.

At the rational points t=ε^m, where m tends to infinity through
odd primes by [Order8](Order8.md#the-exceptional-pell-label).
Pass to m≡r modulo d with gcd(r,d)=1. The values of
V/ε^((m−r)/d) have a fixed d-th power, so after restriction
and a fixed rescaling we have a parameter X with

    t=ε^r X^d,      X=ε^((m−r)/d) at the points,
    f=(t−1/t)/2,   R=(t+1/t)/(2√2).

The function g is Laurent in X. Its two pole orders are equal
by conjugation, say h, and h≤d by evaluating at X tending to
infinity and using q≤y. The polynomial

    X^(2d) + ε^(−2r)

is irreducible over K. Indeed a root generates i over K and
over K(i) it satisfies X^d=±i ε^(−r). The right hand side is
not an l-th power for any prime l|d. For odd l take the norm
to K. An l-th power giving ε^(−2r) is impossible since the units
of K are ±ε^ℤ. To recall the elementary argument, its integer
ring is ℤ[√2], and a positive unit between 1 and ε would have
coefficient of √2 strictly between zero and one by subtracting
its conjugate of absolute value equal to its reciprocal. For
l=2, r is odd and squaring x+iy with x,y∈K would force
2x²=±ε^(−r), impossible at one of the two real embeddings.
These tests suffice over a field containing i. Adjoin prime
roots one at a time. At each stage the norm of the current
radical to the initial field is the original element up to
sign by the previous irreducible binomial, so it cannot be
an l-th power for the next prime l. The sign is itself an
l-th power. For prime degree the assertion follows by taking
the norm of a hypothetical root of degree strictly below l
and using coprimality with l.

Now q divides y, so g and R have a common nonunit Laurent
factor over K. Otherwise evaluating a fixed Bézout identity
at the units X, after clearing fixed coefficient denominators,
would bound q. Irreducibility and h≤d imply g is proportional
to R. Their ratio is rational, and must be one: a fixed
numerator other than one cannot divide growing primes q, and
all prime factors of y tend to infinity by the order 4m
calculation of Order8. Thus q=y on this subsequence.

On the conic f²+1=2R² mark the two poles, the zeros of f and
R, and the zeros of R^e+1. In the parameter t their respective
degrees are 2,2,2,2e. The sets are disjoint and reduced: the
only finite critical values of R away from its poles are
±1/√2, occurring at the zeros of f. The log canonical degree
is 4+2e and the height per degree is (log p)/2+O(1). The
truncated count at the integral points is bounded above by
log rad(p(p²+1)(q^e+1))+O(1). This gives (4) also in this
case. Any sequence violating (4) would have a fixed algebraic
relation by the product argument, so this finishes the proof.

In particular for **all** odd primes p with D(p)=p^o(1),
all q≥p^δ dividing p²+1 and all fixed e, the prime support
of q^e+1 outside p(p²+1) costs e log q+o(log p). The statement
is uniform for e in fixed finite sets. It gives no such
uniformity for growing e or arbitrarily small children.
