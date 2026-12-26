# A shared prime after two steps

## Claim and input

Here is a proposed application of Theorem A of OpenAI's
[Vojta manuscript](https://github.com/openai/math/blob/main/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L238-L249).
The input is the full truncated inequality on smooth projective
varieties over Q with a reduced normal crossings divisor, for rational
points. Its statement has been checked. The external proof and this
application have not been independently formalised here.

Use binary logs. Let H→∞. For i=1,2 let P_i=p_i^d_i for distinct
primes p_i, with log P_i comparable to H and d_i→∞. Let X_i be
distinct primes with X_i | P_i+1. If q is prime and

    q | gcd(X_1+1,X_2+1),       q ∤ (P_1+1)(P_2+1),

then

    log q = o(H).                                                     (1)

No bound on the complementary factors (P_i+1)/X_i is needed.
The case of bounded complementary factors is much easier in the
power-of-two setting of [ShiftedOverlap](ShiftedOverlap.md).
The [stronger form](#strengthening-to-a-full-gcd) below bounds the
log of the full gcd of the two products of shifts by o(H).

## Working with generic sequences

Suppose log q≥cH on a sequence for fixed c>0. Thus log X_i is
comparable to H. Pass to a nonprincipal ultrafilter on the sequence.
In the ultraproduct of Q use the field L of elements of logarithmic
height O(H) and its subfield k of height o(H), with both conditions
understood along the ultrafilter. Height is log max of the absolute
coprime numerator and denominator. These are fields by elementary
height inequalities. The field k is relatively algebraically closed
in L by the rational root bound after clearing denominators.

Here are the details of the use of the exceptional set. Any fixed
finite tuple in L has an integral variety over Q given by its ideal
of polynomial relations. Choose a smooth projective model of its
function field resolving the indicated rational functions and boundary
in characteristic zero. The sequence lifts on an open set. It avoids
each fixed proper closed subset on an ultrafilter-large set by the
definition of the ideal. Heights for fixed ample bundles on the
chosen model are O(H) by rational expressions on an affine chart.
For a boundary D consisting of the reduced support of the zeros and
poles of a list of functions, the truncated count is at most the
log radical of the union of their numerators and denominators plus
O(1). Indeed resolve the maps to projective lines and spread out the
pullbacks outside a fixed finite set. Every place is counted at most
once. Vojta applied for every fixed rational error then gives

    h(K+D) ≤ N¹(D)+o(H),                                              (2)

since the points are rational. This applies separately to each fixed
model used below. There is no uniformity assumption in its dimension.

For any finite list of coefficients from k take a finite transcendence
basis s of the field they generate over Q. All these coordinates have
height o(H). If needed, adjoin the coefficients themselves to the
function field as a finite algebraic extension of Q(s). Whenever a
dependence over k is used, include the coefficients of a witnessing
polynomial. Coordinates independent over k stay independent over
this smaller coefficient field. Characteristic zero allows extension
of partial derivatives through algebraic field extensions.
For the differential argument take the normalisation in the finite
extension followed by resolution. Inequality (2) is applied directly
on that model. It bounds the actual bundle of log canonical forms
there, including any ramification. No descent of forms is assumed.
For the blowups below work on the product itself, taking norms or
eliminating algebraic coefficients first. No ramification estimate
on a cover is needed in that step.

## Comparing logarithmic forms

Let B be a list of coordinates independent over k. Work on a model
with transcendence basis (s,B), possibly adjoining algebraically
dependent coordinates. Use D containing the zeros and poles of the
functions used inside logarithmic differentials. Wedges of those
differentials are sections of K+D by the local normal crossings
description. If J is a subset of B include the shifts u+1 for u∈J
in the boundary. In a top wedge containing dlog u for u∈J one can
independently replace any of them by

    dlog(u/(u+1)) = dlog u − dlog(u+1).

The list of all replacements therefore has projective height
∑_{u∈J} h(u+1) at the point, by the Segre formula. With two such
wedges whose ratio is b, using both lists gives height

    ∑_{u∈J} h(u+1) + h(b).

A system of nonzero sections has image height at most the bundle
height plus O(1) off its base locus, by the local bound for section
norms. Thus whenever N¹(D)≤∑_{u∈J} h(u)+o(H), the ratio b belongs
to k. Zero wedges give ratio zero when the denominator is nonzero.
We always include the wedge of dlog s in these comparisons.

We use the following elementary fact with a characteristic-zero
field F. Suppose t is transcendental over F and y≠0 is algebraic
over F(t). If (t/y)∂y/∂t is a constant b in F, then

    y^m t^n is algebraic over F for some m>0 and integer n.

Indeed the norm of y to F(t) has logarithmic derivative [F(t,y):F(t)]b
with respect to log t, an integer by its order at zero. Clear this
denominator and cancel the logarithmic derivative. Constants of
the derivation on a finite extension are algebraic over F, as follows
also by differentiating a monic minimal polynomial.

First P_1,P_2 are independent over k. Otherwise compare dlog P_1
and dlog P_2 with J empty. More explicitly, on the model with
basis (s,P_1) take as boundary just the zeros and poles of the s
coordinates and both powers. Its count is o(H). The two sections
obtained by wedging each differential with the small-coordinate
wedge have projective height at most h(K+D)+O(1)=o(H) by (2).
Their ratio is the logarithmic derivative, so it belongs to k. The elementary fact
would put a nontrivial monomial in k, impossible at distinct primes
of log power comparable to H.

## Two consequences of saturation on a product of projective lines

Take coordinates (s,B) algebraically independent over Q on a product
of projective lines, with boundary 0 and ∞ for s and 0,−1,∞ for B.
Call the count saturated if N¹≤∑_{u∈B}h(u)+o(H). The right hand sum
is exactly h(K+D) up to O(1). We use two consequences.

**A large prime cannot impose two independent conditions away from
boundary crossings.** At a prime q of log at least cH at which at
most one boundary component is met, the reductions in the residue
ultraproduct cannot have transcendence degree at most |s|+|B|−2
over Q. The residue field has characteristic zero. Otherwise their
locus is integral of codimension r≥2 over Q. At its generic point it
is smooth, either outside D or inside just one smooth component.
Blow it up there and resolve the remaining locus away from this
open set, with boundary the reduced inverse image of D. The log
canonical difference is effective, and on the indicated exceptional
divisor has coefficient r−1 in either case. Indeed outside D the
exceptional divisor is omitted from the boundary, and inside a
single component its multiplicity in the pullback is one. Elsewhere
effectivity follows by pulling back logarithmic top forms.
The lifted point reduces into this exceptional divisor at q by
properness, since the centre condition holds on the indicated open
set after spreading out. This costs at least log q−O(1) in the
height of the difference. Effective divisor heights have local
lower bounds summable over the places off the support. The truncated
count has not changed up to O(1), contradicting (2).

**A polynomial in one powerful coordinate has no large repeated
part away from zero.** For P=P_i and a polynomial g(T) over k with
g(0)≠0 and g(P)≠0, at the other prime p_j we have

    |ν_{p_j}(g(P))| log p_j=o(H).                                    (3)

Here is a direct proof. Take norms of the polynomial over a finite
coefficient extension of Q(s), or use its monic equation over
Q(s)(T) with coefficients polynomial in T. The constant term is
nonzero at zero, and coefficients have denominators from Q(s)
only. On evaluation, all these denominators have log height o(H).
A large positive valuation of g(P) therefore forces one of the
constant term. Negative valuations already cost o(H) by the
coefficients of g. Factor that constant term over Q(s). It suffices
to treat an irreducible polynomial f(T) of degree l>0 other than T,
after clearing denominators and removing content.

For f=T+1 this follows directly from (2) on the projective line,
since log rad(P)=o(H) and log rad(P+1)≥h(P)−o(H).
Otherwise add the horizontal divisor f=0 to the product boundary
for (s,P). Over a nonempty open set of the s-base this is smooth
and disjoint from the other horizontal boundary components by
separability and the exclusions at 0,−1,∞. Resolve the complement.
The log canonical height is at least (1+l)h(P)−o(H). Indeed the
new divisor has degree l in P, and the discrepancy from the
pullback is supported over a fixed proper closed subset of the
s-base. Each such vertical component costs o(H), being bounded by
the pullback of a fixed effective hypersurface containing its image.
The new count is at most h(P)+log rad of the nonzero integer
obtained by evaluating the multihomogeneous f in primitive
coordinates, plus o(H). This integer has log size at most
l h(P)+o(H). Thus its repeated part costs o(H), and even one
copy of p_j costs o(H). This proves (3). Removing powers of T is
also harmless since p_j≠p_i.

## The dependence cases

Write F=k(P_1,P_2). If X_i is algebraic over F then it is already
algebraic over k(P_i). To see this compare the wedges

    dlog P_i ∧ dlog P_j,        dlog P_i ∧ dlog X_i,       j≠i,

including the small coordinates as usual. Take J={P_i}, with the
boundary containing P_i,P_j,P_i+1,X_i and s. Its count is at most
h(P_i)+o(H) because X_i divides P_i+1. Thus the logarithmic
derivative in P_j belongs to k, and

    A = X_i^m P_j^n

is algebraic over k(P_i) for fixed m>0 and n integral. At p_j the
valuation of A times log p_j is n log P_j, since X_i≠p_j by size.
This forces n=0. Indeed take a polynomial equation for A with
coefficients in k[P_i] and nonzero constant and leading terms.
Every nonzero coefficient has absolute log valuation o(H) at p_j
by (3). For n≠0 the term of lowest valuation is unique, impossible.

All nonzero elements of k reduce to nonzero elements at q and the
map is injective, since q has log comparable to H. Thus any
polynomial relation over k among integral coordinates can also be
used at reduction. The reductions of P_i are away from 0,−1,∞ by
size of p_i and the hypothesis on q.

* If both X_i are algebraic over F, specialise their irreducible
  relations over k(P_i) at X_i=−1 after clearing denominators.
  This gives nonzero polynomials in P_i since X_i is not identically
  −1. Both reduced P_i are algebraic over the reduced k. Take s to
  account for all coefficients used. With B={P_1,P_2} the count is
  saturated since the two shifts cost at most the sum of the heights
  and the powers themselves have negligible radicals. The two
  independent conditions at q contradict the blowup conclusion.

* If both X_i are jointly independent over F, take B consisting of
  both powers and both X_i. Their own prime supports are covered by
  P_i+1. The four shifts contribute at most the sum of all four
  heights plus O(1), with a saving of log q from the common prime.
  This contradicts (2) directly.

* Otherwise after relabelling X_1 is transcendental over F and X_2
  algebraic over F(X_1). Compare the wedges with common factors
  dlog P_1 and dlog P_2 and final factor dlog X_1 or dlog X_2.
  Use J={P_1,P_2}. Both X_i supports are covered by the two shifts,
  so the derivative ratio belongs to k. Hence
  A=X_2^m X_1^n is algebraic over F with m>0. Since the X_i are
  distinct large primes this element has height comparable to H.
  Specialising a cleared irreducible relation at A=(−1)^(m+n)
  gives a nonzero polynomial condition on the two reduced powers.
  This works also for n negative since X_1 is a unit at q.
  Take B={P_1,P_2,X_1}. Its count is saturated since X_1 divides
  P_1+1. The relation on the powers and the condition X_1=−1
  at reduction give codimension at least two with only the latter
  boundary component present. This again contradicts the blowup
  conclusion.

In each use of the blowup, the finitely many reduced coefficients
are algebraic over the reductions of the chosen s. All those s
coordinates stay away from their boundary. This finishes (1).

## Strengthening to a full gcd

In fact under the same assumptions on P_i and X_i,

    log gcd((P_1+1)(X_1+1), (P_2+1)(X_2+1)) = o(H).                  (4)

There is no exclusion on common primes, and multiplicities are
included. Here are details of the additional argument. Pass to an
ultrafilter witnessing failure, so one of the four pairwise gcds
has log comparable to H. Each child used in this pair then has
log comparable to H. The independence and logarithmic derivative
arguments above use no hypothesis about q except this size condition
on the children used.

First upgrade the blowup conclusion to a sum. For a fixed closed
locus of codimension at least two in the product, the sum of log r
over primes r reducing into this locus **away from boundary
crossings** is o(H). Indeed apply the same blowup to each irreducible
component on its smooth open part away from crossings. Shrink that
open part so it lies either outside D or inside just one component.
The local lower bounds for the effective discrepancy sum over all
such primes. The remaining proper closed subsets are handled by
induction on dimension. This gives a finite list of fixed models,
so (2) applies, ignoring finitely many bad primes. For a locus
given generically by equations over k take norms of nonzero
polynomials to Q(s), clear denominators, and restrict to the open
set of the s-base where the specialised polynomials remain nonzero.
A nonzero small denominator or leading coefficient costs o(H)
in total log prime support. Thus a pair of separate univariate
conditions on P_1,P_2, or a nonzero condition on these powers plus
X_1=−1 on the three-coordinate product, has the required codimension.
Here X_1 denotes the third independent variable in the latter case.

On any of the saturated products used above with the P_i and possibly
independent children, the count is bounded by the union of the
shift supports plus o(H). Equality to within o(H) in (2) therefore
forces both the repeated parts of each shift and the common log
radicals of any two different shifts to be o(H). For the two-power product the total log support at boundary
crossings is therefore o(H). For products including children
a qualification is essential. A child X_i has a
zero at its own prime, which divides P_i+1 and can therefore give
a crossing at that one large prime at no loss in the union bound.
Such crossings must be excluded separately when a child is among
the coordinates. In all applications below using an independent
child, the primes under study divide that child's **shift**, so they
are never that child's prime. When both children are independent
the union bound itself suffices. The small coordinates and the
two bases p_i cost o(H) in log support.

For two independent children (jointly over F) the union bound thus
proves (4). It also treats the two root shifts and any pair consisting
of a root shift and the shift of a child transcendental over F.

If both children occur and their relative transcendence degree is
one, the argument using A=X_2^m X_1^n above works modulo every prime
dividing both shifts, outside supports of total cost o(H). The
summed blowup conclusion therefore bounds the log radical of their
gcd by o(H), since the primes where P_i+1 also vanishes already
cost o(H) by the union bound with X_1+1. The repeated part of
X_1+1 is o(H) in log as well. This gives the full gcd bound.

Finally, if a child X_i is algebraic over F then it is algebraic
over k(P_i) as proved above. A nonzero polynomial equation over
k in P_i and X_i, specialised at X_i=−1, supplies a nonzero
polynomial f_i(P_i) divisible by X_i+1 after clearing the small
denominators. We may take the polynomial over Q(s) by using the
minimal polynomial over Q(s)(P_i) with finitely many small
parameters incorporated as before. Indeed X_i is algebraic over
that field, and X_i≠−1. For a root shift itself use f_i(T)=T+1.
We are left to compare f_1(P_1), f_2(P_2). Factor both polynomials
over Q(s) and clear small denominators. The factors T contribute
only o(H) to the log gcd by (3) at the opposite base, even after
any fixed multiplicity. For all other irreducible factors the
proof of (3) gives repeated part of log o(H) separately. Each
pair of such factors has common prime support of log o(H) by
the summed blowup conclusion on the two-power product, including
the earlier crossing estimate there. Multiplying by the fixed
multiplicities of these factors preserves o(H). This proves (4).

## Application to the outstanding matching case

Use the exceptional sequence and the trimmed trees of
[VirtualPairs](VirtualPairs.md), with H_i=log P_i, min d_i→∞,
and the o(h) target set T covering all large shared outputs from
the selected trees. Fix τ>0. Then all but o(h) of these trees have
**no** payment to q∈T with log q≥τH_i from either the root or a
simple child directly supplied by P_i+1.

Indeed the root exceptions number o(h) by the direct overlap
estimate of VirtualPairs summed over T. Discard these trees.
For each remaining q such a child forces log q≤H_i, so H_i lies
between log q and (log q)/τ. If two remaining trees use the same q,
take H=max(H_i,H_j). Their roots are powers of distinct primes and
their children are distinct by unique supply. The root exclusions
ensure q divides neither P_i+1 nor P_j+1. Thus (1) excludes every
such pair eventually, by taking a sequence of violating pairs if
necessary. There are only |T| remaining possible trees of this kind.

In particular, if the number of distinct targets per tree stays
bounded, then for all but o(h) trees a large shared output must
occur after at least two intermediate steps. To see this, the
lower bound on the boundary radical in VirtualPairs gives a prime
of log at least a fixed proportion of H_i. A repeated nonsplit
child cannot mediate such an output in the first step. Its log
power is o(H_i) by the radical defect of P_i+1 and the O(log a)
lifting loss on that edge. For a selected nonsplit approximation
outside Q the same bound follows from the additional o(H_i)
incoming allowance in VirtualPairs, provided the selected
payment itself contains a repeated factor. If the selected
payment is a single copy of a base of log comparable with H_i,
that allowance precludes any additional copy. Here the bound on
the target count concerns the large shared boundary primes in T.
Without that extra bound the weight could be distributed among many
smaller targets. Longer paths remain possible in either case.

## Small coefficients and composite children

The following version of (4) makes the path consequence stronger.
Keep P_i as before, and use positive rationals

    R_i=P_i/c_i,    Z_i=M_i/w_i,

where h(c_i)+h(w_i)=o(H), M_i are positive integers of log O(H),
and M_i divides b_i num(R_i+1) for a positive integer b_i with
log b_i=o(H). Here num is the reduced positive numerator. Then

    log gcd(num(R_1+1) num(Z_1+1), num(R_2+1) num(Z_2+1)) = o(H).      (5)

As for (4), a failure forces one of the four cross gcds to have
log comparable to H. Pass to limits for log M_i/H. An index of
limit zero has a child shift of height o(H), so that shift can
be dropped. Keep its root. The root-root comparison uses the
saturated pair. Root-child and child-root use either saturation
or (3) and the summed blowup for two univariate conditions.
Child-child uses these same bounds or the mixed three-coordinate
blowup. These are all the changes required in those arguments.

* Use the R_i as the two initial coordinates. Their radicals,
  including denominators, are small. Independence follows from the
  same argument since multiplying by small elements cannot put a
  nontrivial monomial of the original powers in k. The full radical
  of R_i+1 costs at most h(R_i)+o(H) and the repeated part of its
  numerator costs o(H) by (2). The same holds for any independent
  child shift. A denominator of any of these coordinates costs
  o(H), even counting multiplicities.
* For every child used in a hypothetical large gcd we have
  log M_i comparable to H. The supports needed for the differential
  comparisons are covered up to a total of o(H). Also
  log gcd(M_1,M_2)=o(H) from the saturated two-root product,
  since the two shifts there have repeated parts and common support
  of log o(H). Thus Z_2^m Z_1^n has height comparable to H for m>0.
  And |ν_{p_j}(Z_i)| log p_j=o(H) for j≠i by the repeated part
  bound on R_i+1 and log p_j=o(H). Meanwhile
  ν_{p_j}(R_j) log p_j=log P_j+o(H). Equation (3) for polynomials
  at R_i follows by substituting T/c_i in the original polynomials
  and using (3) for P_i. This gives exactly the same exclusion of
  dependence on the opposite root.
* Reduction at common prime factors of the two shift numerators
  puts both coordinates at −1, away from their zeros and poles.
  The summed blowup argument applies unchanged. In the final
  polynomial divisibility step use bihomogeneous forms on the two
  projective lines. At a reduced child [a:b] the difference between
  evaluating at [a:b] and [−b:b] is divisible by a+b, which is
  coprime to b. Thus the same divisibility holds with multiplicity
  for the specialised numerator, allowing for small denominator
  clearing factors. The repeated-part proof for irreducible
  polynomials works on the R_i projective lines directly, with
  both the zero and infinity coordinates allowed as separate
  factors. Infinity costs o(H), and the only large part at zero
  comes from p_i, covered by (3) at the opposite root.

## Two large complementary factors on one path

Return to the trimmed trees of VirtualPairs with uniformly bounded
size B. Fix τ>0. For any fixed ρ>0, eventually on all but ρ h trees, on **every** path
from P_i to a final payment to q∈T with log q≥τH_i, at least
two different edges **before** the final payment have complementary
factors of log size ≥γ H_i, for a fixed γ>0. A complementary factor
here is the part of the parent's shifted value left after its payment
to the next vertex, including its power of two. This includes an
arbitrary number of intervening edges up to the tree size bound.

Here γ may depend on ρ and τ. A cutoff tending
to zero sufficiently slowly leaves o(h) exceptions. We do not infer
a single uniform positive γ for a vanishing fraction of exceptions.

Suppose ≥ρ h violations persist for arbitrarily small cutoffs along
a subsequence and choose cutoffs tending to zero. Choose one path
per violating tree. For a terminal q the heights H_i are between
(log q)/2 and (log q)/τ for large indices, by the height bound
in VirtualPairs. Since |T|=o(h), two trees use the same q. Use
H=max(H_i,H_j), so both heights are comparable to H.

On one of the chosen paths write its successive values as
V_0=P_i,V_1,…,V_l, with q dividing V_l+1. On internal edges write

    V_{t+1}=I_t(V_t+1)/D_t,

where D_t is the complementary factor and I_t is the additional
input at the next row. We have log I_t=o(H) by selection outside
Q and the lifting bound at the virtual root. Except possibly on
one edge, log D_t=o(H). Any consecutive stretch of such small
edges therefore has

    V_end+1 = a(V_start+c),

with a,c positive rationals of height o(H), by affine composition
over bounded length. For an empty stretch take a=c=1.

If there is no exceptional edge this puts q in num(P_i/c+1),
since q has log comparable to H and cannot occur in any small
coefficient. Use M_i=w_i=1 in (5). Otherwise apply the identity
to the stretch before the exceptional edge, giving
V_t+1=ac(R_i+1) with R_i=P_i/c. The next integer M_i=V_{t+1}
divides I_t num(ac) num(R_i+1), as seen by clearing denominators.
Apply the stretch identity after that edge to put q in
num(M_i/w_i+1) with h(w_i)=o(H). This is exactly (5) on the
two selected paths, a contradiction.

Thus, if a positive fraction of h trees pay even one such large
target, a positive fraction of h trees each need at least two
substantial complementary factors along a single path. The earlier
short-residue argument allowed an unrestricted large cofactor
to stop the analysis at its first appearance. This conclusion
still allows two such factors, or distribution over many small
targets. See [the second generation](VojtaChildren.md) for a
consequence when there are boundedly many targets.

