# An arbitrary chain of mixed orders forces escape from multiples of three

Use the conditional field and height inputs of [Fork12](Fork12.md).
Let a=ν₂(n) be odd and tend to infinity through unitary perfect
numbers, and suppose its least prime divisor tends to infinity.
After deleting **any fixed number of odd prime bases whose
exponents are divisible by three**, the remaining logarithmic
radical is at least (1−o(1))a, with binary logs.

More generally if M is fixed odd, M|a, and a/M is odd with least
prime divisor tending to infinity, replace one by 1/M in this
bound. If deleting any k odd bases leaves less than
(1/M−ε)a then among the deleted bases is a prime of rate at
least 1/M−o(1) with exponent not divisible by three, reached
from two in at most k steps. Under bounded tight radical the
same stopping point is compulsory. The mixed sequence allows
arbitrary 2-parts, including changes between odd and even
exponents. It uses no finite abc exceptional list.

The last two sections extend this to arbitrary 2-parts of
w=a/M when its least odd prime divisor tends to infinity.
Use the same threshold 1/M when 4|w, and 1/(2M) for w≡2
modulo four.

## The maps and the prime three

Write w=a/M and start with q₀=(2^w+1)/D₀ of full rate 1/M,
as in Fork12. While 3|e_j put h_j=2^ν₂(e_j) and choose

    P(X)=X²−X+1,      P(q_j^h_j)=Φ_{6h_j}(q_j).

This divides q_j^e_j+1. We show that whenever the next step
has a visible prime in the initial field, the prime q_{j+1}
takes the entire rate and is

    q_{j+1}=P(q_j^h_j)/J_j,     log J_j=o(a).

Thus the base rate multiplies by 2h_j at every successful step.

Each q_{j+1} is 1 modulo three since it is a growing prime
dividing the cyclotomic factor of fixed order 6h_j. Hence
J_j≡1 mod 3 for j≥1. For j=0 the same holds unless h₀=1 and
q₀≡−1 modulo three. In that case J₀=3j₀ with j₀≡1 modulo
three, by P(−1+3t)=3(1−3t+3t²). All cofactors are odd.

Let F₀=(X+1)/D₀ and F_{j+1}=P(F_j^h_j)/J_j. For the next
step, with terminal 2-part h and any previously obtained F_i,
we prove irreducibility of

    Φ_{6h}(F_i(2^b X^N))                                            (1)

for every N≥1 with gcd(b,N)=1. This includes b=w mod N
eventually for each fixed N, by the roughness assumption.
All polynomial assertions are over the rationals using actual
positive odd integer data and the congruences above.

## Full degree before subdivision

Take ζ primitive of order 6h, K=ℚ(ζ), x_i=ζ. Invert the maps
in decreasing order of j:

    P(y_j)=J_j x_{j+1},      x_j^h_j=y_j,      α=D₀ x₀−1.

Every inversion has full degree. At two the residue field of K
is the field of four elements, and ζ reduces to an element of
order three. Thus the first quadratic P(Y)−J_{i−1}ζ is
irreducible on reduction: the absolute trace of 1+ζ modulo
two is one. This covers the case of one previous map as well.

At three select a prime of K where 1−ζ is a nonsquare unit
on reduction. For h=1 the residue is 2 in the prime field.
For h=2 the reduction of ζ has order four in the field of nine
elements, and 1−ζ has norm 2. For h≥4 the reduction of ζ
has order 2h. The argument for p=3 in
[Orders14](Orders14.md#global-degree-at-the-mixed-inversion)
gives the claim: its norm calculation concerns the residue
of the dyadic root only. Explicitly, in residue degree
f=ord_{2h}(3)=h/2 the norm of 1−ζ to the field of order nine
is 1−z with z a primitive eighth root, since the conjugates
are the coset by the group of order f/2. Varying the prime
permits either Frobenius orbit of z. The norm to the prime
field is −Tr(z), which is −1 for one choice.

For any inverse quadratic other than the first let
x=x_{j+1} and write V(x)=ζ for the already inverted composition.
Its degree is even and is the known degree over K by induction.
The leading coefficient is 1 modulo three and V(0), V(1)
both reduce to 1, since only maps of indices ≥1 occur.
The norm to K of the discriminant 4J_j x−3 for J_j≡1 modulo
three reduces to 1−ζ, using V(0). For J₀=3j₀ divide the
discriminant by −3, a square in K. The norm of 1−4j₀x
reduces to 1−ζ using V(1). Both tests exclude squares.

After each quadratic with h_j>1 the norm of y_j down to
K(x_{j+1}) is 1−J_j x_{j+1}. Its norm to K again reduces
to 1−ζ by V(1), or directly for x_{j+1}=ζ. Here J_j≡1
because h_j>1. Thus y_j is not a square. Nor is it negative
four times a fourth power since the degree from K(y_j) to K
is even and the norm would be a square. The binomial criterion
gives full degree h_j. This finishes the induction, since each
inverse variable recovers all later ones. In particular α has
degree φ(6h) deg F_i over the rationals.

## The dyadic test for all odd subdivision primes

All inverse variables are integral at two and reduce to neither
zero nor one. Indeed both exceptional residues map to one under
every forward map, whereas ζ reduces to an element of order
three. Thus α is a unit. The absolute ramification index at
two is a power of two, since all extensions after K can be
built from quadratic steps. Consequently α/2^b cannot be an
l-th power for any odd prime l|N, as l does not divide b.

For N even, b is odd. If h≥2, use the norm to K of α/2^b,
a nonzero rational multiple of A−Bζ with A,B odd by evaluation
of F_i at zero. Write ζ=ηξ of respective orders 2h,3.
With π=1−η the linear coefficient of A−Bζ modulo π² is a
unit over the unramified subring. Squares of units have zero
linear coefficient. Rational odd units have zero linear
coefficient as well. If h≥4, two is a square in K. For h=2
use 2=ηπ²: after multiplying by η the expression ηA+Bξ
still has unit linear coefficient. This excludes squares
and K contains a square root of −1.

## Odd terminal exponent with earlier even exponents

It remains to exclude squares and negative four times fourth
powers of α/2^b when h=1 and b odd. We exclude squares for
both signs. If all h_j=1 every inverse is unramified at two,
since P has derivative odd at all integral points. The
valuation −b suffices. Otherwise put

    e=∏_{j<i} h_j,     r=max{j:h_j>1}.

We may choose conjugates at each step by full global degree.
Work over an unramified 2-adic field large enough for the
residue calculations, enlarging it by finite unramified
extensions when necessary. Use [z] for the Teichmüller lift
of a residue z. Until the inverse x_r^h_r=y_r, all steps
are unramified. Write w₀ for the residue of y_r.

We can choose one of the two roots y_r,1−y_r with

    ν₂(y_r−[w₀])=1.

Indeed [w₀]+[1−w₀] differs from one modulo four. To see it,
apply Frobenius to the putative sum congruence and compare
with its square: the cross term 2[w₀][1−w₀] cannot vanish.
The two residues are nonzero. Thus at least one root has
the specified defect.

For this choice put δ_j=x_j−[residue of x_j]. One has

    ν₂(δ_j)=1/(h_j⋯h_r)       for 0≤j≤r.

For j=r this follows by expanding the power about its lift:
every intermediate binomial coefficient is even and the
constant discrepancy has order one. Each preceding quadratic
inversion preserves a discrepancy of order below one since
its derivative is a unit and the lifted constant is correct
modulo two. Each power inversion divides that order by h_j.
The absolute ramification is exactly e, since these valuations
give the lower bound and only the power inversions can ramify.

### Ramification at least four

Let j be the least index with h_j>1 and let δ=δ_j, now a
uniformiser. The earlier quadratic inversions and the linear
change give α an expansion with nonzero linear term modulo
δ² over the unramified ring: each derivative is a unit, and
two vanishes modulo δ². By contrast 2/δ^e has zero linear
term. To verify this write t=[residue of x_j] and m=h_j.
The binomial expansion gives

    δ^m ≡ y_j−t^m     modulo terms of order ≥(m+2)/e.

Indeed the terms of degrees ≥2 below m have valuation at
least 1+2/e, and the linear one has valuation ν₂(m)+1/e,
sufficient for e≥4, m|e and m a power of two. Raising to e/m
and dividing by two shows δ^e/2 agrees modulo δ² with
(y_j−t^m)^(e/m)/2. This last unit is in a subfield of
ramification at most e/m, so after subtracting its residue
lift its order is at least m/e. This proves the assertion.

If either sign of α/2^b were a square, multiplying by δ^(eb)
would give a unit square with nonzero linear term modulo δ²,
impossible in residue characteristic two.

### A single square inversion

Here e=2 and h_r=2. Put t=[residue of x_r], δ=x_r−t and
u=(y_r−t²)/2. Then δ²/2=u−tδ. With the nonzero defect
choice, u is a unit. Write x for the residue of x₀. All
earlier quadratic derivatives are one modulo two, so α has
constant residue x+1 and linear coefficient one in δ.
A necessary condition for either sign of α/2^b to be a
square is therefore

    residue(u) = residue(t) (x+1),                                 (2)

by multiplying by δ^(2b) and using odd b. If r>0 we can
choose the two roots at index zero with x differing by one,
so at least one fails (2).

If r=0, compare both choices y₀ and 1−y₀. For either with
zero defect modulo four, its square root is unramified:
after dividing by the squared lift, solve (1+2Z)²=1+4s
by the separable equation Z²+Z=s over an unramified extension.
In that case valuation −b already suffices. Otherwise (2)
would require both residues u to equal x(x+1), unchanged
on replacing x by 1+x. But their sum modulo two is
x(x+1): indeed the two lifts t,t' satisfy t+t'≡1 modulo
two and hence (t+t')²≡1 modulo four. Use
2(u+u')=1−t²−t'². This sum is nonzero, a contradiction.

We have now excluded every obstruction in the binomial
criterion, proving (1) since the new root recovers α.

## The radical dichotomy

Suppose deleting k odd bases leaves less than (1/M−ε)a in
log radical along a sequence. Work on its ultrafilter. The
global tail argument of Escape8 gives bounded total radical
rate. The diffuse rate Δ is below 1/M. As in
[Fork12](Fork12.md), the initial binary factor 2^w+1 must
have a prime in the initial field of the full rate 1/M,
since a missing mark would cost at least that much in Δ.
It must be among the deleted bases.

Inductively each chosen mixed order has full distinct radical
rate 2h_i b_i by the marked binary line: the mark is reduced
by (1) with N=1 and b=0, and avoids zero and infinity.
Its primes divide n. If it has no visible prime in the initial
field, the same charge forces Δ≥2h_i b_i, impossible.
Otherwise by the Laurent argument of Tower12 the visible prime
and its integer cofactor would split (1) on a common subdivision
if both had positive rate. Rational specialisation excludes
this, so the prime takes all the rate and must be deleted.
The cofactor is odd and has the required congruences, closing
the induction. All these primes are different by strictly
increasing rates. Within k odd primes a stopping exponent
not divisible by three is compulsory. This also proves the
deletion claim by contradiction. With bounded tight radical
use Δ=0 and the individual rate cap instead.

The result does not require the terminal exponent to be simple.
It allows, for example, powers of two throughout a remaining
subsystem. It is not a finiteness proof.

## Allowing w divisible by four

The same result holds for w divisible by four with least odd
prime divisor tending to infinity. In this case 2^w+1 still
has the linear starting factor by [Diffuse10](Diffuse10.md).
For every fixed N and b=w mod N the odd prime exclusions hold
unchanged. If b is even we need two adjustments.

First let i>0, h=1. If any earlier h_j>1 the nonzero defect
choice makes α have nonzero linear term modulo the squared
uniformiser, even in the ramification-two case. Thus neither
sign can be a square after division by 2^b. If there are no
such earlier steps, work unramified and use the two conjugates
x₀ and 1−x₀. The two corresponding values of either fixed
sign of α sum to an odd rational integer c. If both were
squares, writing one as z, Frobenius σ would give

    z²≡σ(z),     (c−z)²≡c−σ(z)   modulo four.

Adding and reducing after division by two forces the residue
of z²−z to be in the prime field. In fact if the residue of z
is a primitive cube root its square plus itself is one, so
this possibility needs exclusion. But then x₀ also reduces
to a primitive cube root and P(x₀)=J₀x₁ would reduce to zero.
The residues zero and one are already impossible. Thus neither
sign passes the test on both conjugates.

For i=0, h=1 and D₀>1, the norm D₀²−D₀+1 of α lies strictly
between consecutive squares and excludes both signs. The only
remaining case is the actual prime q₀=2^w+1 of odd exponent
divisible by three. Then use the factor

    P(2^(w/2)) | Φ₆(2^w+1)

by X⁴+X²+1=(X²−X+1)(X²+X+1). The polynomial P(2^b X^N)
for b=(w/2) mod N is irreducible: ζ₆ is not a square in
ℚ(ζ₆), which does not contain i, and the only time
the negative-four test is needed is 4|N. In that case 4|b
eventually, since primality of 2^w+1 forces w to be a power
of two. The integral valuation −b then excludes the exception.
Odd primes are excluded as before.

This mark takes rate 1/M, and forces a different large prime
q₁ since P(2^(w/2))<q₀. Continue with the monomial starting
variable 2^(w/2) and the first map P(X)/J₀. Here J₀≡1
modulo three since 2^(w/2)≡1 modulo three. All subsequent
arguments hold with α=x₀ instead of D₀x₀−1. For clarity,
the norm to K for h≥2 still has odd constant and leading
coefficient as soon as one map has occurred. In the case
of a single square inversion with r=0 and odd b, the required
residues for the two choices become x² and (x+1)², whose sum
is one, different from x(x+1) since x cannot be a primitive
cube root. The other linear coefficient tests only use the
nonzero derivative and the two distinct possible residues.
In fact b is even here whenever N is even, so the odd b
comparison is unnecessary. The unramified paired argument
uses c=±1. The subsequent rates again increase strictly.
The deletion conclusion follows as before, allowing the two
initial distinct primes of equal rate.

## Finite algebra checks

SymPy confirmed irreducibility for all 207 instances of (1)
with (h₀,…,h_{i−1}) empty or among (1),(2),(4),(1,1),
(1,2),(2,1),(2,2),(1,1,1),(1,2,1), and (D₀,J₀) among
(1,1),(3,7),(5,3), excluding J₀=3 for a nonempty list
beginning above one. Take all later J_j=7, terminal h=1,2,4,
and (N,b) among (1,0),(2,1),(3,1),(4,3), keeping degree
at most 64. Empty lists retain repeated choices of J₀ as
specified by the loop. These sample checks do not address
the height inputs.

## A selected branch for w≡2 modulo four

For this last case, still with rough odd part, the deletion
bound and terminal threshold hold with 1/(2M) in place of
1/M. Choose the one split starting factor

    2X²±2X+1,     X=2^((w−2)/4),

whose value is −1 modulo three. Such a choice is possible
since the two values reduce to ±2X modulo three. This factor
alone has rate 1/(2M) and the persistent irreducibility of
[Diffuse10](Diffuse10.md). Thus below this diffuse threshold
it has a prime q₀ of full rate, with negligible odd cofactor
D₀ prime to three. If J₀ occurs and is divisible by three
then q₀≡−1 modulo three, so D₀≡1 modulo three by the choice
of sign.

Invert the mixed maps exactly as before down to x₀. We must
now solve 2α²±2α=D₀x₀−1. Its discriminant up to squares
is 2D₀x₀−1. For i=0 this is nonsquare at two. Indeed when
h=1 its difference from one has valuation one in an unramified
field. For h=2 use the first local calculation of Orders13.
For h≥4 a putative square root of 1−2D₀ζ would have the form
1+√2 t with t a unit, giving −D₀ζ=t²+√2 t. The right side
has zero linear coefficient in π=1−η modulo π² since
ν_π(√2)=h/2≥2. The left side does not. Here −1 is a square.

For i=1 and h₀=1 the norm to K of 2D₀x₀−1 is

    S=1−2D₀+4D₀²−4D₀² J₀ ζ.

If h=1 the field of x₀ is unramified at two, so again use
the difference of 2D₀x₀−1 from one. If h≥2 then −S is one
modulo four. A square root would have the form 1+2t since
the product of its differences from ±1 has valuation at
least two. But (−S−1)/4 reduces to a prime-field scalar
plus an element of order three in the field of four elements.
Its trace to the prime field is one, impossible for t²+t.

In all other cases i>0 use the norm to K at the selected
prime over three. Put c=1/(2D₀), and write V for the
composition beginning with x₀ and ending at ζ. Then the
norm of 2D₀x₀−1 is

    (2D₀)^deg(V) (V(c)−ζ) / lc(V).

If J₀ is a unit at three then V(c)≡1. Indeed c≡±1 and
a single map of exponent h₀>1 sends both to one, whereas
two successive maps suffice in all cases. All leading
coefficients are one on reduction. If J₀=3j₀ then c≡−1,
h₀=1 and P(c)/J₀≡1 by the same expansion as before.
Thus V(c)≡1 again. The inverse leading coefficient is
J₀ raised to the even degree of the remaining composition
times a unit reducing to one. Removing this square, the
norm reduces to the nonsquare 1−ζ in either case.

This proves the final quadratic irreducible. At every dyadic
place α has order −1/2 by the equation and the nontrivial
residue of x₀. For a subdivision with b=((w−2)/4) mod N,
any odd prime l|N misses 2b+1 since it misses w. Thus α/2^b
cannot be an l-th power, all ramification indices being powers
of two. For squares use its norm to the field of x₀,

    (1−D₀x₀)/2^(2b+1).

The earlier linear test excluded both signs of (D₀x₀−1)/2
for every sequence of inverse maps, including the empty
sequence. The norm is therefore nonsquare, excluding also
the negative-four exception. This proves persistence on all
subdivisions and the asserted selected-branch result by the
same radical argument. No claim about the other branch is
needed for this threshold.

For the selected-branch algebra another 99 SymPy tests all
gave irreducible polynomials. Take the initial polynomial
among 2X²−2X+1, (2X²+2X+1)/7 and (2X²+2X+1)/5. Take the
previous powers empty or (1),(2),(1,1),(1,2),(2,1), using
J_j=7 except J₀=3 for h₀=1 in the first two starting cases.
Use terminal h=1,2,4 and (N,b) among (1,0),(2,0),(2,1),(3,2),
keeping degree at most 48. These test polynomial identities
rather than the existence of prime specialisations.
