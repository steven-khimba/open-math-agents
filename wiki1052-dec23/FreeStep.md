# A power bound after dropping the largest binary cost on each seed path

Let n be unitary perfect, a=v₂(n), Y=2^a+1 and X_p=p^v_p(n).
Use binary logarithms. For each prime p of Y start at its full
power P=X_p, even if it has other suppliers. At any row X take
**any one** odd full power X' dividing X+1 as the next row, or
stop. The paths are disjoint by the unitary perfect identity.
A seed cannot be an internal vertex, since part of it comes from 2.

On a link write X+1=2^g d X', with d odd. At the final row use
X'=1 so X+1=2^g d. Thus d contains all odd factors paid outside
the chosen path at that step. Put b=0.51381. On **each** path
omit one g of our choice, in particular a largest one. Define

    Z = ∑ (log d)^b + ∑_{g≥9, not omitted} g^b.                     (1)

The first sum counts every row on the chosen paths, including the
row of the omitted g. All omitted g may be arbitrarily large.

**Result.** Uniformly in the choices, for sufficiently large a,

    Z ≥ a^0.37845.                                                (2)

The same holds if the selected paths cover only a fixed positive
fraction of log Y in seed payments. In particular, if every seed
follows a whole unary chain to a Mersenne prime and at most one
step on each path has g≥9, there are only finitely many solutions
of that type. No bound on the number of paths is assumed.

The theorem counts just one route out of each seed. At a branch
one can minimise the remaining cost over the children. A large
payment outside the route can still satisfy (2). The bound does
not apply to the sum over split payments alone.

**Inputs.** The proof uses the finite path bound in [EightSteps](EightSteps.md),
[the base-2 Artin density input](ArtinForest.md#inputs-and-provenance),
and [DenseDivisibility](DenseDivisibility.md), which uses Dedekind zeta ERH.
The [three-term bound](SeedTrinomial.md) uses a second resultant
to treat extra supply without abc. The global estimates are written
implications of the stated inputs.

## 1. Bounding the gaps between runs

Read a path upwards from the dummy 1 by maps y ↦ 2^g d y−1.
Its cost at a step is w=g+log d. A unit step has g=d=1.
Use c=0.53949 and r=1/b. The only numerical condition below is

    2^r > 2+1/c.

On one path write W=1 plus its contribution to (1). Split it
immediately before and after the omitted step, of binary cost t.
The total of w^b over nonunit steps in the two remaining pieces
is O(W). Indeed the steps with g≥9 or d>1 cost this much by
subadditivity, and they cut the remaining steps into O(W) stretches
with g≤8 and d=1. Each stretch contains O(1) nonunit steps by
[the finite path bound](EightSteps.md#counting-nonunit-steps).

Call a maximal run of ones long if its length is at least the
absolute threshold of [AllRuns](AllRuns.md#uniform-modulus-by-excluding-two-squares).
Increase the threshold if necessary. Two long runs of lengths
h,k have their endpoints 1 modulo a common odd Q with
log Q≥c min(h,k). Apply the maps **between** them starting
at 1. The result is 1 modulo Q and exceeds 1 because the gap
contains a nonunit step and subsequent steps preserve strict
inequality. It is at most 2 to the power of the total gap cost.
Therefore

    gap cost ≥ c min(h,k).                                       (3)

Gap cost includes intervening shorter runs. Only the induction
parameter below omits the unit steps.

The argument also works from the initial dummy 1 to a long run
with the run's full length on the right, since the path cannot
start by 1 ↦ 1. Regard the dummy as a left boundary of infinite
length. Work separately on the two pieces. Runs cut by t are
regarded as maximal within their own piece.

Consider a gap between two such boundaries at least as long as
every long run in the gap. If u is the sum of w^b over nonunit
steps inside, the total gap cost is at most K u^r with an absolute
K. In the absence of long runs, short runs cost O(1) per nonunit
step, including at the ends since this gap contains a nonunit.
Also ∑ w≤u^r on the nonunit steps. Otherwise split at a longest
interior run. The two gaps have costs A,B and nonunit sums x,y.
They qualify for induction, and the intervening length is at most
min(A,B)/c by (3). For x≤y we have

    A+B+min(A,B)/c ≤ K[(1+1/c)x^r+y^r] ≤ K(x+y)^r,

since (1+z)^r−z^r increases for z≥1. This proves the claim.

On a side with just one boundary at least as long as all remaining
runs, move away from it to a longest remaining long run. Its
intervening gap satisfies the two-boundary claim and pays for the
run by (3), at an extra factor 1/c. Repeat with that run as the
new boundary. The gaps are disjoint, so the sum of the r-th powers
of their nonunit sums is at most the r-th power of the total.
A final tail with only short runs costs O(1+u^r). Thus the entire
piece below t has cost O(W^r), starting from the dummy. Above t,
set aside a longest long run, of length h, and apply the one-sided
argument in both directions. If there is none put h=0. In total,

    ∑ w − t − h ≪ W^r.                                            (4)

## 2. Two bounds for the same payment

Let M be the payment p^v_p(Y) into the top P. Put E=K₁ W^r for
a sufficiently large absolute K₁. If h>0, write z for the input
of the set-aside run. By (4), composition through the omitted step
and up to z yields z−1=F 2^t−G, with F,G positive integers of
log size O(E). Indeed the input to the omitted step is a positive
integer with log O(E). Its coefficient is multiplied by the odd
part there and the multipliers before the run. The constant term
begins with −1 and each later subtraction keeps it negative.
Write the maps after the run as y ↦ U y−v, where 0≤v<U by
induction and log U=O(E). Thus

    P = U 2^h (F 2^t−G) + U−v = A 2^(t+h) − B 2^h + C,          (5)

with A=UF, B=UG, C=U−v. Here G≥2, so B>C≥1. For h=0
use the entire piece above t before the empty run and U=1,v=0.
Take K₁ large enough that log(2ABC)≤E in both cases. We have
t+h≤a+1 by the binary valuation identity. For large h the
run modulus forces ≫h/log h primitive-root primes dividing
z−1 and hence A 2^t−B. The [three-term bound](SeedTrinomial.md)
therefore gives

    log M ≪ a^(2/3) W^(r/3).                                      (6)

For the second bound take η=0.00005. We have

    h ≪ E^(2+η) + (log(2a))^J                                     (7)

for a fixed J. For t≤2E this follows from log z≪E and the run
modulus. For t>2E divide F 2^t−G by 2^v₂(G). The remaining
expression is an odd positive coefficient times 2 to a positive
power t+v₂(F)−v₂(G), minus an odd positive coefficient.
Both coefficients have log O(E) and the exponent is O(a+1).
Apply [DenseDivisibility (4)](DenseDivisibility.md#application-to-chains-of-odd-prime-powers).

Now P=2^(t+h) A−(B 2^h−C). Both coefficients have log O(E+h).
By the [one-dimensional order argument](SeedPathMass.md#2-a-bound-on-each-payment),

    log M ≪ √a [ W^(r(1+η/2)) + (log(2a))^J ].                  (8)

To check the possible zero in that argument, when t+h=O(E+h)
we can use log M≤min(a+1,O(E+h)) directly. Otherwise strip powers
of two from the two coefficients, absorbing the difference of
their valuations into the main exponent. If the odd coefficients
coincide then P, which is odd, is a multiple of 2^j−1 for a large
j. This is impossible for a prime power over Y as in SeedPathMass.
The additive O(E+h) from approximation can be absorbed using
log M≤a+1. Increasing J harmlessly gives (8).

## 3. Summing without a path count assumption

Put x=1/[6r(2/3+η/2)] and γ=1/3+x(1−r/3)>0.37845.
For W≤a^x use (8), and for W≥a^x use (6). Since r/3<1
and r(1+η/2)>1, these meet at

    log M ≪ a^(1−γ) W.

Indeed 1/2+x[r(1+η/2)−1]=2/3+x(r/3−1)=1−γ.
The fixed logarithmic power in (8) fits since γ<1/2.

Every path contributing positively to Z contributes at least one.
On such paths W sums to at most 2Z. A zero-cost path has all d=1.
If its terminal g is ≤8 the terminal X=2^g−1 is one of
3,7,31,127, so there are at most four such paths and their W=1.
Otherwise its terminal g was omitted and all links have g≤8.
By [SeedPathMass](SeedPathMass.md) these latter paths together
carry o(a) bits. Hence on any family covering at least δa bits
of Y for fixed δ>0,

    δa ≤ o(a) + O(a^(1−γ)(1+Z)).

This gives Z ≫_δ a^γ, and the strict exponent margin proves (2).
For bounded a the usual fixed-support-count finiteness follows
from the binary budget and [integer prefix gaps](TwoSteps.md#counting-rows-even-with-arbitrarily-large-payments).

## Checks

[Python controls](check_free_step.py) check 75,379 omissions,
including 57 path covers across the five known examples plus
synthetic words. See the [transcript](free_step.log). The
[Lean file](FreeStep.lean) checks seven local facts including
the affine expansion, two degree inequalities and the rational
exponent calculations for paths and trees. See the [axiom
output](FreeStep.log). The analytic and global deductions are
not formalised.
