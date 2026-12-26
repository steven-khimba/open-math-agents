# Mixed factors at a small dyadic stopping point

Use the conditional hypotheses and either initial polynomial
of [Tower12](Tower12.md). At any reached prime q_i of the chain,
including the first, suppose h=h_i is 1 or 2. Choose any odd
prime power l>1 dividing e_i and put m=2hl, D=φ(m).
If D≥4, then, with at most a finite absolute exceptional list
of tests on rational constants and m, the factor Φ_m(q_i) contains one prime
of rate

    D b_i.

The first test requires 1≤A_i<B_i. The second applies only
when h=2, D≥6 and a further inverse follows the first one.
The list uses rational abc and is not evaluated effectively.
In particular outside these exceptions a stopping row has a
child of at least four times its base rate unless its exponent
is 1, 2 or 3. Distinct listed orders force distinct primes,
so their rates can be added. This does not yet restart the
pure tower at a mixed child.

The polynomial result below does not require the binary exponent
to have rough odd part. It uses only odd positive integer
cofactors, the stated starting polynomial and the pure steps
h_j≥4 for j<i. Write F=F_i, d=deg F and F(0)=A/B in lowest
terms. For all N≥1, b≥0, outside the exceptions,

    Φ_m(F(2^b X^N))                                                   (1)

is irreducible over the rationals. Throughout ζ is primitive
of order m, K=ℚ(ζ), and F(α)=ζ.

## The degree over K

First [K(α):K]=d. If h=1, K is unramified at two, and
ν₂(ζ−1)=0 as the odd component retains its order. Inverting
one pure step with exponent H and odd cofactor J requires

    W^H=2Jζ−1.

Thus ν₂(W^H−1)=1 and ν₂(W−1)=1/H by the binomial calculation
of Tower12. Each earlier inverse changes a value 0<t<1 into
(1+t)/H as there. The reduced denominator is doubled for
each factor two of the degree. At the final linear inversion
α=D₀W−1 the valuation is unchanged, and the split inversion
2α²±2α=D₀W−1 gives (t−1)/2. This also applies when i=0,
starting with t=0 and W=ζ. Hence the reduced denominator is d.

If h=2 then K is unramified over ℚ₂(i) locally, writing i
here for a square root of −1. Put ζ=iξ with ξ of odd order l
and π=1−i. For every odd J the number 2Jζ−1 is not a square
in K. Up to the square −1 the test is for

    1+Jξπ².

A putative square root reduces to 1 and has the form 1+πu
with u a unit. The equation gives u²+iπu=Jξ. Modulo π² the
square u² belongs to the unramified subring, whereas iπu has
a nonzero linear term. This is impossible by expanding u in
the integral basis 1,π over the unramified ring.

The equation W^H=2Jζ−1 therefore has degree H over K by the
binomial criterion, since i belongs to K. At each subsequent
pure inversion the field already obtained contains the prior
value W with ν₂(W−1)=t in (0,1), of reduced denominator d'
equal to the degree accumulated over K. The next equation
V^H=2J'W−1 has ν₂(V−1)=(1+t)/H. This valuation by itself
only bounds the degree over K from below by half the desired
degree.

Instead of relying on ramification at later steps, use a norm.
For an inverse of exponent H with cofactor J, one needs
2JW−1 nonsquare in K(W), where P(W)=ζ and P is the composition
of the already inverted pure maps, of degree n. Include the
final split inversion in this test with J=D₀, since its quadratic
discriminant up to squares is 2D₀W−1. When n=1 the preceding
local calculation applies directly. Otherwise the norm of
2JW−1 to K is a nonzero rational multiple of

    P(1/(2J))−ζ = U/V−ζ,

where the positive reduced fraction U/V has strictly negative
2-order. Indeed each pure map x↦(x^H+1)/(2J') takes a negative
order t to Ht−1. Thus U is odd, V is even. A square would imply
by taking the norm further to ℚ that

    Φ_m(U,V) is an integer square.                                  (2)

Here Φ_m(U,V)=V^D Φ_m(U/V), and D is even. All degrees used
in the norm are known inductively before the next inversion.
If (2) fails the binomial criterion gives the full next degree,
as the field contains i. The final linear change costs no degree.

For D≥6 condition (2) with coprime unequal positive U,V gives
only finitely many triples U,V,m under abc, as proved below.
This is the second exceptional test. For D=4 and h=2 we have
m=12, and (2) is impossible.

Indeed for m=12 it says U⁴−U²V²+V⁴ is a square. Thus x=(U/V)²
gives a rational point on E: y²=x³−x²+x. Here are details of
the standard two-isogeny descent. The isogenous curve is
E': y²=x³+2x²−3x. For y²=x³+ax²+bx the descent map sends a
nonzero abscissa to its square class, the origin of the group
to 1 and (0,0) to b modulo squares. Its image uses signed
divisors of b, by the equation at primes away from b. The
kernel is the image of the dual isogeny: the degree-two map
to the companion curve has abscissa x+a+b/x=y²/x², and
solving for a preimage of a nonzero square abscissa gives
a rational root since the companion equation makes the
quadratic discriminant a square. The zero case follows by
solving x²+ax+b=0 on the supplying curve. The second companion
is the original curve scaled by 4 and 8 in the two coordinates.
These are the usual isogenies with composite multiplication
by two, up to sign.

On E the image has size one since x≥0 and b=1. On E' it has
size at most four. The kernel of the dual has order two and
is disjoint from the forward image except at infinity, since
−3 is not a square. Thus [E(ℚ):2E(ℚ)]≤2, giving rank zero
by Mordell–Weil and the point of order two. Direct counting
modulo 5 and 7 gives eight points each, so rational torsion
has order dividing eight by good reduction. There is only
one rational point of order two, and (1,±1) double to (0,0).
An order-eight point would double to one of these, requiring
(x²−1)²=4(x³−x²+x). Its only possible rational roots ±1
both fail. This proves x=1 for every positive rational
abscissa, impossible since U,V have opposite parity.

## Subdivision

The field K(α)=ℚ(α) has now the full degree dD. To apply
the binomial criterion to α/2^b first exclude squares. For
h=1 and d>1 the valuation above has reduced denominator d,
even after subtracting b. Ramification over the unramified
K is exactly d, so a square is impossible. A negative four
times a fourth power is likewise impossible by parity of the
integral valuation.

When h=1,d=1, put ζ=−ξ of odd order l after removing the
minus sign. Then α=−D₀ξ−1. An odd b is immediate by valuation.
For even b suppose α is a square. Over the unramified 2-adic
field every integral square z satisfies z²≡σ(z) modulo four
for the Frobenius σ: square the congruence for its square
root modulo two. For α this requires

    D₀(D₀+1)ξ²+2D₀ξ+2 ≡ 0 mod 4.

After dividing by two this forces either ξ+1 or ξ²+ξ+1 to
vanish in the residue field, impossible since l>3. For −α the difference is
D₀(D₀−1)ξ²+2D₀ξ modulo four. Dividing by two gives either
ξ or ξ²+ξ, again impossible. Thus the negative-four exception
is excluded as well.

For h=2 the norm of α/2^b to K is a rational multiple of
A−Bζ. No such multiple is a square. Up to squares and an odd
2-adic unit in ℚ₂ the power of two in the multiplier can be
replaced by 1 or i since 2=iπ². In either case A−Biξ or
iA+Bξ has nonzero linear term modulo π². This excludes squares
and i in K excludes the negative-four exception.

For an odd prime p a p-th power implies that a rational multiple
of A−Bζ is a p-th power in K. At each rational prime outside m
dividing Φ_m(A,B), any prime ideal dividing A−Bζ misses all
other conjugates, since roots of unity of order m retain their
order. Comparing with a conjugate removes the rational multiplier.
Every such ideal order is divisible by p and hence so is the
corresponding norm exponent. Thus if A<B we require

    Φ_m(A,B) = R Z^p,     every prime divisor of R divides m.         (3)

This is the first finite exceptional test.

When A=B=1 the ratio with the inverse conjugate forces −ζ
to be a p-th power in K. Therefore p cannot divide m: otherwise
K would contain a root of unity with strictly larger p-part
than m, contradicting cyclotomic degrees. Put t=3 unless l is
a power of three, in which case take t=5. The ratio from the
automorphism ζ↦ζ^t, after removing a power of ζ, forces

    ζ^((1−t)/2) (1−ζ^t)/(1−ζ)

to be a p-th power of a real algebraic integer in K. Indeed
p is coprime to m, so taking a p-th root of a root of unity
of order dividing m is allowed, and conjugation fixes the
root by uniqueness. The displayed value is nonrational. For
t=3 it is 1+ζ+ζ^(-1), with the real generator of degree D/2.
For t=5 it is a quadratic polynomial in that generator, hence
nonrational when D≥6, and for m=12 substitution ζ↦−ζ changes
it. Every conjugate of the putative root has absolute value
at most t^(1/p), at most 3^(1/3) since p≥5 when t=5.

A real algebraic integer all of whose conjugates have absolute
value below two is a root of unity plus its inverse, by applying
Kronecker's theorem to X²−βX+1 for that integer β. For an order
s≥9 its house is at least 2 cos(2π/9)>3^(1/3). Among smaller
orders only 8 gives a nonrational value this small (orders
5 and 7 have larger conjugates). But √2 does not lie in K,
since K already contains or can be extended by i to a field
of conductor dividing 4l, which cannot contain μ₈ by degree.
This rules out all odd p and completes (1).

## Finiteness and application

For either test let X,Y denote the coprime positive unequal
arguments and T=max(X,Y)≥2. Write n=hl, so D≥2n/3. The
homogeneous cyclotomic factor divides X^n+Y^n and equals

    (X^n+Y^n)/(X^(n/q)+Y^(n/q)),      l a power of q.

Thus it is between T^D/2 and 2T^D. With p=2 for (2) or p≥3
for (3), the radical of X^n+Y^n is at most
4m T^(n−D+D/p). Rational abc with exponent 1.01 gives

    T^n ≪ (4m T^(2+n−D+D/p))^1.01.

The exponent saving is at least n/12: for (2) use D≥6 and
D/2−2≥D/6, and for (3) use D≥4 and 2D/3−2≥D/6. Hence n
and then T are absolutely bounded. This proves both finiteness
assertions.

Finally specialise any proposed factorisation over the small
field to the rational data on the ultrafilter. Each fixed
subdivision gives (1) with b the residue of the starting binary
exponent. The argument of [Tower12](Tower12.md#returning-to-the-prime-graph)
now applies to Φ_m(q_i): its marked binary line supplies its
full radical, tightness gives a visible divisor in the initial
field, and persistent irreducibility forces the entire rate
onto that one prime. The bound is conditional on those field
and height arguments. Neither the finite lists nor the remaining
small exponents have been eliminated.


## A first-step improvement without the exceptional tests

For the linear F₀ and h=1, suppose the least odd prime divisor
of a tends to infinity. The argument with Frobenius works for
**every odd l>3**, without requiring l to be a prime power.
At the actual subdivision b=a mod N no odd prime dividing N
divides b, so the valuation −b already excludes all relevant
odd powers. Thus the mixed order conclusion of
[Packet12](Packet12.md) extends to these l even when a is even,
with the same diffuse alternative there. This polynomial
improvement uses neither abc nor the finite tests above.

## Finite checks

SymPy found all 196 tested rational polynomials (1) irreducible.
Use x+1, (x+1)/3, 2x²+2x+1, (2x²−2x+1)/3 as starting f,
then F=f, (f⁴+1)/2 or (f⁴+1)/6. Choose m among
10,12,14,18,20,28,36 and (N,b) among (1,0),(2,0),(3,1),(4,2),
keeping degree at most 64. Direct point counts for E modulo
5 and 7 each gave eight including infinity. These are sample
algebra checks, independent of the height assumptions.
