# Joint costs of the first even shifts

Assume [OddChain13](OddChain13.md), including its conditional field
and height inputs. With R the bounded radical rate and Δ its diffuse
part, I obtain

    R ≥ 3−2Δ.                                                       (1)
    If Δ=0, then R ≥ 13/3, sharpened below to 41/9.                  (2)

The second conclusion uses the largest start again, one step beyond
its first even shift. No size cap beyond bounded radical rate is
needed. The external geometric proofs are assumed throughout.

## Joint accounting with a possible Gaussian split

At each start reaching an even exponent write q=(X²−X+C)/B for its
first even vertex, with rate w=2/3^(j+1) and exponent 2-part h.
Write u=ν₂(B)=ν₂(C). Its extra mark is

    P(X)=(X²−X+C)^h+B^h.

As in OddChain13 its roots reduce to zero or one and have distance
valuation t=u+1/h to that residue. Both kinds occur since for each
primitive 2h-th root ζ the equation X²−X=Bζ−C has a root near
each. The polynomial is reduced and disjoint from all odd-chain
marks. The odd powers in comparing starts preserve the denominator
h of t, even at roots reducing to zero. Consequently different h
give disjoint marks.

For h≥4 the polynomial is irreducible in its original variable by
the discriminant norm and fourth-power descent of Thirds13. For h=2
it is irreducible unless 1−4C+4Bi is a square in ℚ(i). In that event
the roots are Gaussian integers z, 1−z and their conjugates, giving
two distinct conjugate pairs. Call this case split.

For two starts write the variable at the earlier one as X^s where
X is the later variable and s=3^d>1. A common root α must obey
both later and earlier equations at α and α^s respectively. If
the later polynomial is irreducible, both types of dyadic root
occur among its conjugates. Thus t_early=s t_late from the zero
branch and t_early=t_late from the one branch, impossible. If
only the later polynomial splits then α^s has degree at most two,
impossible for the irreducible earlier polynomial. Hence overlaps
can only involve **two split quartics**.

An earlier root hit by a later one is a cube of a Gaussian integer.
Process the finite list starting with smallest w. For a newly added earlier polynomial an overlap
then requires its root to be a Gaussian cube. Both z and 1−z
cannot be cubes. Otherwise a³+b³=1 in ℤ[i] with ab nonzero.
Both a+b and a²−ab+b² are units, giving

    3|ab| = |(a+b)²−(a²−ab+b²)| ≤ 2,

a contradiction. The surviving conjugate pair contributes w on
the common subdivision. All non-split shifts contribute hw.
One can equivalently mark just the noncube conjugate pair at
each split polynomial. The chosen pairs are automatically disjoint.

There is extra room at any split. For X=2^m with m odd, X≡−1 modulo 3 and ν₃(X²−X+1)=1. Thus the initial
denominator B₀ is divisible by 3 exactly once. Every non-3 prime
of this value has X of order six, so is 1 modulo 3. In particular
the initial prime q₀≡1 modulo 3, and after one odd step the new
denominator B₁ still has ν₃(B₁)=1 since 3 does not divide q₀+1.
At every step C≡1 modulo 3. A Gaussian square discriminant
1−4C+4Bi must be divisible by 9 since 3 is inert and divides it.
Thus a split requires at least two preceding odd steps.

Count all odd marks through the first even prime or the first missing
mark inclusive. A start with l preceding odd steps reaching an even
prime contributes (l+1)w here. Its extra even mark contributes hw
or at least w in the split case. Thus it contributes at least 3w
in all cases, at least 4w in the split case. Each missing start or
odd-chain exit contributes at least w, and their starting weights
sum to at most Δ by OddChain13. For a finite selection use the
common marked line, clearing small denominators. Each chosen
Gaussian pair is defined over ℚ and its coefficients are small by
the root bound. Unwanted specialisations or coincidences at primes
cost negligible log weight by the small resultants. All marked
values are supported in n up to negligible factors. Exhausting the
starts proves (1).

## A nonsplit quartic persists on the required subdivisions

Suppose h=2 and P is irreducible over ℚ. For a root α put
F=ℚ(i), so α²−α+C=Bi up to choosing i. The quadratic over F
splits at the dyadic completion by simple reduction. A place over
two gives α a unit there, and the other gives it order 2u+1
in the integral normalisation. Thus α/2^b cannot be a square by
the latter place, excluding −4 times a fourth power as well.

Suppose α/2^b is a p-th power for an odd prime p dividing a
fixed subdivision N, with b=m mod N and X=2^m. The unit place
forces p|b, hence p|m. By the roughness assumption the only
possibility eventually is p=3. Then α=γ³ with γ integral.
Writing t,v for the relative trace and norm of γ down to F gives

    1 = t³−3tv.

Thus t is a Gaussian unit and t³−1 is divisible by 3. Its absolute
value is at most two, so t³=1 and v=0, impossible. This proves
irreducibility on every required subdivision by the binomial
criterion, including when C and B vary by termwise specialisation.
In the tight case the entire rate 2w therefore reaches a single
prime q' in the initial field, exactly as in Thirds13.

## Using the largest start under tightness

Now Δ=0. At j=0 the rate is w=2/3. All other starts together
already contribute at least one by (1)'s proof. It suffices that
the largest start gives 5w jointly with those other charges.

For h≥4 this is immediate. It also holds with h=2 and at least
two preceding odd steps if the quartic is nonsplit. If the largest
quartic splits, keep its full quartic and discard all other split
quartics. Each discarded split already has at least three odd-chain
marks, sufficient for its 3w_j charge. This proves the claim also
in this case.

It remains to consider h=2 with zero or one preceding odd steps.
The quartic is nonsplit, and its visible child has the form

    q' = (W²+B²)/(2DB²),       W=X²−X+C,

with D odd of negligible log. If the exponent 2-part h' at q' is
at least two, use only the largest start. The marks through q,
the quartic and the shift (q')^h'+1 contribute at least
(1+2+4)w=14/3. The last mark is reduced because the only possible
finite critical values of q' occur at W=0 or X=1/2, both positive
real values. It cannot meet the earlier odd-chain marks at this
start, where W is real, or the quartic, where q'=0.

If h'=1 the new mark is

    W²=−B²(1+2D).

This also contributes 2w, once we verify disjointness with the other
starts. For any root, (W/C)²≡1 modulo 4 in dyadic valuation since
B/C is an odd rational unit and D is odd. Hence ν₂(W/C−1) is
integral. Indeed the two orders at ±1 sum to an integer at least
two and either both are one or the smaller equals one. Therefore
ν₂(W−C) is integral. At a root Z of any smaller start's even shift
the substitution X=Z^s with s an odd power of three would give
ν₂(X(X−1)) of even reduced denominator, a contradiction.

For an odd-chain mark at a smaller start, Z²−Z+C'=0 with C'≡1
modulo 3. Since (Z+1)²=3Z+1−C', we have ν₃(Z+1)≥1/2, hence
ν₃(Z^s+1)≥3/2 for s a positive power of three. Both conjugates
of W=Z^(2s)−Z^s+C are consequently within valuation at least
3/2 of 2+C. But W is purely imaginary and has trace zero down
to ℚ from the imaginary quadratic field of Z. This would give
ν₃(2+C)≥3/2. For C=1 this is impossible. After one odd step
C=1+B₀, and B₀≡3 modulo 9 since its 3-order is one and all its
other prime factors are 1 modulo 3. Again ν₃(2+C)=1. This proves
disjointness and (2).

## Audit notes

The discriminant norm in [Thirds13](Thirds13.md) uses the even
degree h on passing to ℚ. Its other factor is a nonzero rational
square, as required for fourth-power descent. At two, passing to
the quadratic root does not increase the local ramification index
because both simple residual roots lift in the existing completion.
The last quadratic and linear starts in the finite 3-order case
need the separate root-valuation check given there. Ratios of
rates alone would not exclude a collision there. For [OddChain13](OddChain13.md)
the parity restriction on subdivisions matters for the odd chain.
The joint charge in its equation (4) works because one charges
missing odd marks and later missing marks together, one per start,
before subtracting the base unit. Its shift argument in the final
section is used here with a common odd power across all starts.

I reran the original checks, reproducing 21 norm tests, 113 tower
substitutions, 700 odd substitutions, the parity counterexample,
traces through 1,000 and 50 joined substitutions. As a further check
I tested 1≤C≤12, C≤B≤35 with equal 2-order. After skipping
five split quartics, all 484 substitutions at (N,b)=(3,0),(6,3),
(5,1),(2,1) were irreducible by SymPy. These finite checks do
not verify the field or height hypotheses. The bounded tight
case is still conditional and the conclusions do not imply
finiteness.

## Simultaneous second shifts

In fact under tightness one gets

    R ≥ 41/9,                                                        (3)

and R≥5 if no split occurs, or if all split first-even quartics
occur after at least three odd steps. Here are details avoiding any
assumption that a split cannot occur.

At every start reaching h=2 after zero or one odd steps, include
the extra child shift of the previous section. These are precisely
the starts needing additional weight to reach 5w apart from the
split issue. Write X for the variable of one such short start.
At a root of its extra mark we have

    W²=B²(2Dζ−1),      W=X²−X+C,

where ζ is primitive of order 2h', including ζ=−1 for h'=1.
Recall that ν₃(B)=1 and ν₃(2+C)=1. Every root Z of every type
of mark under consideration satisfies ν₃(Z+1)≥1/2. Indeed the
corresponding quadratic Z²−Z+C' is either zero or divisible by
3 in the ring of algebraic integers locally at 3, since 3|B'
and the right sides involve integral roots of unity and integer
parameters. Use C'≡1 modulo 3.

**Comparison with a later start.** At X=Z^(3^d), d≥1, the
congruence from the preceding section applies at every conjugate,
so W agrees with 2+C to valuation at least 3/2. When h'=1 this
contradicts trace zero as before, now taking the trace in any
field containing Z, or just using an automorphism sending W to
−W. When h'≥2, W/B reduces to a nonzero element of 𝔽₃ and its
square reduces to 1. Hence Dζ reduces to 1. This is impossible
since ζ retains order 2h'≥4 in characteristic three. This deals
also with every pair of extra marks.

**Comparison with earlier odd marks.** Every earlier odd mark
in X is irreducible of degree 2·3^d≥6 by the odd chain's
subdivision argument, including the initial cyclotomic case.
This excludes h'=1 by degree. For h'≥2 the same dyadic inverse
calculation as in Tower12 gives

    ν₂(X(X−1)) = u + (1+1/h')/2.

Indeed (W/B)²−1=2(Dζ−1) has order 1+1/h'<2, so the orders
of W/B±1 coincide at half this value. Subtraction of C/B
instead of 1 preserves it. As before the even reduced denominator
prevents an overlap with an odd mark.

**Comparison with earlier even shifts.** The h'=1 case has
integral dyadic distance valuation, so is disjoint. For h'≥2 the
denominator test forces the earlier exponent 2-part to be 2h'≥4.
Its un-subdivided polynomial is therefore irreducible. If X^s were
an earlier root, its conjugates include both types of dyadic root,
and lift to conjugates of X. The distance order of X is the same
positive number on all these conjugates, while raising X to s
multiplies the order by s at the zero branch and preserves it at
the one branch. This contradicts the single distance order for
the earlier polynomial.

Consequently every nonsplit start now gives at least 5w. A split
start gives at least 3w before the quartic and at least 4w using
the noncube pair. If the largest start is nonsplit we already have
R≥5·2/3+4/3=14/3. If the largest splits, retain its full quartic
and, when the second also splits, retain at least one conjugate
pair from the second. To see the latter, write the second's roots
as z,1−z and conjugates. The two absolute values differ since z
is Gaussian integral. Their squares are distinct positive integers.
Cubing therefore makes the absolute values differ by at least
2^(3/2)−1>1, whereas the first quartic's two absolute values
differ by at most one by the triangle inequality. Hence not both
pairs can overlap. Discard any remaining split quartics for this
estimate. This gives

    R ≥ 5·(2/3) + 4·(2/9) + 3·(1/9) = 41/9.

If all splits occur after at least three odd steps the noncube
pair alone already suffices to give 5w at every split. No disjointness
of two arbitrary split quartics is asserted.
