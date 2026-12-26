# A path through arbitrarily many genuine splits

Work under the conditional field, height and tightness hypotheses
of [Graph15](Graph15.md). Fix one start x=2^m, m=a/3^(j+1),
of weight w=2/3^(j+1). The following exclusion allows arbitrary
factorisations, even at every step. The path uses odd exponents
and isolated exponents twice odd, with any number of consecutive
odd exponents. The price is a local test at 3 on one explicitly
selected factor at each step. No test on the other factors is
needed.

Write

    W=(X²−X+1)/B,      c=1/B,

with B the initial small odd cofactor, ν₃(B)=1 and B/3≡1
modulo 3. Begin with the visible prime W(x). At a current
prime f(W(x)), f a rational polynomial with small coefficients,
use h=1 for odd exponent and h=2 for twice odd exponent. Factor
f(W)^h+1 over ℚ in W. Select the irreducible factor G specified
below at 2. Clear denominators and make G primitive.

**Local test.** Modulo 3, G has a finite root other than 1
over the algebraic closure, of multiplicity coprime to six.
In particular a single simple root other than 1 suffices.

As long as the test holds and the stated exponent pattern
continues, the selected row has a single visible child accounting
for the entire degree of G in W. The new prime is a small
rational multiple of G(W(x)), so iteration works even if the
incoming polynomial has already lost its composition structure.
The primes are all distinct, each of rate at least w and all
children of pairs of steps (2,1) of rate at least 2w, including
the intermediate child. Hence the pattern and test **cannot
continue indefinitely**. More precisely, with r isolated pairs
(2,1) and s other odd steps completed from the start,

    R ≥ (1+4r+s)w,                                                    (1)

where R is the bounded limiting radical rate. The conclusion
does not require the other factors to have large degree or
to follow the path.

## Selecting a factor at two

Maintain an integer l≥0 with

    p(Z)=f(c+2^l Z) ∈ ℤ₂[Z],        p(0) odd,        p'(0) odd.         (2)

The coefficients are rational. Initially f(W)=W and l=0.
Levels and coefficients may depend on the sequence index,
with l=o(a) at every fixed stage. By primitive normalisation
at a disc we mean multiplying a polynomial by a rational scalar
to make all its coefficients 2-integral with at least one unit.
Gauss's lemma allows these reductions to be multiplied up to a
unit. The centre value f(c) agrees with the actual prime to
order Ω(a), by x=2^m and the small coefficients.

**One odd step.** The reduction of p+1 has a simple zero at 0.
Select the unique factor whose primitive normalisation on this
disc vanishes modulo two at zero. Write t=ν₂(p(0)+1)≥1,
which is finite and o(a) by comparison with the actual prime:
the polynomials are positive at c as explained below. The
selected factor in Z has simple reduction there and its other
factors are units at zero. It has a root in ℚ₂ of order t,
by simple lifting and the unit linear coefficient. At Z=2^t T,
divide the selected normalisation by 2^t. This yields an odd
constant term and odd linear term with integral coefficients.
The next level is l+t.

**A pair (2,1).** The reduction of p²+1 vanishes at zero
to order exactly two. Each rational factor has square reduction
up to a unit on the disc. Indeed a root recovers i=√−1 from p,
so each irreducible factor is a rational multiple of a product
of a Gaussian polynomial and its conjugate. Normalise the
Gaussian polynomial at 1+i and reduce, noting that conjugation
acts trivially on the residue field. Thus exactly one factor
has a zero at zero, of order two. It has a root in ℚ₂(i) at
ν₂(Z)=1/2: solve p(Z)=i by simple lifting and compare constants
since ν₂(i−p(0))=1/2.

Denote the corresponding visible prime polynomial by g. On the
smaller disc Z=2T every other primitive factor is constant modulo
four, as its linear coefficient is even and its constant is odd.
Writing u=p(0), we have

    (p(2T)²+1)/2 ≡ 1+2(T+T²) modulo 4,

using u²≡1 modulo eight and p'(0) odd. After primitive
normalisation the selected factor must have the same shape up
to an odd scalar. The actual prime g divides a square plus one
so it is 1 modulo four. Thus the scalar is 1 modulo four and

    g(c+2^(l+1)T) ≡ 1+2(T+T²) modulo 4.

For the next odd step the reduction of (g+1)/2 on this disc is
T²+T+1, irreducible over 𝔽₂. Exactly one primitive rational
factor carries this reduction, the others being constant units.
It has a root with T a unit in the unramified quadratic extension
by simple lifting. This second selected factor maintains (2) at
level l+1. Both selected factors have degree at least two by
their local reductions or local root degrees.

In each case the indicated primitive normalisation has odd
constant on the new disc, and the actual prime differs only
by an odd rational unit there, since its value is odd.
The reasoning for the pair first uses the subdivision argument
below to obtain g before taking the second step.

## Why the selected factor cannot break up on subdivision

Let z be a root of G, E=ℚ(z). At three the local test gives
a place of odd index and a possibly different place of index
prime to three in E, both with z
integral and reducing to a value different from one. To see
this, factor G over ℚ₃, normalise each factor primitively,
and reduce. A factor with nonintegral roots contributes only
a constant, since all its roots have the same negative order.
For an integral-root factor each distinct residue root occurs
with a multiplicity divisible by its ramification index. Indeed
among the local embeddings every embedding of the residue field
is repeated that many times. Thus for the test as stated one
must take care if several local factors share a residue root.
The total multiplicity being odd guarantees one odd index,
and its being prime to three guarantees one index prime to
three. These separate assertions suffice.

At either place the discriminant 4Bz−3 has 3-order one since
(B/3)z does not reduce to one. The odd index proves

    α²−α+1=Bz

irreducible over E. In L=ℚ(α), at the second place, the
index is still prime to three after extending by degree at most
two. We have ν₃(α+1)=1/2. If α=γ³ then γ reduces to −1 and
ν₃(γ+1)=1/6 by the binomial expansion, impossible.

At two, choose the root z supplied by the disc calculation.
The last quadratic splits at that completion since z−c has
positive order and the reductions zero and one are simple.
At the first step of a pair the zero root has order l+1/2
and the completion is ℚ₂(i), so dividing by any 2^b leaves
odd integral order in the local normalisation. At either sort
of odd step use the unit root in the unramified completion:
if N even and b=m mod N then b is odd, so α/2^b has odd
order. These also exclude −4 times fourth powers.

At every step there is a unit branch with local ramification
index 1 or 2. Hence if α/2^b is a p-th power for an odd
prime p dividing N, then p divides b and so m. For any fixed
N only p=3 is possible eventually, already excluded above.
The binomial criterion proves that

    G(((2^b U^N)²−2^b U^N+1)/B)

is irreducible on every required subdivision, since a root
recovers α. This degree is 2N deg G.

## Iterating and counting

By positivity at W≥c initially, each successor f^h+1 is
positive there, so real rational factors with positive leading
coefficient are positive there too. In particular every chosen
factor gives a nonzero constant on the binary line. The degrees
at any fixed step are bounded. Rational factors can be taken
of small height by the primitive factor bound as in
[Audit15](Audit15.md). Tightness, the marked line and polynomial
factorisation as in [Thirds13](Thirds13.md) therefore give a
visible prime taking the full rate w deg G. Indeed all prime
divisors outside negligible denominators and coefficients occur
in n, and any visible factor on a fixed subdivision must have
negligible cofactor by the displayed irreducibility. The prime
is consequently a small rational multiple of G(W(x)), restoring
the rational-polynomial form. The level increments are o(a)
by the small-height constant terms. All comparisons on a fixed
prefix hold along the ultrafilter.

At a completed step of level l' the polynomial is integral on
the disc c+2^l' T with unit constant term, so has no root of
distance order greater than l' from c. The next selected root
has strictly greater distance order. Within a pair these two
orders are l+1/2 and l+1, and after the first step the normalised
factor has constant reduction on the disc of level l+1. Thus
no earlier factor can recur. At the prime level equality would
give equality up to scalar of the polynomials, by transcendence
of x over the small field. Summing the distinct rates gives (1).

This is conditional on the earlier field/height arguments.
The local test is sufficient. Establishing it along every path
and handling consecutive even exponents after arbitrary splitting
are open in this argument.

## A second local test, including a split example

At any step one may instead ask that some place of E above
three have index prime to three, z integral there and
4Bz−3 nonsquare in E, for instance by an odd order in the
integral normalisation. This gives the full quadratic degree. If α=γ³ in L, put
t=Tr_{L/E} γ and v=Norm_{L/E} γ. Both are local units because
both roots α,1−α reduce to −1 and hence so do their cube
roots. We get t≡1 and

    t³−1=3tv.

The right side has order one in the normalisation ν₃(3)=1.
Expansion at one now forces ν₃(t−1)=1/3, impossible by the
index assumption. Thus the original conclusion holds also
with this test. For instance, if z−1 has order 1/2 in a
quadratic extension of ℚ₃, the discriminant has order 3/2
since B/3≡1 modulo three, and this test applies.

Here is a finite example exercising a genuine split on the
path. Use m=23 and B=506249897763 as in Graph16. The values
and selected polynomials in the W variable are

    139    W
    9661   (W²+1)/2
    4831   (W²+3)/4
    2381   ((W−1)²+4)/8
    397    ((W−1)²+12)/48.

The steps are 2,1,2,1. The third is the split of Graph16:
at W=c+2Z with c≡3 modulo four the factor (W−1)²+4
reduces after division by four to Z², whereas the other
factor reduces to Z²+1. Both have simple nonrational roots
modulo three. The second step has primitive factor W²+3,
whose roots have 3-order 1/2 and reduce to zero. At that
step the discriminant has integral order two locally, but its
norm 9+48B² is 10 modulo 11, a nonsquare. The local index
is two, so the trace test applies. At the fourth step z−1
has order 1/2 in a ramified quadratic, handled above. The
first step satisfies the simple-root test. All five values
are prime. SymPy checked all four selected factors for
irreducibility on N=1 through 6 with b=23 mod N. Those 24
finite controls do not establish a unitary perfect example
or verify the external geometric inputs.
