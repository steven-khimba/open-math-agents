# Even powers of large seeds cannot pay back into the binary output

Use binary logs and assume the [truncated Vojta input and sequence
convention](VojtaTwoSteps.md). The geometry is a written conditional
argument. For 4|a, Y=2^a+1 and every fixed even b≥2,

    max_(q prime dividing Y) log gcd(Y,q^b+1) = o(a).                 (1)

There is no restriction on the odd divisors of a. This matters because
a proper cyclotomic factor can depend algebraically on 2^a. The same
conclusion for odd b does not follow from the polynomial argument.
For instance Φ₁₀(X)^3+1 is divisible by Φ₆(X), and both indices occur
in the factorisation of X^15+1.

## Proof of (1)

Pass to an ultrafilter witnessing failure, with P=2^a and small field
k of rational sequences of height o(a). Then log q is comparable to a.
If q is transcendental over k(P), the product argument in
[VojtaJoint](VojtaJoint.md) applied to P and q^b gives log radical
a+b log q+o(a) for Y(q^b+1). This bounds the entire log gcd by o(a).

Otherwise the [curve reduction](VojtaChildren.md#a-curve-over-the-small-field)
gives P=c t^m, q=F(t) for a fixed positive integer m and a polynomial
F over k dividing 1+cT^m. This part precedes any irreducibility claim.
Take t positive. Let g be the odd part of gcd(m,a), constant on the
ultrafilter, l=m/g and x=2^(a/g). Then c₀=x/t^l belongs to k since
c₀^g=c. We have

    1+cT^m = ∏_(d|g) Φ_(2d)(c₀ T^l).

Each factor is irreducible over k. Indeed after specialising and
rescaling T by t it suffices to show irreducibility of Φ_(2d)(x T^l)
over the rationals. A root generates a primitive 2d-th root ζ by
taking its l-th power and multiplying by x. Over Q(ζ) the binomial
T^l−ζ/x is irreducible by the
[binomial criterion](https://mathoverflow.net/questions/441739/irreducibility-of-polynomials-over-some-number-fields)
(the case l=1 is immediate). The field has odd conductor dividing d,
so 2 is unramified. At 2 the order −a/g excludes every odd prime
power test for primes dividing l by the definition of g. It also
excludes −4 times a fourth power since 4|a/g. Finally x is a square
and ζ is not a square in this field, since a square root would have
order 4d. This proves the claimed degree l φ(2d).

Consequently q is a small scalar times a product of Φ_(2d)(x).
Every such factor has positive limiting log size divided by a.
Since q is prime and the scalar has negligible numerator and
denominator, only one factor occurs. Thus q=Φ_(2d)(x)/D for a
positive integer D of log o(a), as q divides the evaluated factor.

For every complex root z of X^g+1, the value Φ_(2d)(z)/D cannot
be a b-th root of −1. For d>1 the polynomial is reciprocal of even
degree f. A nonzero value divided by its complex conjugate equals
z^f, of odd order. But a b-th root of −1 divided by its conjugate
has even order for b even. For d=1 the required absolute value gives
|1+z|=D. The only possible integers are 1 and 2. They require z
of order three or z=1 respectively, both impossible. Hence the
integer resultant of X^g+1 and Φ_(2d)(X)^b+D^b is nonzero and of
log size O(1+log D). It is divisible by the gcd in (1), proving (1).

## A cost for every large repeated seed

For unitary perfect n with 4|a and a→∞, keep the notation of
[ResidueFlow](ResidueFlow.md). Fix δ>0. Write x for the sum of
log q over seeds q≥2^(δa) with exponent at least two, z for the
part of x with odd exponent. With rational abc as well, we get

    log n ≥ (19a−4L−6T+5x−3z+2 max(0,N−2(x−z)))/3 − o(a).                        (2)

In particular with exactly four simple odd primes,

    log n ≥ (19a+2x)/3 − o(a).

If a bounded number of primes carry all but o(a) bits of Y, this
gives log n≥7a−o(a) by taking δ arbitrarily small. Conversely near
19a/3 every prime factor of Y has log o(a).

To prove (2) assume log n=O(a), the other case being immediate
since x≤a+1 and N≤log n. Put W equal to the height of even
nonseeds in U, V that of odd repeated nonseeds in U. Here even
and odd refer to exponents. The exact counting in ResidueFlow gives

    H_U ≥ 2a−L+N+(J−L−N)/3 + W + 2V/3 − o(a).

There are boundedly many selected seeds and their exponents are
bounded. The squarefree estimate for Y gives one binary copy each.
They need at least x+z additional bits from odd rows. Even seeds
cannot supply any of these copies for sufficiently large a. Indeed
any supplier would have height at least δa−1. For bounded exponents
use (1). For exponents tending to infinity use the following
direct argument for overlap. The two powers P and q^e have negligible
log radical and distinct prime bases. The two-root argument of
[VojtaTwoSteps](VojtaTwoSteps.md) gives log gcd(P+1,q^e+1)=o(a)
for growing e, independently of the shape of either exponent.

All B rows and odd-exponent U rows together have at most
H_B+J−a+o(a) bits of odd output. They must pay H_B to B and
can therefore supply at most J−a+o(a) to U. Adding W gives

    J−a+W ≥ x+z−o(a).

In the other direction the selected even seeds send at least
2(x−z)−o(a) bits to U. Equation (1) controls the
gcd with Y, and repeated payments to a seed r might in principle
exceed its multiplicity in Y. For this reason one must also bound
the height of those extra copies. Write R for the total log weight
of payments by selected even seeds into S, counting multiplicity.
The support of this weight has log o(a) by (1). Its receiving rows
can absorb at most o(a) in their first two copies. Every further
copy costs height above the baseline two. For a seed of exponent
e≥3 the unused height after charging its contribution to J/3 is
(e−2−e/3) log r for odd e and (e−2) log r for even e.
Thus, discarding the first three copies on this small support,
at least 2R/3−o(a) is still available in the H_U inequality.
Accordingly the precise outgoing inequality is

    W+V+R+N ≥ 2(x−z)−o(a).

The gain over the original bound of ResidueFlow is therefore at least

    (J−a+W)/3 + 2(W+V+R)/3 − o(a)
      ≥ (x+z)/3 + (2/3) max(0,2(x−z)−N) − o(a).

Combining with the original 2N/3 term gives (2). The correction
for R avoids assuming that a small common radical controls the
multiplicity of a payment.

The proof leaves open the case of many seeds of individually
negligible log size. Neither the fixed-degree argument nor the
two-root estimate supplies an error uniform enough to sum over
all those rows.

[Finite controls](check_seed_overlap.py) check the specialised
factorisations, sample polynomial coprimality, the odd-power
exception and the final balance identity ([results](seed_overlap.log)).
They do not verify the geometric input or the asymptotic argument.

## A strict improvement for concentrated binary outputs

Suppose exactly four odd primes are simple and at most k fixed-in-count
prime factors of Y carry all but o(a) bits. Let c_k be the product of
1−1/p over the first floor(log₂ k) odd primes, with empty product one.
Under the same assumptions and [ReturnSurface](ReturnSurface.md),

    log n ≥ (7 + 2c_k/3)a − o(a).                                  (3)

Here is the additional argument. Pass to a subsequence of bounded
log n/a and take limits of all selected log sizes divided by a.
Drop those of limit zero. The remaining selected primes have log
sum a+o(a) by rational abc. All have bounded exponents at least two.

### A large part of Y protected even from cubic seeds

Every selected cubic seed transcendental over k(P) has negligible
log gcd of its output with Y by the same product argument as above.
Here k(P) denotes the sequence field extension, independently of
the integer k counting primes. For the algebraic cubic seeds take
the least common multiple G of the odd indices g in their individual
representations above, or one if there are none. Put X=2^(a/G).
Each such seed equals Φ_(2d)(X)/D for some d|G with log D=o(a).
Indeed rewriting its former polynomial in X gives a divisor of
X^G+1, and all but one cyclotomic factor are excluded by primality
as before. Also τ(G)≤k, since each factor Φ_(2h)(X) for h|G has
positive limiting log size divided by a. Each must contain a
selected prime and different factors have bounded gcd by resultants.

The factor Φ_(2G)(X) has log size (φ(G)/G)a+o(a)≥c_k a+o(a).
No selected cubic seed can supply any of its selected primes.
For an algebraic source let w be a primitive 2G-th root of unity.
For d=G the source polynomial vanishes at w. For 1<d<G write
f=φ(d). If Φ_(2d)(w)/D cubed is −1 then taking the ratio with
its conjugate gives w^(3f)=1. But f<d≤G/3. For d=1<G the ratio
is w itself and w³≠1. Thus the relevant resultant is nonzero
of log o(a), as required. Even seed suppliers are excluded by (1)
and the two-root argument already given. Denote the sum of logs of
selected primes in this top factor by P₀≥c_k a−o(a).

### Accounting for indirect supply

Let A be the sum of logs of selected even-exponent seeds, F the
total seed height in excess of three copies on selected odd-exponent
seeds and two on selected even-exponent seeds. Write F₀ for unselected
seed height. Put Q equal to the total height of U outside S and
C=H_B−3a. Up to o(a), C is nonnegative, and

    log n = 7a + F + F₀ + Q + C − A + o(a),    2A ≤ F₀+Q+o(a).

The latter holds because selected even seeds send their odd outputs
to U and cannot hit any selected seed. The top primes need at least
2P₀−A−o(a) additional bits. Selected odd seeds of exponent at least
five can supply at most 5F/2 bits since e/(e−3)≤5/2. Unselected
seeds may supply a further F₀.

Together the nonseed U rows and B rows can supply at most Q+C+o(a)
bits to these top primes. To see this take a small fixed η>0 below
half the least selected limiting log size divided by a. Include in
a cut all nonseed U rows and all B rows with v_p≥ηa. No seed can
pay into those B rows by ReturnSurface. Every B row outside the cut
paying to those B rows or to a top prime has H_p≥ηa−2. Its height
is at most H_p−3v_p+3ηa. The sum of positive parts of H_p−3v_p
over B is C+o(a) by the earlier per-row bounds. To avoid counting
seed inputs into nonseed U, simply allow those U rows their full
output Q and cancel the demand of the included B rows against their
own full height. This bounds the combined payment by

    Q+C+3ηa #{p in B : H_p≥ηa−2}+o(a).

The last count times η tends to zero in the iterated limit. Indeed
pass to limits of the decreasingly ordered H_p/a padded by zeros.
Their limiting sum is bounded, so η times the number of terms at
least η/2 tends to zero by summability. This proves the claimed bound.

Writing D₀=log n−7a, we conclude

    2P₀ ≤ A + 5F/2 + F₀ + Q + C + o(a)
         ≤ 5F/2 + 3(F₀+Q)/2 + C + o(a) ≤ 3D₀ + o(a).

This proves (3).
