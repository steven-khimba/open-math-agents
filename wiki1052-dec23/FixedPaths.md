# Many large rows for every bounded path count

Let a=ν₂(n) tend to infinity through unitary perfect numbers with
a bounded number of canonical paths. Use binary logs.

**Unconditional written theorem.** Along a subsequence the number
of odd full powers with log size at least δa tends to infinity for
some fixed δ>0. In particular

    log₂ n / a → ∞.

In fact §6 gives log₂ rad(n) / a → ∞, where rad(n) is the
product of the distinct primes dividing n.

Indeed if the ratio stayed bounded on a subsequence then the
large-row count would be bounded for every fixed δ there. We rule
out precisely this latter possibility. The argument allows arbitrary
incoming fractions, removing the denominator hypothesis in
[PathAccumulation](PathAccumulation.md). It uses neither the
conditional Vojta argument nor a distribution hypothesis on primes.
It does not establish finiteness of the unitary perfect numbers.

Suppose for a contradiction that the large-row counts are bounded
for each δ. Pass to subsequences fixing path labels and the limits
of all top log heights and incoming payment log sizes divided by a.
A top is large if its limiting height H is positive. For each large
top let W be the rational vector space spanned inside the reals by
its incoming log rates, including the binary rate. Its dimension r
is at least one, since the incoming rates sum to H. Call a top
irrationally split if r>1, equivalently some limiting incoming
fraction is irrational.

The main point is §2. By working in narrow ranges of exponents,
we retain sufficiently many algebraically independent parameters
after 2-adic reduction. Auxiliary reductions at the individual odd
primes prevent relations between different payment columns from
spoiling the dimension count.

## 1. Flows and the limiting matrix

The maximum log height is O(a) by the elementary cut in
[FiniteAbsorption](FiniteAbsorption.md#a-long-chain-of-primes-at-comparable-heights).
Take further subsequences as in §1 of PathAccumulation, which uses
only its first two numbered hypotheses. In particular some path has
infinitely many distinct limiting positions. Write

    Xᵢ = 2^sᵢ Cᵢ − Vᵢ

at each large top, where Cᵢ is the odd part of the successor of its
head. Let Sᵢ be the limit of sᵢ/a. Write Pᵢⱼ for the limiting fraction
of top j paid by the head of path i. The binary row supplies the
missing column fractions. Small paths contribute zero limiting
fractions to large tops. In particular

    Hᵢ = Sᵢ + ∑ⱼ Pᵢⱼ Hⱼ.

The column-substochastic matrix P has spectral radius strictly less
than one. Indeed every large top is reachable from the binary row
along positive-rate payments. Otherwise take all unreachable large
paths together. All external inputs to this union have total log
size o(a), including the binary payments. Cancelling internal odd
payments gives the abundance of the union as a rational number with
denominator at most 2^o(a), strictly above one. The same cancellation
shows ∑ sᵢ=o(a) over the union, since the abundance is at most two
and the numerator includes 2^∑sᵢ. Thus every vertex in these paths
has log size at least a fixed positive multiple of a. There are at
most a+1 vertices, contradicting the rational gap above one. Now the
column sums of a sufficiently high fixed power of P are all strictly
less than one, by following those routes backwards to the binary row.
In particular there is a positive vector w with P w < w, for instance
the sum of the powers of P applied to the all-ones vector.

## 2. A residue field and a count of monomials

Use the ordered field K of rational sequences modulo a nonprincipal
ultrafilter and its subfield k of sequences of log height o(a) as in
§3 of PathAccumulation. Inside K the ring of elements with
ν₂(x)≥−O(a) is a valuation ring. Its maximal ideal consists of those
with ν₂(x)/a tending to positive infinity. In its residue field the
finite scaled valuations v(x)=lim ν₂(x)/a give a real valuation.
Take the residue field for this second valuation, denoted by κ.
Equivalently sequences with ν₂(x)≥−o(a) reduce to κ, and have
zero residue precisely if ν₂(x)≥εa for some fixed ε>0 along the
ultrafilter. The field k embeds in κ. Bars denote this reduction.

At each irrationally split top j, choose rⱼ actual payments Yⱼₗ
whose log rates form a rational basis of Wⱼ. They are powers of the
same odd prime pⱼ. Write m for the number of these tops and R for
the sum of their rⱼ. We prove

    trdeg_k k(bar Yⱼₗ) ≥ R−m.                                      (1)

For m=0 this is automatic.

### Uniform valuation gaps

In addition to the scaled valuation at 2 use, separately for each
of these m tops, the scaled valuation

    vⱼ(x) = lim ν_{pⱼ}(x) log pⱼ / a.

Here pⱼ may vary with the sequence. Each construction again gives
a residue field containing k. At vⱼ use only the Y from columns
other than j, which are units there. At 2 use all Y, also units.

For each of these choices there exists ε>0 such that **every**
polynomial in the indicated units with coefficients in k either
has nonzero residue or has scaled valuation at least ε. Here
zero has valuation infinity. Indeed the ideal of polynomial
relations on the residues is finitely generated over k by the
Hilbert basis theorem. Evaluating its finitely many generators
at the original units gives values of strictly positive scaled
valuation or zero. Take ε below all the finite positive values,
or any positive ε if there are none. Every polynomial multiple
has valuation at least as large because the variables are units
and the coefficients have valuation zero when nonzero. Sums
preserve the bound. Fix one common ε>0 for all m+1 choices.

### Narrow boxes

In a monomial in Y, record separately for each top the log rate
of the product of the factors in that column. These m coordinates
add under multiplication. Consider a finite linear combination of
distinct monomials with nonzero coefficients in k whose coordinates
lie in one box of side ε/(2m).

For any of the valuation choices above, if the combination uses
only the indicated units and has zero residue, it vanishes exactly.
Indeed divide out the common minimum power of each pⱼ present.
This does not change the scaled valuation in question. Each
remaining monomial is an integer of log size at most εa/2+o(a),
since within each column it was a power of a single prime and
the spread of the log rates is at most ε/(2m). Clear the finitely
many coefficient denominators of total log size o(a). A nonzero
integer of scaled valuation at least ε would have log size at
least (ε−o(1))a, impossible.

No such combination vanishes exactly either. Otherwise take a
vanishing subsum with the fewest terms, retaining the original
coefficients. Choose a column j where two monomials differ.
Group the subsum by their monomials in column j. The different
column-j monomials have distinct vⱼ by rational independence
of the chosen log rates within that column. Each coefficient of
this grouping is a smaller combination in the other columns,
still in a narrow box. It is nonzero by minimality, and therefore
has nonzero residue at vⱼ by the preceding paragraph. Hence each
coefficient has scaled valuation zero. There is a unique group
of least valuation, contradicting cancellation.

Consequently monomials in a common narrow box are linearly
independent over k even after reduction at 2. Take all monomials
with each exponent between zero and T, for a large fixed integer
T. There are O(T^m) boxes of the given side covering their
coordinates, so one contains ≫T^(R−m) monomials.
Let d denote the left side in (1).
The span of all reduced monomials of degree O(T) has dimension
O(T^d).
For completeness take a maximal algebraically independent subset
of the reduced generators, and a field basis of the finite extension
over their rational function field. Multiplication by each generator
is a fixed rational matrix. Products of O(T) matrices can be put
over a common denominator of degree O(T), with numerator degrees
O(T) as well, giving the bound. This proves (1).

## 3. Separating the free parameters

For each large top j take an integral basis of the additive subgroup
of the reals generated by the incoming log rates. This is free
abelian of rank rⱼ. Represent the basis elements by Laurent monomials
in the actual incoming payments with those rates. Every payment
to this top equals the corresponding Laurent monomial in those
generators times a factor in k. Indeed the quotient is an integral
power, possibly negative, of pⱼ and its log absolute size is o(a).
This includes payments of zero rate.

Choose a primitive integer linear functional on this lattice whose
values on the positive incoming rates are strictly positive and
whose resulting fractions approximate the true limiting fractions
as closely as desired. To obtain it approximate the real basis
values by rationals, clear denominators and remove their common
factor. Use a basis consisting of one element of functional value
one and a basis for the kernel, possible by the integer Euclidean
algorithm. Denote the corresponding monomials by xⱼ and the kernel
parameters by Tⱼₗ. All these elements are 2-adic units. There are
R−m kernel parameters in total, since rationally split tops have
rank one. Write dⱼ for the functional value of the sum of incoming
rates, hᵢⱼ for the value on the payment from i and gⱼ for the value
on the binary payment. Thus

    gⱼ+∑ᵢ hᵢⱼ=dⱼ,      Qᵢⱼ=hᵢⱼ/dⱼ,      Q w < w,

where the last inequality holds by sufficiently close approximation
to P. With coefficients Eᵢ,cᵢ,D in k(T) that are 2-adic units
at the original sequences, we have exact equations

    Xᵢ = Eᵢ xᵢ^dᵢ = 2^sᵢ cᵢ ∏ⱼ xⱼ^hᵢⱼ − Vᵢ,
    2^a+1 = D ∏ⱼ xⱼ^gⱼ.

The coefficients are Laurent monomials in T times elements of k,
including the small payments to small tops.

In κ the first equations for Sᵢ>0 reduce to
bar Eᵢ bar xᵢ^dᵢ = −bar vᵢ with vᵢ in k. Indeed the reverse marks
of rate zero give vᵢ and all other marks have a positive rate
gap from zero by §1 of PathAccumulation. For Sᵢ=0 both Vᵢ
and 2^sᵢ belong to k. Consequently all bar xᵢ are algebraic over
k(bar T). To see this give variable i weight wᵢ/dᵢ. Replacing
its dᵢ-th power by the reduced right side divided by bar Eᵢ
strictly decreases weight by Q w < w. Monomials with exponents
below the respective dᵢ therefore span the generated algebra.
As the bar Y lie in the algebraic extension k(bar T, bar x) of
k(bar T), (1) proves that all bar T are
algebraically independent over k.

## 4. The digit field contributes no new residues

Let F be generated over k by the sequences 2^b with b integral
and |b|=O(a). Put Zᵢ=Vᵢ/2^sᵢ. We claim the T are algebraically
independent over F(Z). For this it suffices to show that any nonzero
polynomial expression B in the binary shifts and digits over k,
of scaled valuation λ, has

    residue of 2^(−floor(λa)) B in k*.

The valuation is finite by log height O(a). Expand into polynomially
many binary powers with coefficients from a fixed finite subset of k.
Their limiting exponent rates lie in a finite union of finite sums
of shifts of the reverse marker sets from §1 of PathAccumulation.
Each set is compact and has no strictly decreasing infinite sequence
since its only possible accumulation point is its maximum. The same
holds for the sums by successively passing to nondecreasing
subsequences in each coordinate. There is thus a gap immediately
to the right of λ. Split the actual terms at a fixed point in that
gap. The upper terms disappear in the displayed residue. The lower
terms have rates at most λ+o(1) uniformly by compactness, so after
scaling their sum has absolute value at most 2^o(a). It has
ν₂=o(a) after scaling, since the upper terms have strictly higher
scaled valuation. Its reduced odd denominator divides the common
denominator of the coefficients, of log size o(a). Thus the scaled
lower sum lies in k*, proving the claim. Clearing denominators
and scaling the coefficients of a proposed relation in T by their
minimum valuation now gives a nontrivial relation in bar T over k,
impossible.

## 5. Differentiation

By §3 of [PathAccumulation](PathAccumulation.md), the field F(Z)
admits a derivation fixing F with all derivatives of Zᵢ nonnegative
and at least one positive. By §4 above extend it fixing all T,
and then extend to K in characteristic zero. The coefficients
Eᵢ,cᵢ,D consequently have zero derivative. Put zᵢ=∂Xᵢ/Xᵢ and
bᵢ=∂Vᵢ/Xᵢ. Then

    (I−M Q) z = −b,      M=diag(1+Vᵢ/Xᵢ),
    ∑ⱼ (gⱼ/dⱼ) zⱼ = 0.

On every nonzero row of Q the head grows exponentially, so
Vᵢ/Xᵢ tends to zero. Hence M Q w < w eventually and the inverse
of I−M Q is entrywise nonnegative by the geometric series.
Thus z≤0. But the column sums give

    ∑ⱼ (gⱼ/dⱼ) zⱼ = −∑ᵢ bᵢ + 1ᵀ(M−I)Q z < 0.

This contradiction proves the claim. The proof is written
mathematics and has not been independently formalised.

## 6. Consecutive prime rows

In fact on a subsequence one path contains a contiguous block of
primes whose length tends to infinity, all with log sizes
(λ+o(1))a uniformly for one fixed λ>0. The total step cost
within the block is o(a). This conclusion, obtained conditionally
in [FiniteAbsorption](FiniteAbsorption.md), now uses the preceding
argument and classical bounds for real linear forms in logarithms.

Indeed a single path contains arbitrarily many rows with log sizes
at least δa. Its total step cost is at most a+1. If there are M
such rows, partition their cumulative costs into ⌊√M⌋ equal
intervals in [0,a+1]. Some interval contains a contiguous block
of growing length with cost o(a). Extract the common limiting
log rate λ using the O(a) height bound. Discard its last vertex
in reverse order so that every retained vertex has a real reverse
step to an odd prime power.

In any such block there are at most two squares. Otherwise two
have cumulative cost difference 2t by parity. Their relation is

    x² = (2^t y)² − V,     0<V<2^(2t)=2^o(a).

The gap below (2^t y)² to the preceding square is exponentially
larger. By [the elementary lifting argument](FixedPowerArms.md#2-small-bases-on-a-pure-path)
every nonsquare proper power in the block must be (2^h−1)^e
for an odd e≥3, with h≥2.

First suppose there are two nonsquare proper powers with
h≥10 log₂ a. If their exponents and base parameters are e,h
and f,k, and the intervening cost is t, then

    (2^h−1)^e = 2^t (2^k−1)^f − V,     0<V<2^t.

Since e,f=O(a), division by the respective nearest powers of
two gives factors tending to one. Hence he=t+kf exactly for
large a. It follows that

    0 < (1−2^(−k))^f − (1−2^(−h))^e < 2^(−kf).

For h<k, the ratio (e/2^h)/(f/2^k)=(he/kf)(k/h)2^(k−h)
is at least two. For h>k the same ratio is at most
(1+o(1))/2 since t=o(a) and kf≫a. Equality of h and k is
excluded by distinct bases. The approximation
1−(1−z)^l = lz(1+O(lz)) thus gives an absolute difference
at least a fixed multiple of f/2^k, impossible since f≥3
and k tends to infinity. So there is at most one such power.

There is also at most one nonsquare proper power with
h<10 log₂ a. Otherwise for two of them with the same notation,

    0 < |(2^h−1)^e (2^k−1)^(−f) 2^(−t) − 1|
        < (2^k−1)^(−f) = 2^(−(λ+o(1))a).

By [Matveev's estimate in Bugeaud, Theorem 2.2](https://ocu-omu.repo.nii.ac.jp/record/2010686/files/00306126-55-2-315.pdf#page=6)
the log absolute value on the left is bounded below by
−O((log a)^3), using three rational inputs, the first two
of log height O(log a), and exponents O(a). This is a
contradiction.

Deleting at most four exceptional vertices leaves a contiguous
prime block of unbounded length, as claimed.

## 7. A consequence with unrestricted path count

For fixed C>0 and positive integer h suppose log rad(n)≤Ca and a is
sufficiently large. Select any h or fewer paths, together with the
binary row. The total log size of payments from these rows to
outside the selection is

    log I ≫_{C,h} a.

In particular, ordering the top log sizes as H₁*≥H₂*≥⋯ and
padding by zeros, we have ∑_{i>h} Hᵢ* ≫_{C,h} a. Indeed payments
leaving the selected paths can go only to outside tops. The proof
even allows the selected paths to be arbitrary contiguous pieces
of canonical paths, with the same bound on the number of pieces.
The crossing payments then include any severed internal steps.

To prove the assertion, suppose log I=o(a) along a sequence.
The complementary rows have abundance O/I, where O is the product
of their payments back into the selection, including powers of two.
This follows by cancelling all internal payments. Their abundance
is at most two, so log O=o(a). In particular all costs on the
complementary rows together are o(a).

Here one needs only a radical bound. First, all selected top log
sizes are O_h(a) by a suffix cut. Order those sizes as
B₁≤⋯≤B_l, l≤h. The input J to the union of pieces i through l is
at most O·(2^a+1) times the product of earlier selected tops, since
only the heads of earlier pieces can pay outside their own pieces.
Hence log J≤a+o(a)+∑_{j<i} Bⱼ. The abundance of this union exceeds
one by at least 1/J. Every vertex of the union has log size at
least Bᵢ−a−1 because total step cost is at most a+1. Thus the
excess is at most 2(a+1)2^(a+1−Bᵢ), using the reciprocal sum
and abundance at most two. This gives
Bᵢ≤2a+o(a)+∑_{j<i} Bⱼ and the height bound follows by induction.

For every fixed δ>0 there can now be only boundedly many selected
rows of log size at least δa. Otherwise the local argument of §6
on one selected piece gives arbitrarily many distinct primes of
log size at least δa, contradicting log rad(n)≤Ca. That argument
uses only the height bound and total cost, independently of any
rows outside the piece.

Extract limits on the selected pieces, discarding any with top log
rate zero. This changes crossing
products by at most 2^o(a) since each discarded piece has odd head
output smaller than its top, and total cost at most one plus the
log size of that top.

Apply §1 of [PathAccumulation](PathAccumulation.md) on the retained
pieces. In its rational gap argument include the entire complementary
abundance in the product of small segments. The extra denominator
divides I and thus has log size o(a), even if some complementary
vertices are large. The selected costs sum to a+1−o(a), and the
omitted factors in that gap argument are only the binary factor
and the selected large vertices. The same proof gives a retained
piece with infinitely many limiting positions. The spectral radius
proof in §1 above works because all inputs from outside the
selection together have log size o(a). In §3 absorb all charges
from outside at a given top into one small factor in k. Payments
to outside also have aggregate log size o(a). All remaining steps
use only the fixed finite list and give the same contradiction.
