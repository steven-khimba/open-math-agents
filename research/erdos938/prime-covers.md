# Prime-degree branches have just four odd roots

The [reflection continuation](prime-reflection.md) now excludes this final pattern.

Use the minimal parametrisation in [small-covers.md](small-covers.md),
with the same homogeneous binary radical hypothesis for the passage
from infinitely many powerful values to the factorisation. Suppose the
degree n over the actual norm-two conic is a prime p≥13, p≠23.

**Conclusion.** The odd-multiplicity part D has degree exactly four.
At every prime of K=ℚ(√23) over p the four roots reduce to distinct
units. The monic reduction H of D satisfies

    [Z^(p−1)] H^((p−1)/2) = 0.

In particular on such a fixed branch the canonical squarefree cube
factor b of a powerful intruder Q has size x^(2/p+o(1)). The local
argument below is unconditional given the factorisation and gaps.
It does not bound the degree of an arbitrary exceptional component.

## Reduction to groups

Write W=F²D³ monic of degree 4p with W(0) a unit. The coefficients at
distances 1 through p−1 from both ends vanish. We already know d=deg D
is even and at least four, and f=deg F=2p−3d/2. Count the roots of F,D
with respective weights 2,3, retaining repetitions. Newton's identities
give for Laurent polynomials supported on [1−p,p−1]

    Σ w_i U(r_i) = 4p [Z⁰]U.

All roots are units. Otherwise there are roots both inside and outside
the unit circle since their weighted product is a unit. Choose the
direction (reversing if necessary) with fewer than p outside roots
in FD, possible since f+d≤2p−2. Apply the [outside selector](small-covers.md#the-prime-23-forces-unit-roots)
with p in place of n. The first case gives an immediate contradiction.
In the second case the outside weight has valuation strictly greater
than that of 4p. This is impossible for a positive integer ≤4p<p².
This works also when p splits in K.

Group the roots by their distinct reductions. For each group interpolate
a polynomial of degree <f+d congruent to Z^(p−1) on its monic
factor of FD and to zero on all other factors. The coefficients are
integral by the unit resultants. Dividing by Z^(p−1) gives a selector
of allowed support. Thus each group has weight a_i p, with Σ a_i=4.
Let f_i,d_i be the counts there, 2f_i+3d_i=a_i p.

Work in an unramified extension splitting the reductions. This is
possible since p≠2,23. Each group's monic factors are defined there
by Hensel factorisation. Lift its centre to a unit β_i. The reverse
centred factors A,B, products of 1−(r−β_i)T in F,D respectively,
are 1 modulo p. Therefore the generating function of positive
centred moments

    −T(2A′/A+3B′/B)

has degree at most h_i=max(f_i,d_i) modulo p². So the group's
weighted evaluation modulo p² depends only on the Taylor coefficients
through order h_i at β_i. This works also for negative powers since
the centred roots have strictly positive valuation.

## At least two groups

Let g be the number of groups, t_i=h_i+1 and l=Σ t_i. Then l≤2p−2.
Here are the details. For group weights p,2p,3p the respective
maxima for t_i are (p−1)/2, p+1, (3p−1)/2, attained for minimal
d_i of 1,0,1. For p≥17 increasing any minimal d_i by at least two costs at
least three in its maximum since f_i drops by at least three and
d_i≤a_i p/3. For p=13 the loss for weight p is only two, which still
suffices. For weights 2p and 3p the loss remains at least three.
The partitions (3,1) and (2,1,1) require at least one such increase,
and (2,2) requires either two increases or one by at least four.
For that last case t_i≤max(p−5, floor(2p/3)+1)≤p−4.
The partition (1,1,1,1) gives the bound directly.
For p=13, explicitly, the respective upper bounds on l for
(3,1), (2,1,1), (2,2), (1,1,1,1) are 23,24,23,24.

If t_i≥p, choose a polynomial V of degree ≤p−2 so that

    U=Z^(1−p)(Z−β_i)^p V

vanishes to order t_i there and agrees with 1 to order t_j at every
other centre (difference divisible by the corresponding power).
This uses l−p≤p−2 conditions with unit resultants. Its constant
coefficient is divisible by p by the binomial theorem. But the
weighted sum is (4−a_i)p modulo p², a contradiction.

Thus every t_i<p. Form L=∏(Z−β_i)^t_i in the residue field.
Using its integral product lift, the moments of Z^(−j)L show
that L_j vanishes for l−p+1≤j≤p−1 within [0,l].
In particular l≥p, and L=A+Z^p B with deg A,deg B≤l−p.
The Wronskian A′B−AB′ equals L′B−LB′ and is divisible by the
product of the centre factors with exponents t_i−1. It is nonzero.
Otherwise A/B is constant since both degrees are less than p,
forcing a factor of multiplicity at least p in L. Its degree is
at most 2(l−p)−2 by cancellation of the highest possible term.
Consequently

    l−g ≤ 2(l−p)−2,    hence    2p+2−g ≤ l ≤ 2p−2.

This forces g=4 and equality. All four d_i must be 1. Thus d=4,
and the missing middle coefficient of L gives the displayed condition.

## Excluding a single group

Scale the variable by a unit lifting the centre and make W monic
again. The reduction is (Z−1)^(4p), and W(0)=1+pu for integral u.
Write w=1/(Z−1), t=w^p and S=(1+w)^p−t=1+pJ, where J has degree
p−1 and leading coefficient 1. The transformed factors w^f F(1+1/w)
and w^d D(1+1/w) are 1+pA and 1+pB, of degrees at most f,d.
In the ring modulo t(t+S), the two gaps give

    (1+pA)²(1+pB)³ = (t+S)^4 + (1+pu)t^4 = S^4 − pu t S³.

Indeed the two sides agree modulo w^p and (w+1)^p separately.
The modulus is monic of degree 2p. At first order we therefore have
the polynomial equality 2A+3B=4J−ut modulo p. Exactly one of A,B
can reach index p−1 there, since 2f+3d=4p. Denote it by C, with
exponent e=2 or 3. Its coefficients at p−1 and p are 4/e and −u/e
modulo p and all higher ones vanish there. If C has degree exactly
p−1 this already forces u=0 modulo p, interpreting missing
coefficients as zero.

At second order the linear terms have no coefficients at 2p−1
or 2p−2 since f,d≤2p−3. Quadratic products have degree at most
2p modulo p, and t² reduces to −t modulo p. At 2p−1 only the
square of C contributes. Comparing after division by p² gives

    −4(e−1)u/e = −3u mod p.

Thus u=0 modulo p. At 2p−2 only the square of C contributes again,
giving 8(e−1)/e=6 modulo p. This would require e=4 modulo p,
a contradiction. These computations use only the two highest
coefficients of the reduced representatives, so no division of a
possibly nonzero lower-order coefficient by p² is needed.

## Consequence for the interval

On an infinite branch write v=±η^(2j+r) and a+b₀√23=η^j.
The homogeneous expression from [covers.md](covers.md) preserves the
four odd roots by its invertible linear fractional substitution.
At height T=max(|a|,|b₀|), x is comparable to T^(2p).
The product of odd factors has degree four. Applying the binary
radical inequality after adjoining a²−23b₀² gives radical at least
T^(4−o(1)), and its absolute value is O(T⁴). Its squarefree kernel
is therefore T^(4+o(1)), agreeing with the cube factor of Q outside
fixed primes. This is the claimed exponent 2/p. In particular for
each fixed δ>0 only primes p≤2/δ in this range could supply an
infinite branch with b≥x^δ. This does not exclude composite degrees,
varying relations or subpower cube factors.

[Finite regressions](prime_checks.py) check the degree allocations for
primes below 100 in scope and the two highest coefficient formulas
for the initial primes. Run `python3 prime_checks.py` for the
[log](prime_checks.log). The proof for all primes uses the displayed
identities, independently of the finite tests.

## A second necessary condition on the quartic

Here the residue field may be extended to its algebraic closure. Write
H=Σ h_i Z^i and L=H^((p−1)/2)=A+Z^p B as above. Then for 0≤j≤3,

    4 [Z^(jp)] B H^((p+1)/2) = (j+1) h_(j+1)^p.

To see this, divide the group evaluation functionals by p and reduce
modulo p. This is well-defined on Laurent polynomials by the centred
moment formula and the group weights p. At each root r of H write
c_(r,k) for the value on (Z−r)^k, using a fixed unit lift for r
before reduction. The zeroth coefficient is 1. The value on a
Laurent polynomial is obtained by pairing these coefficients with
its Taylor coefficients through k=(p−3)/2. Consider the rational function

    R(Z)=Σ_r Σ_k c_(r,k)/(Z−r)^(k+1).

It has denominator dividing L and residues 1. Expansion at infinity
gives 4/Z+O(Z^(−p−1)) by the positive moments. Expansion at zero gives
O(Z^(p−1)) by the negative moments (the coefficient of Z^j is minus
the reduced evaluation on Z^(−j−1)). These determine R uniquely:
the numerator of a difference over L has degree at most p−3 and is
divisible by Z^(p−1). Direct substitution gives R=4Z^(p−1)B/L.

Since the residues agree, R−H′/H is a derivative of a rational
function with poles of orders less than p, by termwise integration
of its partial fractions. Thus H^p(R−H′/H) is a polynomial derivative,
and its coefficients at degrees jp+p−1 vanish. At those degrees
H^(p−1)H′ has coefficients (j+1)h_(j+1)^p. Indeed lift the coefficients
to characteristic zero, differentiate H^p, divide by p, then reduce
and use Frobenius. This proves the claimed equations.

[The finite probe](prime_probe.py) tests these equations and the
missing coefficient over the prime fields for p=17,19,29,31. Scaling
Z and making H monic allows the cubic coefficient to be 0 or 1.
For H=Z⁴+aZ³+bZ²+cZ+d, every retained case satisfies c²=a²d.
This says the roots admit a pairing by common product over the
algebraic closure: for a≠0 use λ=c/a and for a=c=0 use either
square root of d, giving Z⁴ H(λ/Z)=d H(Z). The test includes
nonsquarefree polynomials, without assuming they correspond to actual
branches. Run `python3 prime_probe.py` for the [counts](prime_probe.log).
This is only evidence over those four prime fields. It neither covers
all quadratic residue fields nor establishes reflection in characteristic
zero.

## A composite-degree alternative

The same Wronskian test gives a restriction for n=mp where p>4m
is prime, p≠23. The outside selector still works since 4n<p².
The group weights are a_i p, with Σ a_i=4m, and the same Taylor
bounds apply with t_i=max(f_i,d_i)+1. Either

1. every group has t_i≥p, in particular each a_i≥2 and g≤2m, or
2. d≤4g−4≤16m−4.

For the proof assume d>4g−4. Then l≤2n−d/2+g≤2n−g+1.
If g=1 the conclusion follows unless t_1<p, which would give l<n
and the forbidden constant coefficient as before. If g=2 the even
d≥6 gives l≤2n−1. For g≥3 the bound already gives l≤2n−2.
In each case l≥n by the moment test. If l=2n−1, the decomposition
L=A+Z^n B still holds, splitting at n with no gap required.
For l≤2n−2 use the missing coefficients as before. The Wronskian
must vanish, since otherwise l≥2n+2−g. Consequently A/B is a
p-th power over the algebraic closure, by differentiating a reduced
fraction. After removing gcd(A,B), the remaining part of L is a
p-th power since p divides n.

Suppose t_i<p. The full factor (Z−r_i)^t_i then divides both A and
B. Remove that factor from L and multiply by a polynomial of degree
<t_i chosen to give Z^(n−1) modulo the missing factor. The product
has degree ≤l−1 and coefficient zero at n−1: the corresponding
part from A has degree ≤l−n−1<n−1 and the part from B begins
at n. Multiplying by Z^(1−n) gives a selector with allowed support.
Use integral lifts of the centres and do the interpolation there,
so its constant coefficient is divisible by p and the weighted sum
is a_i p modulo p² by Taylor truncation. This contradicts a_i≤4m<p.
Thus every t_i≥p. The second alternative, when it applies, gives a
cube-factor exponent d/(2n)<8/p by the same height argument.
