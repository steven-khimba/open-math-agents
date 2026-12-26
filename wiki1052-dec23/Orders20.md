# A bounded final cofactor and the remaining one-parameter exceptions

Use the hypotheses and notation of [Orders19](Orders19.md). The
difficult endpoint there has a final even step Q(Y)=(Y²+1)/(2D)
followed by a mixed mark at a prime congruent to one modulo
three. For each earlier quadratic test, the critical point
t=b/a is propagated from 4J in reciprocal coordinates by
the intervening steps. The obstruction is

    a²+b²−2D b² ζ a square in ℚ(ζ),     ζ primitive of order six.      (1)

Here are new restrictions, for arbitrary lengths of these prefixes. The finite curve
list in the second assertion is for each fixed preceding map
type and power, as is automatic on every fixed limiting path.

* **Bounded D suffices for finiteness.** For each fixed cap on
  the final cofactor, only finitely many reduced t can satisfy
  (1). Thus only bounded suffixes and bounded cofactors along
  those suffixes need testing, as at the end of Orders19.
* Without a cap, outside finitely many t, every obstruction lies
  on one of finitely many fixed rational curves in the three
  variables (t,D,u), where u is the reciprocal critical point
  one step before t. The terminal square cannot occur with
  even one of those three variables independent of the other
  nonconstant ones. On the surviving curves D, t and u are all
  nonconstant. The curves are not identified effectively.

These are conditional on the rational-point truncated height
inequality, as in Orders19. They do not exclude every obstruction.

## Arithmetic savings from a preceding step

When t=4J the result already follows from Orders19. Otherwise
write u=b₀/a₀≥1 in lowest terms. Then t is the reduced ratio

    t = L b₀^h / F(a₀,b₀),

where either F(A,B)=A^h+B^h for a power of two h≥2, L=2D₀,
or F(A,B)=A²−AB+B², h=2 and L=3J₀. All coefficients are
positive integers except the displayed negative sign. Put
T=log b, X=log b₀ and Y=log a₀. Since F(a₀,b₀) is coprime to
b₀,

    b₀^h | b,    a | F(a₀,b₀),    log a ≤ hX+O(1).

Moreover log rad(b₀) ≤ X−Y/2+O(1). This is immediate when
u is the initial integer. Otherwise apply the same divisibility
one step earlier: the previous numerator b₁ raised to the
previous power h₁ divides b₀, and a₀≤2 b₁^h₁. Removing
h₁−1 copies gives the assertion. Consequently

    log rad(b) ≤ T−(h−1)X−Y/2+O(1),
    log rad(ab) ≤ T+X−Y/2+O(1) ≤ 3T/2+O(1).                         (2)

The generic inequality in Orders19, retaining log rad(ab)
instead of log(ab), would require 2T≤log rad(ab)+o(T).
So t,D must be algebraically dependent along any unbounded
obstruction sequence in the rational sequence field.

## Constant D is impossible

Write R=r/a, S=s/a for the normalised square root coefficients
as in Orders19. Suppose D is constant. The function field
of t,R,S over the algebraic closure is the composite of the
two extensions given by

    (R+Sζ)²=1+t²(1−2Dζ)

and its conjugate. The branch loci each have two simple
points and are disjoint, so the cover has degree four and
genus one by Riemann–Hurwitz. All zeros and poles of t are
unramified on this cover. Mark their union. The curve
inequality forces 2T≤log rad(ab)+o(T), contradicting (2).
This proves the first assertion without any bound on h.

## A differential on the rational curve

For nonconstant D the proof of Orders19 gives a rational
curve C for t,D,R,S with D having at most two poles, conjugate
if there are two. Its degree d=deg t is positive. Write
k₀,k∞ for the numbers of distinct geometric zeros and poles
of t and λ=T/d for the asymptotic height per degree.

In the notation of Orders19 there is a nonconstant v among
R±S with poles only above poles of t, of order no larger
than the corresponding pole of t. Indeed at the D poles
take the smaller combination by cancellation, which is the
same choice at conjugate poles. Integrality of D and
ν₂(t)≥2 exclude constant combinations as shown there.
If m>0 is a zero order of t, then dv vanishes to order
at least 2m−1 since D is regular there. Counting poles and
zeros of the differential gives

    2d−k₀ ≤ deg v+k∞−2 ≤ d+k∞−2,
    k₀+k∞ ≥ d+2.                                                     (3)

If X=o(T), then log a=o(T) for fixed h. Marking the union
of the poles of t and D costs o(T) since D is integral.
Hence that union has at most two points. As k₀≤d, (3)
forces k∞=2 and deg v=d. But the D poles are now among
the t poles, where the cancellation strictly lowers at
least one pole order of v. This is impossible. Thus X
has positive rate, in particular u is nonconstant.

## The preceding parameter cannot be independent

Suppose u is transcendental over the function field of C.
On C mark all zeros and poles of t. On the u-line mark
zero, infinity and the h roots of F(1,u), which are distinct
and avoid the axes. These are fixed marks. The product
inequality gives

    (k₀+k∞−2)λ + hX ≤ log rad(b)+log rad(a₀)+hX+o(T).              (4)

Indeed the first curve charges primes dividing ab, and the
second line charges primes dividing a₀ b₀ F(a₀,b₀). The
primes of a are already in F(a₀,b₀) and those of b₀ in b.
The last homogeneous factor has log at most hX+O(1).
These are height comparisons on fixed rational curves and
their product, so all fixed bad primes are negligible.
Combining (3), (4) and (2) gives

    T ≤ T−(h−1)X+Y/2+o(T) ≤ T−X/2+o(T),

a contradiction. Hence u is algebraic over the field of C.
After adjoining it the resulting curve still has genus zero
by integrality of D. The integer L=tF(1/u,1) is on this
same curve. Marking the union of poles of D and L shows
that both depend on a single rational parameter, with at
most two poles altogether. If there are two then they are
conjugate. The curves have rational points since the data
specialise to rational points on a dense open.

Finally the finite-list statement follows by a diagonal
argument. Enumerate all rationally defined curves in the
three coordinates. If no finite list captures all solutions
of large height, choose solutions with T tending to infinity
outside successively longer initial lists. The sequence-field
argument would place its generic triple on a single such
curve, contradicting the construction. Equivalently one can
enumerate only the curves having the properties proved above.
The finite lists obtained in this way are ineffective.

## Sparse critical inputs on the remaining curves

In fact on each resulting rational curve the function u must
have at least two distinct geometric zeros. In particular it
has degree at least two. To see this, now use the enlarged
curve containing u and L and repeat (3) there with its own
degrees. Every pole of L is a pole of D, since D has at
least one pole and the union has at most two, conjugate if
two. No zero of u can be a pole of D: u≥1 on the sequence
and D tends to infinity, and the poles are conjugate if
necessary. Thus at each zero of u of order m, the identity

    t = L u^h/F(1,u)

gives a zero of t of order at least hm. If u has degree e
and k distinct zeros, then k₀≤d−he+k. Away from the poles
of D, t has at most he distinct poles, since only zeros of
F(1,u) can contribute. At each pole of t also a pole of D
the degree of v loses at least one by cancellation. Therefore

    d+he−k ≤ 2d−k₀ ≤ deg v+k∞−2 ≤ d+he−2,

which proves k≥2.

Consequently among triples on these curves with b₀≤Z there
are O(Z) possibilities, and only O(√Z) when u is itself the
initial integer 4J. Indeed a rational parameter for a curve
of degree e in u has ordinary multiplicative height O(Z^(1/e)),
so counting all rational parameters gives O(Z^(2/e)).
In the integral case the poles of u together with those
of D have cardinality at most two. If there is a single
rational pole, take it at infinity. Integrality of u then
bounds the denominator of the parameter by a fixed constant
by the rational root theorem, giving O(Z^(1/e)). In the
two-pole case the poles are conjugate and u has both poles.
Write u as a reduced rational function of the parameter.
Its homogeneous denominator is a constant times a power of
an irreducible binary quadratic form. The gcd of the evaluated
homogeneous numerator and denominator at a primitive integer
pair is bounded by the fixed resultant. Thus integrality
bounds that quadratic form in absolute value. For each fixed
second coordinate there are O(1) first coordinates solving
the finitely many quadratic equations, again giving O(Z^(1/e)).
Finitely many exceptional points do not affect these bounds.

For example, after two pure steps from the seed, with the
second power two and first power fixed, only O(√Z) seed
cofactors 3J with 4J≤Z can give the remaining square
obstruction. This is a count of possibilities, not a density
statement about the actual prime sequences.
