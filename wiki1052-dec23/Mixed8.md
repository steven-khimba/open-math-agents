# External radical of finite groups and comparable split payments

**Conditional result for review.** This uses the rational-point
truncated Vojta and torus inputs of [PrefixTorus](PrefixTorus.md),
the common-factor argument of [Mixed6](Mixed6.md) and the model
and differential estimates of [Mixed7](Mixed7.md). The geometric
arguments and external inputs have not been independently
verified here. Logs are binary.

Take a unitary perfect n, m = ω(n), L = log log n, X_v = v^{e_v},
H_v = log X_v and h_v = log v. Draw a payment v→w precisely
when w divides X_v+1. Count all suppliers including 2.

For every ε > 0 there is a fixed B such that at all but
εm + O_ε(1) integer indices j between 1 and L there is an odd
supplier v paying an odd prime w with **at least two suppliers**
and

    H_v, h_w ∈ [2^j/B, B 2^j].                                       (1)

The comparable payments have bounded multiplicity. There is no
upper bound on log n in terms of a = ν₂(n). In particular when
m = O(L) these payments contain a matching of size ≫ L. More
generally the same assertion with exceptional allowance ηM
holds for the M indices in the more general formulation of
[Mixed7](Mixed7.md) for all sufficiently large examples. Thus
when m = O(log a), a matching of order log a is forced in the
lower bands of [PrefixPaths](PrefixPaths.md) as well.

The lower-band statement and much of its mechanism already
appear in [SpineMatching](SpineMatching.md) and
[SpineFields](SpineFields.md), including the finite-tree support
lemma. The argument below also treats scales above the binary
row and uses a different final differential comparison that
does not require a parent for each infinite vertex. The new
[finite-group estimate](#a-finite-group-cannot-absorb-the-radical-of-a-repeated-row)
below imposes an additional exit requirement on the split
targets, without any sparsity or global size hypothesis.
The [descendant test](#what-must-happen-after-a-split-payment)
requires either a large exponent or arbitrarily many distinct
reachable vertices near a selected split payment. A bounded
first exponent also requires a further split payment. These
conditions do not exclude the split payments themselves.

## Setup and notation

Use the bad-scale selection at the start of Mixed7 with only
the first alternative forbidden. All the sparsity conditions,
the degree condition and the exclusion of two infinite children
hold as there. Discard scales close to the binary row so that it
is invisible. Write T = 2^j for the scale, ρ(f) for the limit of
log |f|/T and b(f) for the limit of rational logarithmic height
divided by T. Use its ordered sequence field, the small subfield
k, the group U of nonzero elements with log radical o(T) in
numerator and denominator, and K the relative algebraic closure
of k(U). Limits are along a fixed nonprincipal ultrafilter.

At a visible row X, meaning 0 < ρ(X) < ∞, retain all recipients
of positive base rate. These are whole payments with smaller
full power, and there are finitely many children. As in Mixed7,

    X + 1 = d ∏_{children} X_w,       d ∈ U a positive integer.        (2)

The resulting forest has at most one infinite child subtree at
any vertex, by pruning the finite forests before taking limits.
Every infinite descent has rates tending to zero. Call a row
active if its descendant tree is infinite, and finite otherwise.
All finite rows belong to K by (2). Every active row has exactly
one active child, so the active rows form disjoint directed
chains. Two rows on the same chain are related by an invertible
affine substitution over K, since their side subtrees are finite.

Write Y = Y_0, Y_1,… down one active chain. Let

    a_i = d_i ∏_{finite children of Y_i} X_w,
    D_0 = 1,      D_N = ∏_{0≤i<N} a_i,      B_N = Σ_{0≤i<N} D_i.

Thus a_i,D_N,B_N are in K and

    Y_i + 1 = a_i Y_{i+1},    Y = D_N Y_N − B_N,
    ρ(D_N) = ρ(Y) − ρ(Y_N).                                          (3)

The change from Mixed7 is that D_N need no longer be a fixed
element of K times an element of U as N varies.

## Active powers are outside K

Suppose Y ∈ K. Then all Y_i ∈ K by (3). Every integral member
of K is a finite sum of U terms with negligible individual
denominators by parts 2 and 4 of PrefixTorus, using its local
term comparison. Collect proportional terms over k. In any
finite calculation these are Laurent polynomials in a basis
for a finitely generated subgroup of U modulo k*. Such a basis
is algebraically independent by part 3 of PrefixTorus.
Terms have nonnegative rates, no term exceeds the rate of the
integer, and each individual term has height rate bounded by
that of the integer. All assertions persist on enlarging the
group, since distinct characters stay distinct.

Every finite row has one leading monomial, with positive
coefficient, by induction in (2). Indeed at each step subtracting
one does not affect the positive top rate. The same holds for
all Y_i. Their top parts differ along the chain by monomial
multipliers, by (3). The ratio of any two top terms at Y_0
therefore has height rate bounded by 2b(Y_N) for every N.
It belongs to k, contrary to collection unless there is just
one top term. Its sign is positive since the integer is positive.

Write P_v for that positive top term at each vertex and
G_v = X_v/P_v, using the same notation for the chain. For a
chain row one has exactly

    G_{i+1} = (G_i + 1/P_i) ∏_{finite children w} G_w^{-1}.            (4)

Every finite subtree gives a positive expansion of G_w^{-1}
to arbitrarily low fixed rate, with constant term one and all
other terms of negative rate. Indeed
G_w = ∏ G_child − 1/P_w, so invert by the geometric series
after pulling out ∏ G_child. The expansion parameter has rate
−ρ(X_w) < 0 and is positive. Only finite trees and finite
accuracy are used.

Choose η > 0 so every term of G_0 other than one has rate
less than −η. Take i with 0 < ρ(Y_i) < η, and then N > i with
ρ(Y_N) < ρ(Y_i). Iterating (4) up to N with error of rate
less than −η yields, in the range of rates above −η, only
positive terms, including 1/P_i. But every term of G_N has
rate at least −ρ(Y_N). This contradicts rate separation at
−ρ(Y_i). Thus every active row lies outside K. In particular
its base prime has positive rate and its exponent is bounded.

## A fixed element of K meets only finitely many finite rows

For each finite row X let p_X be its prime, assumed of positive
base rate. For any fixed f ∈ K*,

    ν_{p_X}(f) ≠ 0   for only finitely many such X.                    (5)

Here the moving order is a bounded integer, identified with
its eventual value along the ultrafilter. First, every f ∈ K*
is a ratio of two finite U sums by the finite étale torus step
in PrefixTorus, before using any denominator condition.
Indeed the characters after descent have fixed powers in U,
so they are themselves in U. Fix such a presentation and let
s be the number of terms in its numerator times the number
of terms in its denominator.

For any finite list of rows as in (5), take a common Laurent
torus for this presentation and the multipliers in all their
finite trees. Use positive representatives for the basis.
Each X is a Laurent polynomial by (2). If ν_{p_X}(f) ≠ 0,
then X and the product P of the fixed numerator and denominator
have a common nonunit Laurent factor. In fact one polynomial
value of the fixed presentation has positive order there,
since the monomials and all nonzero small coefficients are
p_X-units. Coprime Laurent polynomials have negligible common
log numerator away from the torus supports by the ideal
argument of [Mixed6](Mixed6.md#a-rational-function-of-independent-powers).
That argument works for arbitrary independent U coordinates
by using only primes outside their supports. The toric axes
have negligible local cost there, and the same principalisation
on the open torus applies.

Moreover each nonunit irreducible factor of X contributes
positive log rate in numerator outside the supporting primes
of the finitely many monomials and coefficients. By the local
term comparison of PrefixTorus at those primes and infinity,
this rate equals the projective height rate of its terms, which
dominates the positive height rate of a ratio of two distinct
terms. To see the equality, sum the logarithm of the maximum
term norm at the old places. The total change on replacing
the maximum by the norm of the sum is o(T). Outside the old
places all terms are units, so the product formula gives the
stated numerator rate. Since X is a prime power, all its
nonunit factors must vanish at p_X. The coprime estimate
therefore makes them associates. Factors from distinct rows
are nonassociate.

Finally specialise the positive torus coordinates to integral
powers of one positive variable t. Choose the integer exponents
so that every multiplier d with positive rate specialises to a
positive constant times a strictly positive power of t, and
so that distinct monomials of P have distinct exponents.
This is possible by perturbing the vector of real rates within
the finitely many strict inequalities and avoiding finitely
many hyperplanes, then clearing denominators. A multiplier of
rate zero belongs to k, since it is an integer.

Each selected X has a positive root in this specialisation
over the real closure of k. For a leaf the multiplier has
positive rate. At an internal row the value is −1 at a positive
root of any child and tends to positive infinity for large t
by (2). Thus its nonunit factor supplies a positive root.
The distinct selected factors all divide P, so positive roots
of P counted with multiplicity number at least the number of
selected rows. A nonzero Laurent polynomial with at most s
terms has at most s−1 positive roots counted with multiplicity,
by Descartes' rule after clearing powers of t. This proves (5).

## The limiting products on different active chains

For each active chain representative Y choose a positive integer
sequence A = A_Y by diagonalising D_N so that

    b(A/D_N) → 0    as N → ∞.                                       (6)

Indeed for M ≥ N the quotient D_M/D_N is an integer of rate
at most b(Y_N). Use increasing finite prefixes on nested
ultrafilter-large sets, enforcing the individual rates to
accuracy 1/j through the jth prefix. At each fixed N, A is
divisible by D_N in the sequence field sense. In particular
for any moving prime p of positive rate, ν_p(A) equals ν_p(D_N)
for all sufficiently large fixed N by (6). The product A is
unique modulo multiplication by k*, again by (6).

Call a chain branching if infinitely many of its rows downwards
have a finite side child. Otherwise A belongs to K, since
D_N from some point on is a fixed K factor times a U factor.
Indeed after dividing by that fixed factor, (6) makes the log
radical rate zero. On a branching chain there are infinitely
many distinct finite side children, each with a prime of positive
rate. Their primes divide A and divide no limiting product
for a different chain. This follows by disjointness of the
whole subtrees, (3), (6), and the small support of all d_i.

**Claim.** Limiting products from distinct branching chains are
algebraically independent over K.

We use the following residue observation for finite independent
lists over K. A coordinate may be an active power or a limiting
product. At a positive-rate prime p on a finite side subtree of
another chain, assume each coordinate has a representation

    W_j = C_j t_j + E_j,     C_j,E_j ∈ K,
    ν_p(C_j) = 0,     ν_p(E_j) ≥ 0,     ν_p(t_j) = 0,                  (7)

with Σ b(t_j) arbitrarily small. For a limiting product use
C_j = D_{j,N}, t_j = A_j/D_{j,N}, E_j = 0. For an active power
use (3) and its deep descendants. The conditions hold for
other chains because no other chain uses that side prime.
If the restriction of ν_p to K is nontrivial, the reductions
of these W_j are algebraically independent over the residue
field of K.

Indeed take any proposed relation over that residue field,
lift its finitely many coefficients and include a witness to
the nontrivial valuation. Model these and the coefficients of
(7) on a saturated old model over a finite U torus as in
[Mixed7](Mixed7.md#only-finitely-many-active-primes-in-the-lower-numerator).
Expose the functions and their zeros and poles. The old centre
lies on s₀ ≥ 1 boundary components. Adding the t-lines with
axes costs slack at most Σ b(t_j), and those axes miss the
centre. The relation gives a further independent condition
since the affine changes in (7) are invertible in reduction.
The centre has codimension at least s₀+1. A blowup at its
smooth generic locus has positive log discrepancy and costs
at least ρ(p), contradicting the choice Σ b(t_j) < ρ(p).
Here and below zero coefficients require no exposure.

To prove the claim take a minimal dependent list of products,
and a polynomial relation in the first with nonzero constant
coefficient polynomial in the others. Choose one of the
infinitely many exclusive primes p for the first product,
avoiding all nonzero coefficients by (5). The prime belongs
to a finite row X ∈ K, so ν_p is nontrivial on K. The other
products are independent by minimality and have independent
reductions by (7). But reduction would kill the nonzero
constant coefficient polynomial. This contradiction proves
the claim, including the case of one product.

## Active powers on distinct chains

In any finite minimal algebraic dependence over K among active
powers on different chains, **all chains are eventually unary**.
In that case the dependence is affine linear.

To see this take a minimally dependent list Y_0,…,Y_r. For
each use (3), denoting its descendants by y_{i,N}, its
multipliers by D_{i,N}, and its limiting product by A_i. Use
Y_1,…,Y_r as basis, write ∂_j for differentiation in Y_j over
K and the other basis entries, and work in the relative
algebraic closure E of K(Y_1,…,Y_r) inside the sequence field.
Every m_i = ∂_i Y_0 is nonzero by minimality and separability.
Equation (3) of Mixed7 for the independent tiny coordinates
y_{1,N},…,y_{r,N} gives

    m_i = c_i A_0/A_i,        c_i ∈ k*.                              (8)

Indeed the identity there expresses m_i as D_{0,N}/D_{i,N}
times a quantity of height rate tending to zero. Now apply
(6), so the fixed ratio m_i A_i/A_0 has height rate zero.

More generally for any nonzero f ∈ E the same log-form
comparison gives

    b(A_j ∂_j f/f) ≤ 2 b(f),                                         (9)

where a zero value is allowed. As in (5) of Mixed7, use
(A_j/D_{j,N})/y_{j,N} as the prefactor on the tiny-coordinate
log derivative, then send N to infinity. The product A_j
need not be in E for this height comparison. If f is a
multiplicative limit of K elements, meaning b(f/f_N) → 0
for some f_N ∈ K*, apply (9) to f/f_N. We obtain

    A_j ∂_j f/f ∈ k.                                                 (10)

This applies to every m_i by (8).

If all chains branch, the r ratios A_0/A_i belong to E by (8).
Together with any one A_j these generate all r+1 independent
products over K. Since E has transcendence degree r, no A_j
belongs to E. Equation (10) thus forces every ∂_j m_i to be
zero, which makes the ratios belong to K, impossible.

If there are both kinds, choose Y_0 on a branching chain and
Y_j on an eventually unary chain. Then A_j ∈ K. Equation (10)
makes ∂_j m_i/m_i constant over the Y_j-line for every i.
This constant must be zero. In fact for a nonzero algebraic
function of one variable with constant logarithmic derivative,
taking its norm gives a nonzero rational function with logarithmic
derivative a positive integer multiple of that constant. A
rational logarithmic derivative tends to zero at infinity.
Commuting the partial derivatives now gives ∂_i m_j = 0 for
every i, so m_j ∈ K. This contradicts (8) since A_0 is
transcendental over K. The remaining case has m_i ∈ K for
every i, whence Y_0 − Σ m_i Y_i ∈ K as asserted.

It follows that for **any** independent list of active powers,
every further active power algebraic over the list is affine
linear in it. Indeed use a minimal dependence, or (3) for
another vertex of the same chain. In particular a branching
chain contributes an independent coordinate whenever it appears
for the first time.

## The two sides of the cut

Set C = ∏_{H_v>T}(1+1/X_v) and F_R = ∏_{T<H_v≤RT}(1+1/X_v).
We spell out the uses of [the upper argument of Mixed7](Mixed7.md#finitely-many-independent-upper-rows).
The height of C is O(T) by the lower product and its denominator
has small log radical, since all visible positive-rate payments
below the cut cancel by wholeness. One has

    0 < C/F_R − 1 ≤ 2m 2^{−RT}

for each fixed R > 1. Each F_R uses only finitely many visible
rows. At least one upper row is active. Otherwise all F_R
belong to K, forcing C ∈ K by differentiation in C and the
real-rate estimate (4) of Mixed7. Then C is a finite sum of
U terms by its denominator condition. The positive expansions
on the finite descendant trees in (2) give terms at arbitrarily
many multiples of the negative rate of any one upper row,
contradicting rate separation as in Mixed7. Some upper row must
exist by rational separation from one and the height of C.

The same real-rate estimate first forces C algebraic over K
and finitely many upper active powers. Otherwise use C as
an extra independent coordinate and replace all other basis
powers by descendants with total height rate at most one using
(3). Differentiating C−F_R in C contradicts its arbitrarily
negative rate. Next select independent upper active powers
Y_1,…,Y_r over which C is algebraic. If an upper active Z is
independent of these, differentiate in Z fixing this list,
extending to a basis for the rows of F_R for each sufficiently
large R. All those powers are affine over the basis by the
previous section or belong to K. For a derivative ∂ write
J(f) = ∂(∂f/f). Then

    J(1+1/X) = (2X+1)(∂X)² / (X²(X+1)²) ≥ 0.                         (11)

The Z term is strictly positive of fixed finite rate, but
J(C)=0 and ρ(J(C/F_R)) ≤ −R+O(1) by (4) of Mixed7 twice,
an impossibility. For uniformity replace the additional basis
entries other than Z by descendants of total height rate at
most one, as before. Thus r ≥ 1 and every upper row is affine
over the fixed list. For each fixed basis derivative ∂_i the
same estimate in (11), now using its own term Y_i, proves

    ∂_i(∂_i C/C) > 0.                                                (12)

There are only finitely many active lower powers occurring
in the numerator of C. Indeed the [hyperplane argument of
Mixed7](Mixed7.md#only-finitely-many-active-primes-in-the-lower-numerator)
uses only the tiny affine representations (3) and that each
D_N is a unit at every active prime. The latter holds here
because all its visible side primes belong to finite rows.
Explicitly, at the prime p of an active Z the valuation is
trivial on K, since otherwise the extra condition Z = 0 in
(7) for the single independent Z gives positive discrepancy.
For an independent list containing Z, taking arbitrarily small
descendants makes its centre generic on Z = 0 by the same
codimension-two argument on the open torus. Thus if ν_p(C)>0
then Z must be algebraic over the fixed list, hence affine
linear. Its hyperplane must divide the nonzero constant
coefficient of a fixed polynomial equation for C over K[Y].
Different active primes give nonproportional factors by
triviality of their valuations on K.

Let Q be the product of those finitely many active lower powers.
Each occurs in full since a visible payment offsetting it would
supply its entire power. As in (8) of Mixed7,

    G = C/Q,      b(G/g_N) → 0     for some g_N ∈ K*.                 (13)

The denominator belongs to U. Of the lower rows of height
at least T/N the nonactive powers belong to K, and powers
of zero base rate can contribute only a U factor. The remaining
lower rows together have arbitrarily small height rate.

## The last derivative

Fix one i, put ∂ = ∂_i and A = A_i. By (10) and (13),

    ∂G/G = c/A,       c ∈ k.                                        (14)

If c = 0, or if A ∈ K, then J(G) = 0. Assume instead c ≠ 0
and the chain of Y_i branches. Equation (14) puts A inside
E. Apply (10) to A itself by (6) to obtain ∂A = d ∈ k. If
d = 0 we again have J(G) = 0. Otherwise

    A = d Y_i + H,

where H belongs to the relative algebraic closure F of
K(Y_j : j ≠ i) in E. Indeed F is the constant field of ∂.
The norm of G down to F(A), from any finite extension
containing it, has logarithmic derivative in A equal to
an integer degree times c/(d A). Taking the order at zero
gives c/d ∈ ℚ. Thus for integers l > 0 and h ≠ 0 we have

    G^l = H' A^h,      H' ∈ F*.                                      (15)

Take the infinitely many exclusive finite side primes of this
branching chain far enough down that their suppliers and their
rows both lie below T. They do so because the rates on the
descending chain tend to zero. At each such p one has ν_p(A)>0,
but ν_p(G)=0. The whole payment cancels inside the lower
product and Q has only active primes.

For all but finitely many such p also ν_p(H')=0. Indeed fix a
polynomial equation for H' over the other Y_j with coefficients
in K, clearing rational functions and keeping nonzero leading
and constant coefficient polynomials. By (5) all its nonzero
K coefficients are p-units except at finitely many of the
primes. By (7) the other independent Y_j have independent
reductions over the residue field of K. Their representations
in (3) use disjoint chains since the Y_j are independent.
Consequently both coefficient polynomials are units at p and
the polynomial equation forces order zero for H'. This
contradicts (15). In every possible case J(G) = 0.

Finally the affine description of each factor of Q yields

    J(C) = J(Q) = − Σ_{Z in Q} (∂Z/Z)² ≤ 0,

contradicting (12). This excludes the bad sparse scale and
proves (1) by the counting argument at the end of Mixed7.
The remaining obstacle is the split payments themselves.

## A finite group cannot absorb the radical of a repeated row

Here is a separate result using only the torus input, including
its algebraic closure and Laurent polynomial conclusions. No
logarithmic sparsity, depth or global size hypothesis is needed.
For a set V of odd prime rows put

    R(V) = Σ_{q outside V, q | ∏_{v∈V}(X_v+1)} log q,

counting distinct primes once, including 2. For every fixed
positive integer k and exponent bound D ≥ 2 there exist
δ > 0 and c depending only on k,D such that **every** V
with |V| ≤ k, all e_v ≤ D and some e_v ≥ 2 satisfies

    R(V) ≥ δ max_{v∈V, e_v≥2} H_v − c.                              (16)

This holds even outside unitary perfect numbers, provided the
prime powers have distinct bases and the internal copy budgets

    Σ_{u∈V} ν_v(X_u+1) ≤ e_v       (v ∈ V)

hold. In particular cycles and multiple suppliers inside V
are allowed.

### Reduction to a finite system

If (16) fails take a sequence with T = max_{e_v≥2} H_v tending
to infinity and R(V) = o(T). Label the bounded list and pass
to limits. Keep just rows with 0 < lim H_v/T < ∞. A deleted
row has base log o(T), or has base log growing faster than T
and cannot divide any retained successor. This uses the exponent
bound. Hence on the remaining nonempty list the external radical
still costs o(T). Some retained exponent is at least two.

Fix the exponents e_i and internal multiplicities m_ij by
extraction. Write x_i = p_i^{e_i} for the retained powers.
In the scale-T sequence field we have

    x_i+1 = d_i ∏_j p_j^{m_ij},      d_i ∈ U a positive integer,
    P_ij = m_ij/e_j,                Σ_i P_ij ≤ 1.                    (17)

The nonnegative matrix P has spectral radius strictly less
than one. Indeed if it were one, a nonzero nonnegative right
eigenvector of eigenvalue one would have support S with each
column indexed by S summing to one inside S. This follows by
summing the eigenvector equations and examining rows outside
S. Then ∏_{i∈S}(x_i+1)/x_i is an integer greater than one by
the internal divisibilities, whereas all x_i tend to infinity.

Taking logarithmic differentials of (17) over K shows the
matrix on the dlog x_j is

    diag(x_i/(x_i+1)) − P.

Its determinant tends to det(1−P) ≠ 0 on the actual sequence,
so it is invertible. Thus all the x_i and p_i are algebraic
over K in characteristic zero and hence belong to K.
Integrality and PrefixTorus give Laurent polynomials for each
p_i, using one common finite multiplicative basis of U modulo
k*. Taking real rates of (17) gives

    h = P h + b,      h_i = ρ(x_i)>0,      b_i = ρ(d_i) ≥ 0.         (18)

Since the spectral radius is below one, every row reaches
some row of strictly positive b, allowing zero steps.

### Positivity up to the first zero

Use the real scaling in [SpineFields](SpineFields.md#finite-trees-and-the-support-of-a-fixed-rational-function).
Scale each basis unit u by t^{ρ(u)} with real t > 0, keeping
its actual value as coefficient. This preserves the finitely
many Laurent identities at a common sequence index chosen
sufficiently far on the ultrafilter. Each d_i becomes
d_i(1)t^{b_i}. The p_i(t) are finite real sums of real powers
of t. They start positive at t=1, with x_i(t) = p_i(t)^{e_i}.

On the interval of positivity adjoining 1 from below write

    S(t) = diag(1+1/x_i(t)),    z_i(t) = t x_i'(t)/x_i(t).

Differentiating (17) gives

    (1−S(t)P) z(t) = S(t)b.

At t=1 the spectral radius of S(t)P is less than one for a
sufficiently large chosen index. It cannot reach one in this
interval. At a first such point a nonzero nonnegative left
eigenvector would annihilate S(t)b. Its support is closed
under following positive edges of P, contradicting (18).
Continuity of the spectral radius now justifies the positive
inverse series throughout. In particular

    z(t) = Σ_{l≥0}(S(t)P)^l S(t)b ≥ Σ_{l≥0}P^l b = h.                (19)

Consequently all x_i(t) are bounded above by their values at
one. The lower endpoint t₀ of this interval is positive:
otherwise the right side of (17) at a row with b_i > 0 would
tend to zero while the left side stays at least one.
At t₀ some p_i vanishes. No row can pay this prime inside
the list, since substituting t₀ into its supplier's equation
would make the right side zero. On the other hand

    t x_i'(t) = (x_i(t)+1)(b_i + Σ_j P_ij z_j(t)) ≥ h_i > 0.

The inequality uses (18) and (19). At t₀ the derivative of
x_i remains strictly positive by continuity, impossible if
e_i ≥ 2. Thus e_i = 1 and this column has no internal inputs.
Remove that vertex. No remaining equation uses it. The same
proof applies to the principal submatrix, its positive height
vector, and the same Laurent identities, starting again at
t=1. Iteration leaves only simple exponents, contradicting the
chosen repeated row. This proves (16).

## Finite checks and scope

An inline SymPy test built all rooted forests in topological
order through six vertices. At vertex i, numbered from zero,
it used multipliers (s+1)t^d for s = 0,1,2 with
d = 1+(i mod 3) on leaves and d = (i+s) mod 3 elsewhere.
The same s was used throughout a trial. Exact polynomial root
counts gave a positive root at every vertex, and the product
of all the vertex polynomials had at least as many coefficient
sign changes as vertices in all 2,619 trials. These checks
illustrate the positive-root and multiplicity step, including
constant multipliers and repeated roots. They do not verify
the geometric or limiting arguments. No unrestricted
finiteness conclusion follows here.

## What must happen after a split payment

Fix r,D ≥ 1 and ε > 0. Enlarge B in (1). At all but
εm + O_{ε,r,D}(1) of the stated indices, a split payment
in (1) can be selected with the following additional property.
Start at w and follow odd payments within the band, meaning
that each new base log is in [T/B,BT] and each supplier has
full height there. At least one of the following occurs.

* One reaches a prime of exponent > D, allowing w itself.
* One reaches at least r distinct vertices including w.

In both cases one can use only suppliers of exponent ≤ D
after the initial edge, stopping as soon as the first case
occurs. Thus this condition requires actual descendants even
if the first recipient lies on a cycle. The second alternative
is a count of vertices rather than walks.

To verify this choose a fixed initial band factor B₀ by (1)
with allowance εm/3. Also impose the small-base tail sum
bound of Mixed7 outside another εm/3 indices. This latter
selection follows by the same dyadic summation with m in
place of M. Suppose the assertion fails on such indices
with B tending to infinity and T → ∞. Take a fixed-band
initial witness at each scale. In the limit retain vertices
reachable from w by finitely many payments to positive-base-rate
recipients. The starting base has positive finite rate.
Each reachable row must have exponent ≤ D and finite positive
full height rate, since the finite path would lie in the
expanding band. There are fewer than r such vertices, since
any r could be witnessed simultaneously by a finite list
of paths. Their actual external support has log o(T).
Indeed any outside recipient with positive limiting base
rate would also belong to the list, as can be seen by
selecting the largest outside base. A zero maximum rate
gives the assertion by the uniform small-base tail sum.
But the list contains the repeated prime w and contradicts
(16). Bounded initial indices can be absorbed in the additive
constant.

### A second split, possibly at the original target

With the same quantifiers one can also require the following.
If e_w ≤ D then a positive-length odd path leads from w to
a split recipient, with every earlier edge after w a whole
payment. The same band convention applies. The last recipient
may equal w. This conclusion needs only the tiny-coordinate
ramification calculation in addition to the finite-group result.

Otherwise use the whole-forest degree and two-infinite-child
exclusions of Mixed7 in the scale choice with another arbitrarily
small allowance. A counterexample on expanding bands gives a
visible descendant tree of w with **all** its visible payments
whole. Indeed any first split would give the forbidden finite
path. If the tree is finite, (16) applies, because all retained
exponents are fixed, its outgoing radical is negligible, and w
is repeated. If it is infinite, w is active. The proof that
Y = X_w lies outside K applies verbatim to this tree. Write
Y = D_N Y_N − B_N on its active ray as in (3).

At the moving prime w the valuation ν_w is trivial on K by
the one-coordinate discrepancy argument of Mixed7, since
D_N is a w-unit and the tiny coordinates Y_N eventually cost
less than the positive rate of w. Take the finite extension
adjoining the prime w to the K(Y_N) coordinate line, descending
all needed coefficients to a saturated old model. On the open
line at the centre D_N Y_N − B_N = 0 the extension

    w^{e_w} = D_N Y_N − B_N

has ramification index e_w. Indeed w is itself a parameter and
the indicated linear polynomial has simple zero on the base.
The centre lies over the generic point of the old model since
ν_w is trivial on K. It misses both axes since the descendant
is a w-unit. The ordinary differential determinant thus gives
log discrepancy at least e_w−1 at this point, costing at least
(e_w−1)ρ(w) on the normalised scale. This contradicts the
available slack b(Y_N) → 0. Hence this terminal whole tree
cannot occur. The argument still allows repeated visits to
the same split target.

For the finite system in (17), a separate exact rational test
formed the matrix on all 1,026 subsets of the odd rows of the
five known examples containing a repeated row. It verified the
column budgets and positivity of det(1−P) throughout, including
one subset with a two-cycle. This finite check does not address
the uniform constants or the passage to the sequence field.
