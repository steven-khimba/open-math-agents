# A single near-total return forces more than five times the binary exponent

**Proposed conditional theorem.** Use the rational-point case of
[OpenAI's Theorem A](https://github.com/openai/math/blob/main/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L238-L265)
and the written geometric deductions linked below. The external proof and
these deductions have not been independently checked. Logs are binary.

For a unitary perfect n let a=ν₂(n), P=2^a, X_p=p^ν_p(n) and
t_p=ν₂(X_p+1) for odd primes of n. Draw p→q if q divides X_p+1.
Distance means shortest directed distance from 2, allowing infinity.
There exists η>0 such that for all large a,

    max t_p ≥ (1−η)a    implies    log n ≥ (5+η)a.                   (1)

More generally let R consist of all odd primes at distance at least
three and T_R=Σ_R t_p. Let D_K be the sum of the K largest t_p at
distance at least four, padding with zeroes. For fixed ε>0 and K≥1
there exists δ>0 such that for all large a,

    max t_p ≥ εa    implies    log n ≥ 3a + T_R + D_K + δa.          (2)

Thus the selected deeper payments are counted twice. Neither assertion
assumes a bound on n or its number of prime factors. The constants are
ineffective here. Diffuse payments and large n remain possible.

## At distance three a large return is smaller than the first prime

Take 2→q→z→r with log X_q, log X_z ≤ Ca and t_r≥εa. Then uniformly

    t_r ≤ log q − γa                                                (3)

for some γ(C,ε)>0 at large a. In particular t_r/a cannot tend to 1.
We give details of the extension of [ReturnDerivative](ReturnDerivative.md).

Pass to any limiting sequence and a nonprincipal ultrafilter. Write
X_q=q^b, X_z=z^h. By the [reduction and surface case](RateReturn.md#reduction-and-the-surface-case)
b,h are fixed, P,q,z algebraically independent over the small field k,
r algebraic over k(P,q,z), and log q, log z, log r comparable with a.
Only the reduction and surface case are used, before the series argument.
The exponent at r is odd, so t_r=ν₂(r+1). The normalised 2-adic
valuation restricts to P-adic order on k(q,z)(P) by successive
transcendental residues. Consequently for A=(P∂r/∂P)/r fixing k,q,z,

    lim ν₂(A)/a = lim t_r/a = c > 0,     c rational.

Indeed in a Puiseux expansion at the chosen place the first term
of r+1 has exponent c and the Euler derivative multiplies it by c.

The saturated product now has coordinates P,q,z with zero and infinity
boundaries and extra shifts P+1,q^b+1,z^h+1. Include the small
parameters as in [SaturatedPaths](SaturatedPaths.md). Its log canonical
height is a+b log q+h log z up to o(a). Thus repetitions and overlaps
in the product of the three shifts have total log cost o(a), since
q,z are already covered and P contributes only 2 to the support.
On resolving the extension with r the log discrepancy and the extra
reduced components of the divisor of r have height o(a), since
r divides the last shift.

Compare the wedge of the three dlog coordinates with the wedge replacing
dlog P by dlog r, including dlog of the independent small parameters.
Divide both by (q^b+1)(z^h+1). They are logarithmic sections since
dlog q/(q^b+1)=dlog q−dlog(q^b+1)/b and likewise for z. At infinity
multiply both by q^b z^h to remove the cost of the poles of q,z.
Exactly as in [the two-form estimate](ReturnDerivative.md#the-two-logarithmic-forms)
we get log⁺|A|=o(a), with possible finite denominator cost only at
P+1 up to o(a). For a good prime l≠q dividing P+1 once, outside
all overlaps, small parameter supports and contacts with the discrepancy
or extra components, there is just one reduced boundary component met
with multiplicity one. The coordinates q,z,r are units, so all three
logarithmic differentials are ordinary regular there. This cancels
the denominator section's single zero in the logarithmic bundle.
The discarded P+1 weight is o(a) by the preceding estimates. The
prime q occurs once in P+1 since log q is comparable with a. Hence

    log den(qA)=o(a),      c ≤ lim log q/a.

In case of equality qA divided by its actual 2-part has height o(a).
For c=m/l in lowest terms, (qA)^l/P^m then lies in k*. But A would
have a pole over P=∞, impossible for an Euler logarithmic derivative
of an algebraic function with the other variables fixed, by expansion
at infinity. Passing to a sequence approaching equality proves (3).

## The extra cost of a finite set of deep primes

Suppose (2) fails along a sequence with log n≤3a+T_R+D_K+o(a).
Since all odd payments sum to a+1 we have log n≤6a eventually.
Pass to limits of the selected K payments divided by a. Keep just
the primes with positive limits in a set B, so D_K=Σ_B t_p+o(a).
If B is empty [ThirdReturn (2)](ThirdReturn.md#counting-every-prime-beyond-the-second-step)
already contradicts the assumption.

Write W=∏_{p∈R} (X_p+1)/2^t_p. The exact ledger in ThirdReturn gives

    log n ≥ 3a+T_R+log W−o(a).

Every supplier of a prime in B is in R by distance, so M=∏_{p∈B} X_p
divides W. Also log X_p≥t_p−1. It follows that

    log(W/M)=o(a),     log X_p=t_p+o(a)   for every p in B.          (4)

Each p in B is simple. Indeed log p≥t_p−1, so a repeated power
would lose at least log p−1 in the second equality. Between members
of B the arrows strictly decrease the primes, as 2p'≤p+1 for p→p'.
Each has just one supplier. Pass to a fixed finite pattern of arrows.

Follow suppliers backwards from each p in B until the first y in R
outside B. This takes at most |B| steps. Each such y supplies at
least one member of B. Its log full power is comparable with a.
Its exponent is bounded, since if it tended to infinity,
[SaturatedPaths (2)](SaturatedPaths.md) rooted at the odd power X_y
with next coordinate the supplied prime p and prime set {2} would
give t_p=o(a). Thus log y is comparable with a. No prime in R
can supply y, since then y would divide W/M. Its distance is exactly
three, so choose 2→q→z→y for each such y.

Along each resulting path to a member of B the exponents at z and q
are bounded too. If the exponent at z tends to infinity use the same
odd-root argument starting at X_z, then X_y and the first p in B.
The fixed power allowance for the step to X_y is its bounded exponent.
Repeat at q with the now bounded exponent at z. The scales are
comparable with a by divisibility and the caps. Pass to fixed exponents.
The [starting prime argument](SaturatedPaths.md#the-starting-prime)
now gives rational limits for t_p/a for every p in B and t_y/a for
each such y, including zero. Indeed the paths from P have bounded
length and each coordinate divides a bounded power of the preceding
shift. All coordinates after P are odd.

If t_i/a tends to m/l then (2^t_i)^l/P^m has height o(a). Thus all
these powers of 2 are algebraic over k(P). For each i in B or among
the chosen y, (4) gives

    X_i+1 = b_i 2^t_i ∏_{p∈B, i→p} p,      log b_i=o(a).

Induct upwards from the smallest members of B. Every p in B and
then every chosen y is algebraic over k(P). This is where bounded
selection matters, even though R itself is unrestricted.

## Why the resulting paths cannot occur

Fix one chosen 2→q→z→y and a child p in B. If z is transcendental
over k(P,q), take the saturated old model of P,q, including the
shift q^b+1. Adjoin the algebraic y first by finite pullback and
expose its zeros and poles. Now adjoin the independent z-line
with sections 0,∞ and z^h+1=0. The log canonical height increases
by h log z. The new count increases by at most log(z^h+1)−log y+O(1)
because z is covered by q^b+1 and y already counted. This contradicts
log y comparable with a, by [the distinct-prime argument](ThirdReturn.md#a-distinct-prime-cannot-be-counted-twice).

If z is algebraic over k(P,q) but q transcendental over k(P), the
[surface classification](ReturnSurface.md#algebraic-factors-of-qb1)
gives z=F(q) for a nonconstant polynomial over k. Since y divides
F(q)^h+1 and is algebraic over k(P), the [polynomial extension
of the classification](ThirdReturn.md#reduction-to-an-independent-penultimate-prime)
makes y a polynomial in q over k as well. The required nonzero
constant term follows from F(0)>0. Since log y is comparable with a
this polynomial is nonconstant, contradicting algebraicity over k(P).

Finally if both q and z are algebraic over k(P), the entire path
through y to p is algebraic over k(P). The [positive polynomial
argument](ThirdReturn.md#reduction-to-an-independent-penultimate-prime)
applies to the full finite list of integers and their quotients.
Each factor of a successive positive shift is positive at the zero
of the curve parameter, whereas p has residue −1 at 2. This
contradiction proves (2).

## Deduction of (1)

Otherwise take max t_p/a tending to 1 and log n≤5a+o(a).
Seeds pay at most two and distance-two primes pay o(a) by
[ReturnSurface](ReturnSurface.md). Estimate (3) excludes distance
three since log q≤a+o(a). Apply (2) with ε=1/2 and K=1. Both
T_R and D₁ are at least the maximum, a contradiction.

[Lean checks](FifthPower.lean) cover only elementary budget inequalities,
descent and the final constant calculation. [Output](FifthPower.log).

[Finite controls](check_fifth_power.py) verify the ledger on all five
known examples. Only the largest has a prime at distance four or
greater, namely 79. Including synthetic trees and chains gives
[335 selections](fifth_power.log), 314 nonempty. The artificial
chains have no power restriction at their root and test only the
local divisibilities. They are not unitary perfect examples.
