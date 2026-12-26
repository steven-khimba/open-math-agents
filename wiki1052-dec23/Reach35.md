# Which chain ends can lie outside the small-radical field?

**Conditional reduction.** Under tightness of the radical of the
chain ends, every visible prime paid by a successor in the
small-radical field K belongs to K. In particular every visible
prime reached in finitely many steps from the binary block or from
an end of vanishing base rate belongs to K.

If the sum of the visible full rates is finite, the visible primes
outside K form isolated, infinite, strongly connected components.
Every chain there has zero normalised length and sends zero
normalised weight to 2. More precisely, every visible payment
touching such a component stays inside it, and every incoming copy
is accounted for. The assertions concern positive rates. Smaller
payments can still connect the actual finite graphs.

This extends the layer argument of [Mixed9](Mixed9.md) to the
maximal odd chains of [lania980 with OpenAI Codex](https://gist.github.com/lania980/9a48976afd8a1b3933863102d2422960#file-unitary-md).
It uses the rational-point truncated Vojta and finite-cover inputs
of [PrefixTorus](PrefixTorus.md), including relative closure as in
[SpineFields](SpineFields.md), the saturated models of
[SaturatedPaths](SaturatedPaths.md), and the relative curve
argument of [Path4](Path4.md) in the form of
[Path5](Path5.md#a-fresh-coordinate-cannot-lead-to-the-terminal).
In particular the unmarked stable-curve input used there is
retained. These are written dependencies, without independent
verification of the external proofs or a formal check of the
geometry. For the individual height bounds we use the rational
abc input of [Dispersion34](Dispersion34.md#scale-and-a-cut).
No density input is needed for the component reduction.

## Scale and graph

Use binary logs and a nonprincipal ultrafilter on an unbounded
sequence of unitary perfect numbers tending to infinity. Let
a=ν₂(n) and Y=2^a+1. For a maximal odd chain write x_p for its
head and h_p for its number of steps to the end p^e_p. Thus

    p^e_p = 1+2^h_p (x_p−1),
    s_p = x_p+1 = (p^e_p + C_p)/2^h_p,      C_p=2^(h_p+1)−1,
    Y ∏_ends (s_p)_odd = ∏_ends p^e_p.                              (1)

The last identity follows by telescoping the abundance ratios.
Put R=Σ_ends log p, counting only bases of ends. By the individual
height argument of Dispersion34, R→∞ and a and every log end
power are O(R) uniformly. These height conditions can alternatively
be taken as hypotheses.

Call a base visible when b_p=lim (log p)/R>0, and let P be their
set, identifying sequences agreeing along the ultrafilter. Each
visible exponent is fixed and its full rate is H_p=e_p b_p.
Any finite set of distinct visible bases occurs simultaneously,
so P is at most countable and

    D = 1−Σ_{p∈P} b_p ≥ 0.

Tightness means D=0. Equivalently the normalised sum over bases
of log at most δR tends to zero as δ decreases to zero after the
ultralimit. Use cutoffs avoiding the positive rates, above which
there are at most 1/δ bases. This is the ultrafilter version of
[Dispersion34 (1)](Dispersion34.md).

Use the field L of rational sequences of height O(R), its subfield
k of height o(R), the group U of nonzero entries with log radical
o(R) counting numerator and denominator, and K=k(U). Moving prime
orders ν_p for p∈P are integer valuations on L. Put an edge p→q
of weight m_pq b_q when m_pq=ν_q(s_p)>0. Allow also suppliers Y
and heads of zero-rate bases. An incoming list at q is complete
after at most e_q choices by (1), including suppliers selected
along the ultrafilter.

## A layer estimate for compressed chains

In fact let F₀ be any relatively algebraically closed subfield
of L containing k for which every fixed finite calculation has
models of arbitrarily small normalised slack, as in the final
part of [Mixed9](Mixed9.md#what-remains-at-fixed-exponents).
Here slack is truncated count minus log canonical height, divided
by R in the limit. The models must permit inclusion of the needed
coefficients and maps and exposure of fixed witnesses by boundary
enlargement. K has this property by the torus calculation in Mixed9.
Set

    P_j = {p∈P outside F_j with ν_p nontrivial on F_j},
    B_j = Σ_{p∈P_j} b_p,
    F_{j+1} = relative algebraic closure of F_j(P_j) inside L.

We claim that even without tightness,

    B_j ≤ D   for every j≥0.                                        (2)

The following three ingredients are exactly the geometric lemmas
of [Mixed9](Mixed9.md#saturated-fields-and-marks). They concern
primes and polynomial evaluations and impose no prescribed shape
on the successor. Thus they apply before using (1).

* Each F_j again admits the small-slack models. For every new
  independent prime coordinate expose its old witness first.
  Its line marked at zero and infinity adds no new normalised
  count. Algebraic adjunctions use resolved finite pullbacks.
* For Z∈P_j and an irreducible nonconstant g∈k[T] with g(0)≠0,
  call g a mark. The numerator support of g(Z) has log radical
  rate (deg g)b_Z. Distinct marks up to associates on a line,
  marks on distinct such lines and marks at different levels
  have pairwise intersection of log weight o(R). The evaluated
  numerator has log rate (deg g)b_Z and denominator log o(R).
  In particular the excess of the numerator over its radical
  in logarithms is o(R).
* If an odd visible prime q in F_{j+1} divides the numerator of
  a polynomial f(Z) over k with f(0)≠0, then q=c g(Z) for some
  irreducible factor g of f and c∈k*. This is
  [Mixed9 (3)](Mixed9.md#algebraic-recipients-on-one-line).
  It allows other independent coordinates in the same layer.
  The small-slack version first fixes the polynomials, curves
  and comparisons and only then lets the slack decrease.

The change needed here is that the **length** h_p and thus the
coefficient C_p may at first have positive rate. We check the
coefficient before each use of the polynomial-recipient lemma.
Suppose a visible prime p on the Z-line is represented by a
nonconstant polynomial G(Z) over k, with G strictly positive
on the nonnegative axis or G(T)=T. Factor

    G(T)^e_p−1 = c T^d ∏ g_i(T)^m_i

over k with c∈k*, d≥0 and the g_i marks. The left side is
nonzero as a polynomial. Each g_i(Z) has ν₂=o(R) by the second
ingredient, including the denominator bound. Z is odd and c
small. Hence

    h_p ≤ ν₂(p^e_p−1) = o(R),       C_p∈k*.                          (3)

This includes the case G(0)^e_p=1. It is important to remove
the possible factor at zero. Now p pays odd primes via the
polynomial

    f_p(T) = G(T)^e_p + C_p,

which is strictly positive on the nonnegative axis and has
nonzero constant. The factor 2^h_p in (1) has no odd support.
Every visible recipient in F_{j+1} therefore has the form
c' g(Z) from the third ingredient. The polynomial representing
it is strictly positive on the nonnegative axis since it divides
f_p up to a scalar, has no root there and is positive at Z.
This sign argument uses the ordered real closure, or fixed finite
specialisations along the ultrafilter.

Start with G_Z(T)=T and follow all such recipients. The resulting
family A_Z is finite since b_p=(deg G_p)b_Z≥b_Z. We show that
some irreducible factor of some f_p is missing from this family,
where association is up to k*. Otherwise

    G_p^e_p+C_p = c_p ∏_{q∈A_Z} G_q^n_pq

with nonnegative integral n_pq. The matrix M_pq=n_pq/e_q
fixes the positive column (e_p deg G_p)_p by degrees. Conjugate
by its diagonal to get a stochastic matrix. There is a nonzero
nonnegative integral left eigenvector w of M at one, by taking
a stationary distribution on a closed class and clearing rational
denominators. Multiplication then gives

    ∏_{p∈A_Z} (1+C_p/G_p^e_p)^w_p = ∏_{p∈A_Z} c_p^w_p.

The right side must be one by leading terms at infinity, whereas
on the positive axis the left side exceeds one. This proves the
missing factor assertion with the changed constants C_p.

Select one missing mark for each Z. Its support costs at least
b_Z in rate and, apart from negligible coefficient support, lies
among the bases of ends by (1). Every visible base in that support
lies in P_{j+1}. It detects F_{j+1}, and membership in F_{j+1}
would put it in A_Z and make it associate to the missing mark.
For any finite selections at levels j through l, pairwise
disjointness up to negligible log weight therefore charges their
combined rates to D and the next levels. More explicitly first
split at a fixed positive cutoff and count the finitely many
visible bases above it, then let the cutoff decrease, and last
take the supremum over finite selections. This gives

    Σ_{i=j}^l B_i ≤ D + Σ_{i=j}^l B_{i+1}.

The P_i are disjoint, so B_{l+1} tends to zero. This proves (2).
No growing family of geometric models is used in one height bound.

## Components under tightness

Assume D=0 and take F₀=K. Any visible q dividing a nonzero
integer in K detects K, hence lies in K by (2). Both 2^a and
2^h_p belong to U. So does the end power of any sequence of
bases of zero rate, regardless of its exponent. By (1), Y and
the successors of these latter chains belong to K. The successor
of a visible p in K also belongs to K since e_p is fixed.
This proves the finite reachability assertion.

Write W=P∖K. Thus every copy needed by q∈W comes from some
p∈W. Define κ_p=lim h_p/R and τ_p=lim ν₂(s_p)/R. Then

    Σ_{p∈W} m_pq b_q = H_q,                                         (4)
    Σ_{q∈W} m_pq b_q ≤ H_p − κ_p − τ_p.                             (5)

Indeed log s_p=log(p^e_p)−h_p+O(1) from (1), and (5) holds
first for every finite list. These equations do not require
summability.

Now impose the additional hypothesis

    Σ_{p∈W} H_p < ∞.                                                (6)

It suffices that the total over all visible ends is finite.
For example (6) holds if the sum L_paid of log(x+1) over paid
heads is O(R). Every free head except 3 has x+1=2q for a
different end base q, by (1) and maximality. Thus the sum of
log(x+1) over all heads is O(L_paid+R+1). The binary identity
Σ(h_p+ν₂(s_p))=a+1 and a=O(R) then bound the total log of
the end powers by O(R). This deduction uses no density estimate.

Summing (4) and (5) and interchanging nonnegative terms gives
equality in (5) at every p, with κ_p=τ_p=0. No positive-rate
payment leaves W. In particular this rules out outgoing edges
to visible bases in K. For a fixed p the omitted log weight of
its odd output after retaining finite subsets of W can be made
arbitrarily small in rate.

Every edge p→q in W has a finite directed return path. Take the
set of vertices reachable from q, including q itself. There is
no outgoing edge from this set. Summing its equilibrium equations,
legitimate by (6), leaves no incoming edge from outside either,
so p is in the set. Thus W is a disjoint union of strongly
connected components with no edges between them.

No such component can be finite. For any nonempty finite set
with all incoming copies internal, the product of its actual
chain ratios would be integral on an ultrafilter-large set by
(1). It lies strictly between 1 and 2 since the binary block is
omitted. This argument also excludes finite incoming-closed
subsets without (6).

## Additional rigidity on a component with an infinite free path

Still assume tightness and (6). Suppose there are distinct visible
bases p₀,p₁,… in W with the head of the chain ending at p_i^e_i
equal to 2p_{i−1}−1 for i≥1. Here e_i denotes the exponent at
p_i. These arrows run from p_i to p_{i−1} in the payment graph.
Each e_i≥2 by maximality using its next companion. Put
k_i=h_{p_i}+1. By (5) with equality and κ_{p_i}=0,

    p_{i−1}=F_i(p_i),    F_i(T)=1+(T^e_i−1)/2^k_i ∈ k[T].           (7)

Also b_{p_i}→0. We claim every prime in this component is an
irreducible polynomial up to a scalar over k in some p_l, and
remains so after substitution of every deeper coordinate.

First let F be the relative algebraic closure of k(p₀) in L.
It admits models of arbitrarily small normalised slack. For
each fixed finite calculation start with the line in p_l with
axes marked over the required small coefficient field. Its
slack costs at most b_{p_l} by primality, apart from the zero
normalised cost of the small coordinates. All the required
elements of F are algebraic over k(p_l) by (7), so include
them by finite extension with the reduced inverse boundary.
Resolving and exposing further fixed functions preserves the
upper bound, as in SaturatedPaths. The fixed algebraic equations
at p₀ can be included for every l, and l increases only after
taking the ultralimit for each fixed model.

By (2) starting from F, every visible prime detecting F lies
in F. Every successor along a forward path from p₀ stays in F
since k_i and the analogous lengths throughout the component
have zero rate, so the powers of two in (1) lie in k. Strong
connectivity now places the entire component in F.

### The relative closure is a union of rational fields

In fact

    F = ⋃_{l≥0} k(p_l).                                             (8)

To see this take any z∈F. The degrees
d_l=[k(z,p_l):k(p_l)] are nonincreasing by (7), and eventually
equal a fixed d. Use the smooth projective curve C_l over k
with this function field. It is geometrically integral since
k is relatively algebraically closed in L by the rational root
bound. The map given by p_l to the projective line has degree d
at the stable stages.

On C_l mark the reduced pole fibre of p_l. Its truncated count
has rate zero since the coordinate is integral. More precisely
use the [small-coefficient convention](ReturnSurface.md#a-height-convention-over-a-small-coefficient-field):
descend each fixed curve, morphism and divisor to a finitely
generated small field and resolve over its projective base.
On the total model use the reduced inverse pole fibre. Its
count is zero away from fixed bad primes by integrality, and
any needed extra vertical divisors have height o(R). The
absolute log canonical bundle restricts to the curve's log
canonical bundle up to a constant factor. The truncated Vojta
inequality therefore gives nonpositive normalised height for
that bundle. A divisor of strictly positive degree on this
curve has strictly positive normalised height, since a large
enough multiple less the pullback of a point on the line is
linearly equivalent to an effective divisor by Riemann–Roch,
and that pullback has height rate b_{p_l}>0. Hence

    2 genus(C_l)−2 + #geometric poles of p_l ≤ 0.

In particular the genus is zero. Riemann–Hurwitz now bounds
the number of geometric branch values of p_l by 2d−2 at all
stable stages.

From any stable stage l to l+1 the new cover is the normalised
base change by F_{l+1}. Indeed the compositum has the full
degree d, so no factor was lost. This remains true geometrically
by geometric integrality. Above each finite branch value other
than F_{l+1}(0), the pullback retains e_{l+1} distinct branch
values, since the base change is étale there. The exceptional
value can have just one preimage, 0, and branching there may
disappear.

Fix one finite branch value α at level l. It can encounter an
exceptional pullback at a later step j only if

    α = F_{l+1}∘⋯∘F_j(0).

These values are strictly increasing in j in the ordered field,
since the F_i are strictly increasing on [0,1] and F_i(0)>0.
Thus there is at most one such step for α. Any descendants
surviving past it would subsequently double in number at least
at every step, contradicting the uniform bound. The same applies
if there is never an exceptional step. Since there were only
finitely many branch values at l, eventually no finite branch
value can remain. A degree d cover of the projective line in
characteristic zero branched only at infinity has d=1, since
the contribution there is at most d−1 against 2d−2 required by
Riemann–Hurwitz. This proves (8).

Finally an integral visible prime q in k(p_l) is a polynomial
in p_l. In a coprime rational presentation the denominator value
would divide a nonzero small resultant after clearing coefficients,
whereas any positive degree gives positive rate at p_l. Likewise
two nonconstant polynomial factors would each give numerator
of positive rate and denominator of zero log rate, contrary
to the primality of q after clearing the small denominators.
This works at every subsequent level, proving the claim.

## What remains

The argument gives no contradiction for a closed infinite
component. In (8) the level needed for a prime may depend on
that prime. Even on a fixed path through a component, factors
of earlier polynomials can first become available after passing
to a deeper coordinate. Nor does this note exclude an infinite
system entirely in K. Without (6) the one-sided closure (4)
remains, but summing to rule out a leak in (5) is unjustified.
No unrestricted finiteness conclusion follows.
