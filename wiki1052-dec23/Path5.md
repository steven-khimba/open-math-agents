# Algebraic closure of every tail of an infinite backwards path

**Proposed conditional result.** Use the rational-point truncated
Vojta input and the written relative curve argument in
[Path4](Path4.md), including its use of unmarked stable curves.
These geometric inputs require independent review. Logs are binary.

Take a backwards path of distinct odd primes in the sequence field

    q₀ ← q₁ ← q₂ ← ⋯,    q_{i−1} | q_i^{e_i}+1,

with fixed positive integer exponents at each fixed step. Assume
b_i = lim log q_i/a is positive at each step and tends to zero
as i tends to infinity, and c = lim ν₂(q₀+1)/a > 0. Here a → ∞
and limits of sequences are along a fixed nonprincipal ultrafilter.
Write k for the field of rational sequences of height o(a) inside
the field of height O(a), and put F_i = k(q_i,q_{i+1},…).

Then

1. **Every F_i has the same relative algebraic closure** in the
   sequence field. In particular every finite prefix is algebraic
   over a finite block arbitrarily far down the same path.
2. **Every F_i has transcendence degree at least two** over k.
   Thus arbitrarily far down the path are two primes algebraically
   independent over k. More precisely some finite prefix has rank
   at least two and its entire field is algebraic over each tail.
3. **Every infinite subset of a path has the rank of the whole
   path.** For finite rank its relative algebraic closure is also
   the same. In the full bounded-radical ancestry there cannot be
   an infinite rank-one set, even scattered across branches.
4. In that graph the full height of an independent set tends
   uniformly to zero outside increasing finite balls, even though
   every incoming layer has total height at least c. Each fixed
   prefix is algebraic over independent blocks of arbitrarily
   small total full height.

For unitary perfect numbers with log rad(n) = O(a), a = ν₂(n),
a single binary payment ≥ εa gives the hypothesis on **every**
infinite simple backwards path from its source. Indeed bounded
radical bounds every individual log full power by O(a) by the
line inequality. At each fixed depth the positive base rates,
fixed exponents, absence of seeds and finite branching follow
from [DiffuseReturn4](DiffuseReturn4.md#if-only-the-radical-is-bounded).
The incoming layers have unbounded total full height and hence
there is an infinite simple path. On any such path ∑ b_i is
bounded by the radical rate. No concentration of the rest of the
binary payments, restriction on merging, or bound on log n is used.

## Extending the older field at arbitrarily small cost

For a fixed i let H be the relative algebraic closure of F_i.
Take any finitely many elements of H. For arbitrarily large N
they can be included in a model of an older field with normalised
slack at most b_N. Here slack is the ultralimit of truncated
count minus log canonical height, divided by a. All fields actually
modelled are finitely generated over the rationals.

Indeed include the finitely many small coefficients needed and
take q_N with 0 and ∞. Its prime costs b_N. Adjoin q_{N−1},…,
q_i, exposing each covering shift before the next adjunction.
A transcendental line with 0 and ∞ adds no slack, since the
prime was covered. A finite pullback and an enlargement of
boundary can only reduce slack, as in
[RamificationDepth](RamificationDepth.md#a-local-estimate-with-a-positive-initial-cost).
Every element requested is algebraic over a fixed finite block
with finitely many small parameters, so can then be added by
finite extension. Arbitrary fixed extra divisors may be exposed
on the older model, resolving as necessary. The small parameter
model costs zero on the normalised scale. All operations here
take N fixed first and only then pass to the ultralimit.

## A fresh coordinate cannot lead to the terminal

Suppose i ≥ 1 and Y = q_{i−1} is transcendental over H. Its prime
is covered by the shift of q_i. The product of any of the preceding
older models with the Y-line marked at 0 and ∞ has slack ≤ b_N.

We claim that if x is a positive-rate odd prime algebraic over H(Y)
and divides the numerator of f(Y) for f ∈ k[Y] with f(0) ≠ 0, then

    x ∈ k[Y].                                                        (1)

Here and below the same argument works for each fixed polynomial
chosen in the sequence field. We justify carefully why enlarging
the old models does not introduce a varying loss in Path4.

Take the smooth projective curve C of H(Y,x) over H. The extension
is regular over H by relative algebraic closedness in the sequence
field. Descend C, the finite map Y and any fixed functions used
below to a finitely generated H₀ ⊂ H, including q_i and the needed
small coefficients. They may be chosen so the descended curve is
geometrically integral and x,Y generate its function field. This
uses only finitely many equations for the curve, maps and identities
of rational functions. Every older model can be enlarged to contain
H₀ and to map to its fixed projective model. The same generic
curve is obtained by base change. On the resolution of the finite
cover over the older product the effective log discrepancy R has

    lim h(R)/a ≤ b_N.

This follows from the count identity and nonnegative final slack.
There is no bound required on the complexity of the older model.

* For genus at least two use the [relative pluricanonical
  form](Path4.md#excluding-genus-at-least-two-by-a-relative-pluricanonical-form)
  of the fixed curve over H₀. Fix J/H₀, d = [J:H₀], m, the form
  and the norm b₀ of its ratio to (dlog Y)^{⊗m} before varying N.
  On the enlarged older model expose the inverse image of the
  fixed bad locus before adjoining Y. The finite étale algebra
  J tensored with the enlarged field may split. Apply the same
  codimension-one pole comparison to each field factor on its
  finite normalisation. The degrees sum to d, and the product
  of the resulting norms is the original b₀ by base change of
  determinants. Thus div(b₀) ≥ −md R on the new rational model.
  It follows that lim h(b₀)/a ≤ md b_N for every sufficiently
  large N. Hence b₀ ∈ k, impossible because b₀ vanishes over
  Y = 0 and is nonzero on the generic curve.
* In genera zero and one any ramification off the axes yields a
  fixed u on C with divisor supported on the reduced axes and
  the remaining ramification, using at least one such ramified
  point. This is the [degree-zero or differential construction](Path4.md#the-generic-curve-has-genus-at-least-two).
  Descend u and this divisor identity too. Expose all bad loci of
  the fixed family on the older model. The same log form comparison
  bounds the poles of (Y ∂u/∂Y)/u by R plus the added reduced
  divisors within its support, thus by 2R. The displayed derivative
  is fixed under enlargement of the older field, because the
  derivation kills H and its extension to the curve field is
  unique. Its normalised height is at most 2b_N, hence zero.
  The norm in the Y-variable now gives u^l = h Y^j for some
  l > 0, integer j and h ∈ H*, impossible at that ramified point.
* It remains that H(Y,x) = H(z), z^m = d₀Y with d₀ ∈ H*, by
  the étale torus classification. This time fix the expressions
  for x and f(Y)/x in z before increasing N. Include all their
  coefficients, d₀ and the nonzero resultants of the coprime
  presentations in the older field and expose them. The z-line
  with axes has slack ≤ b_N by coverage. In the
  [cancellation proof](Path4.md#cancellation-over-the-older-field)
  the estimate for each log derivative on old places now costs
  at most 2b_N on the normalised scale, since log discrepancy
  and excess over the count increment each cost at most b_N.
  The number of derivatives and interpolation coefficients are
  fixed. Thus the loss in that estimate for each fixed polynomial
  is O(b_N), uniformly in N after taking the ultralimit. Any
  nonmonomial denominator would force numerator cost outside the
  old places at least the fixed positive height rate of a ratio
  of terms minus O(b_N), impossible by coprimality and the
  negligible denominator of the evaluated fraction. Each Laurent
  term in either factor then has normalised denominator cost
  O(b_N), hence zero. Their lowest terms multiply to f(0) ∈ k*,
  so both belong to k* and have exponent zero. As in Path4,
  factorisation in Y^{1/m} and the order at the prime Y put both
  factors in k[Y]. This proves (1).

Proceed along the finite suffix from Y to q₀. As long as each
next prime is algebraic over H(Y), (1) expresses it as a
nonconstant polynomial in Y over k. The next shifted polynomial
is positive on the nonnegative axis. Indeed the starting shift
1+Y^e is positive there. Each factor has no nonnegative zero
and has positive sign at the actual positive Y, so is positive
on that axis in the real closure of k. This preserves the
nonzero constant term needed in (1).

If a subsequent prime is transcendental over the current field,
replace H by the relative algebraic closure of H(Y) and use that
prime as the new Y. The arbitrary-small-slack construction persists.
For any finite list of new older elements, first include the finitely
many required coefficients on the original older model, then
adjoin the covered prior Y and the requested finite extensions.
Expose the polynomial covering the new prime. This can be done at
each of the finitely many restarts without increasing b_N.

Finally q₀+1 is a fixed nonzero polynomial G(Y) over k with
nonzero constant term, including the case q₀ = Y. Mark its
squarefree part on the newest line. The line's log canonical
height increment is the degree times log Y, up to o(a). The
truncated count increment loses at least the normalised 2-order
of the squarefree part, since 2 costs at most one bit. This order
is at least c/deg G, by factorisation and negligible coefficient
denominators. Thus c/deg G ≤ b_N for arbitrarily large N,
impossible. No transcendental step q_{i−1} over F_i can occur.
This proves the first assertion by transitivity and finite
generation of each individual dependence.

## A tower of curves cannot sustain the path

Suppose the full path field has transcendence degree one. Put
L_j = k(q₀,…,q_j). On its smooth projective curve let D_j be
the reduced union of the poles of these primes. As in the
[curve estimate in TerminalRadical](TerminalRadical.md#two-prime-estimate),
heights on this curve have rate λ_j times degree for some λ_j > 0.
The truncated count of D_j is negligible by integrality. Add
the remaining reduced zeros of q₀+1. Their count loses a strictly
positive local cost at 2, since the valuation v = lim ν₂/a
has v(q₀+1) = c and no coordinate has a pole at its centre Q_j.
The inequality forces 2g_j−2+deg D_j < 0, so g_j = 0 and there
is a single rational pole. This argument uses no lower bound for
c/b₀ beyond positivity.

Choose a parameter T_j with that pole at infinity. Each coordinate
is a polynomial in T_j. Write m_j = ord_{Q_j}(q₀+1). The local
cost of its reduced zero is c/m_j, so

    c/m_j ≤ λ_j,     b₀ = λ_j deg(q₀ : L_j → line).

In particular m_j/deg(q₀) ≥ c/b₀ uniformly. The inclusion
L_j ⊂ L_{j+1} is given by a polynomial T_j = A_j(T_{j+1}),
since all poles of q₀ upstairs are at infinity. Write d_j = deg A_j
and r_j for its ramification index at Q_{j+1} above Q_j. Then

    m_{j+1} = r_j m_j,     λ_{j+1} = λ_j/d_j.

The product of r_j/d_j over any initial segment is therefore
at least c/b₀, starting from m₀ = deg(q₀) = 1. Infinitely many
d_j exceed one since λ_j ≤ b_j → 0.

The degrees of the closed points Q_j over k are nondecreasing
by the residue field inclusions. If any degree is at least two,
then at every subsequent step A'_j has at least two geometric
zeros of multiplicity r_j−1 when r_j > 1, since Q_{j+1} is finite
and has at least two conjugates. Hence

    2(r_j−1) ≤ d_j−1.

Every nontrivial subsequent step contributes r_j/d_j ≤ 3/4.
This contradicts the positive product bound. Thus every Q_j
is rational.

On any fixed prefix translate T_j to put Q_j at zero and choose
its sign so T_j is positive in the sequence ordering. Its
denominator has log o(a) since its pole is bounded by the pole
divisor of q₀. The parameter is therefore large positive with
log rate λ_j. Each q_i on this prefix is an irreducible polynomial
P_i(T_j) over k up to scalars, with positive leading coefficient.
Indeed nonconstant factors have negligible denominator and positive
rate proportional to degree. Two proper factors cannot multiply
to a prime up to a small scalar. Also P_{i−1} divides P_i^{e_i}+1
by a Bézout identity evaluated at the moving prime q_{i−1}.

Now P₀(0) = −1, so P₀ has a positive root. At this root P₁ takes
the real value −1, forcing e₁ odd and P₀ dividing P₁+1 by
irreducibility. The positive leading coefficient of P₁ gives a
positive root farther to the right. Iterate to obtain

    b₀ ≤ b₁ ≤ … ≤ b_j.

This holds on every prefix and contradicts b_j → 0. Thus the
full path field has rank at least two, and the first assertion
propagates this to each tail.

## Scattered subsets and mergers

Call an older relatively algebraically closed field H containing
k admissible here if every finite list in it can be included in
models with arbitrarily small slack whose fields are contained
in H. The fresh-coordinate argument used only this property and
the existence of a covering shift in H. In particular, whenever
a vertex u lies in H, **every** vertex on **every** finite
directed path from u to the chosen terminal lies in H. Indeed
the first outside prime would be transcendental over H, covered
by its predecessor, with the forbidden binary payment at the end.
The same reasoning works if that outside prime merely has a
nontrivial moving valuation on H. Expose a witnessing function
instead of the predecessor shift. The prime is too large to
be a bad reduction for the fixed total model.

Let S be an infinite subset of a path. Suppose S has finite
transcendence degree r over k. Discard
successive initial segments of S in path order. Its tail ranks
stabilise at some d ≤ r. All these late tails have the same
relative algebraic closure H by equality of the finite ranks.
This H is admissible. Choose a basis of d primes from an
arbitrarily late tail, so the sum of their base rates is as
small as desired. The product of their lines with axes has
slack at most that sum. Each finitely prescribed element of H
is algebraic over this basis and finitely many small coefficients.
Include those coefficients first, then take finite pullbacks.
All these fields stay inside H. Now every fixed path vertex
is downstream of some member of the late tail of S. Consequently
the whole path is in H. This proves d = r and equality with the
rank of the whole path, as well as equality of closures. If the
whole path has infinite rank, this rules out every infinite
subset of finite rank.

For the bounded-radical graph, apply the same proof to any
countably infinite finite-rank set of distinct ancestors in any
enumeration. Their base rates tend to zero by the radical bound.
All directed paths from late members to the terminal stay in the
single admissible field H. Take shortest paths. Their lengths
are unbounded by finite branching of the backwards search.
The infinite path lemma on the finitely branching tree of these
reversed prefixes gives an infinite simple path inside H.
Its rank is at least two by the preceding section. In particular
the original scattered set cannot have rank one.

## Vanishing total height of independent sets in distant layers

Here use the full bounded-radical hypothesis, writing R for the
limiting radical rate. Let V be the countable odd ancestry of q₀
and H_u = e_u b_u the full height rate. For any finite independent
set I of its primes, the product of the lines of their full powers
marked at 0,∞,−1 gives

    ∑_{u∈I} H_u ≤ R

by [ReverseRelations](ReverseRelations.md#an-independent-check-that-also-applies-to-dispersed-returns).
Independence over k suffices.

First only finitely many H_u exceed any fixed δ > 0. Otherwise
choose M > R/δ. Since ∑ b_u ≤ R, arbitrarily many of the indicated
vertices have arbitrarily small b_u. Select M distinct such
vertices with b_u → 0 along successive choices. Diagonalise back
to actual unitary perfect numbers, keeping the radical bound up to
a vanishing error and each selected power at rate at least δ up
to a vanishing error. All M full powers now have log radical o(a).
They are algebraically independent over the new small field.
Indeed in a minimal dependence compare the top logarithmic wedges
of a basis and each one-coordinate exchange. The boundary of
their axes and small parameters costs o(a). Thus every logarithmic
partial derivative of the omitted coordinate is in the small
field by [the log form comparison](VojtaTwoSteps.md#comparing-logarithmic-forms).
Taking norms in each variable makes the derivatives rational
constants. Clearing a common denominator gives a nontrivial
monomial in the powers algebraic over the small field and hence
small. This is impossible by distinct prime bases and positive
full rates. The product inequality on the new sequence therefore
gives Mδ ≤ R, a contradiction.

Let B_N be the ball of odd ancestors at distance at most N.
We now have

    sup { ∑_{u∈I} H_u : I finite independent in V outside B_N } → 0.

Otherwise choose independent sets of weight ≥ η > 0 arbitrarily
far out. Given a previously retained independent set of size r,
go so far out that every H_u < η/(2r+2). An independent new set
of weight ≥ η extends the retained set after discarding at most
r of its own elements, by the transcendence degree exchange law.
This adds weight ≥ η/2 at each stage, contradicting R.

By the tail-closure result any finite prefix on an infinite
simple path is algebraic over a finite late block. Take a basis
from that block. The path eventually leaves each finite ball,
so these independent witnesses have arbitrarily small total
full height, even allowing their lengths to grow. In contrast,
each full incoming layer has weight at least c by
[DiffuseReturn4](DiffuseReturn4.md#proof-by-incoming-layers).

The remaining possibility includes finite rank at least two with
infinite algebraic towers, and infinite rank with no individual
coordinate transcendental over its strict tail. Neither is ruled
out here. In particular this does not prove that bounded radical
forces every binary payment to be o(a).
