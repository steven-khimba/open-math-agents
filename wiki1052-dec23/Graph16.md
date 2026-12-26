# A real Gaussian split and a surviving large prime

The mixed criterion of [Graph15](Graph15.md) cannot extend to
universal irreducibility at a final exponent 2-part of two. But
at a single intervening odd step at least half the rate survives
in a single factor, even if a Pythagorean norm occurs.

Use a starting row

    F=(X²−X+C)/B,

where B,C are positive integers with equal 2-order, ν₃(B)=1
and C≡1 modulo 3. This includes the initial and next positions
of [Graph14](Graph14.md). Let H≥2 be a power of two and

    F₁=(F^H+1)/(2d),       F₂=(F₁+1)/(2e),

with d,e positive odd integers. For actual successive primes
these are the even, odd and then even steps: F₁ is necessarily
1 modulo 4 because every odd prime factor of F^H+1 is, so its
successor has 2-order one. Assume F, F₁ and F₂ are integral odd
primes greater than 3 at X=2^m and m odd with m larger than
the 2-order of the uncancelled denominator of F₂.

For any fixed N≥1 take b=m mod N and suppose the only possible
odd prime dividing gcd(m,N) is 3. **The polynomial**

    F₂(2^b Z^N)²+1

**has an irreducible rational factor of degree at least 2HN**,
half its entire degree. This holds pointwise. Under the tight
field hypotheses of OddChain13 the retained mark thus gives a
prime of rate at least Hw, where w is the starting rate. It
does not lose rate relative to F₂.

## A split compatible with the local row conditions

With d=e=1 one has identically

    (F²+3)²+16 = ((F−1)²+4)((F+1)²+4).

More generally whenever d≡1 modulo 4 and 2e=d+1,

    (F^H+2d+1)²+(4de)²
      = ((F^(H/2)−d)²+(d+1)²)((F^(H/2)+d)²+(d+1)²).

These are actual polynomial splittings, not a claim that the
corresponding entire prime graph occurs. For a finite prime
example take m=23, C=1, B=506249897763, H=2 and d=e=1.
The three successive values are 139, 9661 and 4831, all prime.
The two split factors have equal degree and remain irreducible
at all indicated subdivisions by the proof below since 3∤de.

## The inverse over the Gaussian field

At F₂=i set K=ℚ(i) and

    F^H=−(2d+1)+4de i = T.

If T is not a square in K, the inverse has degree H over K by
the binomial criterion since K contains i. At 3 choose any
nonzero residue root W of W^H=T different from (4C−1)/(4B)
if that quotient is a unit. Such a choice exists since T is a
3-unit: if 3 divides 4de then 3 cannot also divide 2d+1,
as (F(2^m)^H+2d+1)/(4de)=F₂(2^m) and F(2^m) is a unit
at 3. 
If 3 does not divide 4de the imaginary component is a unit
and i is not rational modulo three. At least two distinct
nonzero residues occur and lift in unramified extensions.
Hence the discriminant 4BW−(4C−1) has order one for that choice.
This proves the last quadratic irreducible and rules out cubes
as in Graph15. The constant-term and unit-branch arguments of
its mixed criterion apply without change, proving full degree.

## When T is a square

Write T=(u+iv)² with u,v integers, necessarily nonzero.
Then u²−v²=−2d−1≡1 modulo 4 and 2uv=4de. Consequently
u is odd and v≡2 modulo 4. Both choices γ=±(u+iv) are
nonsquares in K: an integral Gaussian square with odd real
part has imaginary part divisible by four. Thus with J=H/2,
the equation W^J=γ has degree J over K.

Choose the sign as follows. If J≥2 take the sign with u
(the signed real part) congruent to −1 modulo four. Then
ν₂(γ−1)=3/2, by the sum of the two squared coordinates.
At 3, either sign gives two or more possible residues for W,
so the preceding discriminant argument applies to the chosen
sign. If J=1 choose the sign so that γ is different modulo
three from (4C−1)/(4B). Again this is possible since the two
signs have distinct nonzero residues. When 3∤de both signs
work in this last case by nonrationality modulo three.

In both cases α²−α+C=BW is irreducible over ℚ(W), with
ν₃(α+1)=1/2 at the chosen place, exactly as in Graph15.
The field ℚ(W) contains i by the formula for T. The field of
α has degree 4J=2H. The cube obstruction and the unit branch
at two exclude every odd prime-power obstruction for the
subdivisions as in Graph15. It remains to exclude squares.

For J≥2, repeated inversion of squaring gives
ν₂(W−1)=3/(2J)<1. Thus the local ramification index in ℚ(W)
is 2J by degree. As C/B is an odd unit,

    ν₂(BW−C)=ν₂(B)+3/(2J).

In the dyadic completion the quadratic splits by simple
reduction, and its root reducing to zero has the displayed
order. Therefore α/2^b has odd integral order there.

For J=1 the dyadic field is ℚ₂(i) and BW−C is divisible
by 2 in its integer ring since v is even and u odd. At
the unit root, α(α−1)=BW−C implies α≡1 modulo 2. If N
is even then b is odd. Using 2=−i(1+i)², squareness of
α/2^b would force ±iα to be the square of a unit. But
every unit square in ℤ₂[i] is 1 modulo 2, whereas i is
different from 1 modulo 2. This excludes the last obstruction.
The binomial criterion now gives degree 2HN on this branch.

For the conditional application use the same fixed-degree
specialisation as [Audit15](Audit15.md). The sign can be fixed
along the ultrafilter. On successive required subdivisions
choose the same irreducible branch in the starting variable,
as its sign test did not depend on N. The cleared mark has
negligible coefficient heights, is reduced, and its values
are supported in n up to negligible factors. Tightness and
the polynomial factorisation then force the indicated single
prime. Further inversions through arbitrary many intervening
even rows are not covered by this argument.

## Arbitrarily many intervening odd steps when H=2

Take any positive number of affine steps after the initial
even step. All intermediate primes must again be odd and
greater than three, with m exceeding the 2-order of the
last uncancelled denominator. The inverse now has the form

    F²=T=−A+iD,      A=1+L₁+L₁L₂+⋯+L₁⋯L_{s−1},
    D=L₁⋯L_s,

where L₁=2d, d odd and every L is even, s≥2. In particular
A≡3 modulo 4 and 4 divides D. The number T is still a unit
at 3: if 3 divides D, then F(2^m)²+A is divisible by 3
and F(2^m) is a unit. Otherwise the imaginary part is a unit.

If T is nonsquare the same argument gives the full degree.
If it is square then u odd and v even are automatic. The
stronger condition v≡2 modulo 4 was used only when J≥2,
whereas J=1 here. Thus a prime of at least half the entire
rate is still compelled under the same conditional inputs.

**Checks.** Integer factorisation verified the three primes
in the example and SymPy tested both quartics after each of
(N,b)=(1,0),(2,1),(3,2),(5,3),(6,5). All ten substituted
polynomials were irreducible. These checks do not test the
external geometric assumptions.

## Variable H and any positive number of affine steps

With the same notation now set F^H=T instead. Let t be the
largest power of two dividing H such that T is a t-th power
in ℚ(i). The full degree is 4HN and one can retain

    4HN/t,      t ≤ 2^(ν₂(D)−1).

Indeed let γ=u+iv be an integral t-th root. For t>1 its
coordinates have opposite parity since T has odd norm, and both
are nonzero since T is nonreal. Repeated squaring preserves odd
real part and even imaginary part after the first squaring and
gives ν₂(D)=ν₂(t)+ν₂(uv). This proves the bound, also valid
at t=1.

When t=1 use the nonsquare proof. For t=2 and H=2 use the
preceding arbitrary-length calculation. For t=2 and H≥4,
u is odd and v even. If v≡2 modulo four use the proof above.
If 4 divides v choose the sign giving u≡−1 modulo four.
Write J=H/t. If α/2^b were square, its norm down to the
Gaussian field would imply that C^J−B^Jγ is a Gaussian
square, since the norm of the dyadic divisor is 2^(2bJ).
Remove 2^(Jν₂(B)), a square. The real part is 2 modulo four,
impossible for a difference of two integral squares. The
discriminant and odd-power tests are unchanged since J≥2.

Finally for t≥4 one can multiply γ by a Gaussian unit and keep
the same t-th power. Choose u even and v odd. Then ν₂(γ−1)=1/2,
so ν₂(W−1)=1/(2J) at W^J=γ. When J>1 the binomial is
irreducible by maximality of t, and this calculation also gives
the full dyadic index 2J. If J=1 one can choose between γ and
−γ to avoid the exceptional residue at 3. All dyadic and
3-adic tests now go through as for the order 3/(2J) above,
including when J=1. The factor through this W has degree
4JN after subdivision, as asserted.

## A uniform quarter, independent of all powers and run lengths

In fact one can retain **at least HN**, a quarter of the
entire degree. Only t≥8 needs more work. Let ξ be primitive
of order t and choose the Gaussian unit multiple of γ with
even real and odd imaginary part as above. Solve

    W^J=γξ.

The field ℚ(W) contains i by W^H=T, hence also γ and ξ.
Since ν₂(γ−1)=1/2 and ν₂(ξ−1)=2/t<1/2, repeated inversion
gives ν₂(W−1)=2/H. Thus the dyadic index is at least H/2,
equal to the upper bound Jφ(t)=H/2 for the degree over ℚ.
This proves irreducibility over ℚ(ξ) and full ramification.

At 3, ξ is unramified and has order t in the residue field.
The nonzero Gaussian residue of γ has order dividing eight.
For J≥2 take a residue root avoiding the same exceptional value
as above. For J=1 one can replace ξ by −ξ, still primitive,
to avoid it. All roots in question lift simply. The initial
quadratic discriminant again has order one and α+1 order 1/2.
At two the root reducing to zero has order ν₂(B)+2/H, odd
in the integral normalisation. The unit branch excludes the
other odd powers as before. Hence the final degree is
2(H/2)N=HN, as claimed. In the conditional application this
gives a single prime of rate at least Hw/2.
