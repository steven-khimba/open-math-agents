# Many large rows on boundedly many paths

Let n be unitary perfect, a=ν₂(n) and L=log₂ n. Use the canonical
pure paths of [FourPureGap](FourPureGap.md), with steps X′=2^u X−1,
u≥1. For a path top X=p^e let f₁,…,f_j be the positive valuations
paid to p, including any binary payment. Write

    d = e / gcd(f₁,…,f_j).

This is the least common denominator of its incoming fractions.

**Theorem.** With bounded path count and bounded denominators d,
L/a tends to infinity as a tends to infinity. Every such infinite sequence has a
subsequence along which the number of odd full powers X with
log₂ X ≥ δa tends to infinity for some fixed δ>0. The proof allows cycles and any number of
moving heads within the path bound. It uses no geometric conjecture
or external prime distribution estimate.

More precisely, there is no sequence with bounded path count,
a tending to infinity and all three properties below.

1. The maximum log₂ X is O(a).
2. For every fixed η>0 only O_η(1) vertices have log₂ X ≥ ηa.
3. For each fixed η>0 the denominators d are bounded at tops
   with log₂ X ≥ ηa.

In particular, under L=O(a) and bounded path count some large
top must have unbounded d, after passing to a subsequence.
Combining with the **conditional** [PathRadical](PathRadical.md)
would give L/a tending to infinity at bounded path count without
any hypothesis on d. That corollary depends on the external
geometric input and deductions there.

The independent [finite absorption argument](FiniteAbsorption.md)
also treats the conditional corollary.

The proof starts with the payment matrix of [PathMatrix](PathMatrix.md).
We retain all reverse digits. The accumulation of their limiting
positions gives an algebraic direction in which the normalised digit
sums increase together. The payment equations then force a decrease
in the fixed binary product, a contradiction.

## 1. There must be an infinite set of limiting positions

Assume properties 1–3. Pass to subsequences throughout, fixing
the number and labels of paths. Use binary logs. The rate of a
height or a bit position is its limit after division by a.
Fix all top log rates. Call a top large if its log rate is positive.

On path i with head yᵢ put Cᵢ=oddpart(yᵢ+1). Include the step from this formal
anchor Cᵢ to yᵢ. With total cost sᵢ, its top satisfies

    Xᵢ = 2^sᵢ Cᵢ − Vᵢ,     Vᵢ = ∑_{j∈Jᵢ} 2^j.

The set Jᵢ contains zero and the proper cumulative costs in reverse
order, one per actual vertex. At marker j the corresponding vertex
is (Xᵢ + (Vᵢ mod 2^j))/2^j. Its log differs from log Xᵢ−j by O(1),
since the correction to the vertex is less than one. Also ∑sᵢ=a+1
by the binary valuation of the unitary perfect identity.

Fix the rates Sᵢ of sᵢ. Pass to a subsequence on which the nonempty
finite sets Jᵢ/a converge in Hausdorff distance to compact sets Aᵢ
in [0,2]. This extraction follows by stabilising which cells meet
each set on successively finer dyadic grids and taking a diagonal.
Each Aᵢ is contained in [0,Sᵢ], and Sᵢ is at most the top log rate
because Xᵢ≥2^(sᵢ−1). By property 2, the only possible accumulation
point of Aᵢ is the top log rate. Thus Aᵢ is countable. If infinite,
it has exactly one accumulation point, its maximum Sᵢ, the top is
large and the head has log size o(a). Indeed the vertex at the last
reverse marker is the head and that marker has rate Sᵢ.

Let B index the infinite Aᵢ. If B were empty, only finitely many
limiting vertex log rates would occur. Choose a positive threshold
strictly below every positive rate, or any positive threshold if
there are none. Uniformly the vertices below the threshold times a
have log size o(a), by the set convergence. They form one initial
segment per path. The abundance along a nonempty such segment ending
at Z is (yᵢ+1)2^t/Z for the cost t after yᵢ on that segment. Hence the
product of the small segments has denominator at most 2^o(a).
It is strictly below two, so its distance from two is at least
2^(−o(a)). The omitted odd vertices are bounded in number, have
exponentially small reciprocal sum and, together with the binary
factor, restore abundance exactly two. This is impossible. Thus
B is nonempty.

## 2. The large tops and their payments

For each large top put xᵢ=pᵢ^(eᵢ/dᵢ). By property 3 fix the dᵢ on a
subsequence. Each positive payment to it is at least xᵢ of positive
log rate. No small top's head, nor any head indexed by B, can pay it.
Only heads and the binary row can pay tops since all internal steps
pay one other vertex in full. Write gᵢ for the exponent of xᵢ paid by
the binary row and hⱼᵢ for that paid by large path j's head. These
are nonnegative integers, fixed by extraction, with

    dᵢ = gᵢ + ∑ⱼ hⱼᵢ,    hᵢⱼ=0 for i∈B.

From here on indices run over the large tops. With D the product
of binary payments to small tops and cᵢ the part of Cᵢ paid to small
tops, put tᵢ=2^sᵢ cᵢ. Both D and every cᵢ have log size o(a), since
the number of tops is bounded. We have exact relations

    D G = 2^a+1,          G = ∏ xᵢ^gᵢ,
    xᵢ^dᵢ = tᵢ ∏ xⱼ^hᵢⱼ − Vᵢ.                                  (1)

Write Δ=diag(dᵢ) and H=(hᵢⱼ). There is a fixed positive vector w
with H w < Δ w coordinatewise. Take the vector of log xᵢ at one
fixed member of the sequence, since ∏ xⱼ^hᵢⱼ ≤ Cᵢ < Xᵢ.
In particular Δ−H is invertible. This observation uses actual
heights once and does not require the limiting rates to give strict
inequalities.

We also record why property 1 follows if all d are bounded. Use
the same construction on **all** paths, fixing d, g and H on a
subsequence, with D=1 and every cᵢ=1. The same strict inequality
shows that Δ^(−1) H contracts in the maximum norm weighted by w.
The geometric series gives a fixed nonnegative inverse of Δ−H.
Taking logs of (1) gives (Δ−H)(log xᵢ) ≤ (sᵢ) coordinatewise.
Thus all top logs are O(a). This proves the reduction of the theorem
to the impossibility of properties 1–3. In particular a bound L=O(a)
would give both properties 1 and 2 directly.

## 3. A variation of the digit sums

Here are details of the algebraic step. Work in the ordered field K
of rational sequences modulo a nonprincipal ultrafilter. Equations
and inequalities mean that they hold on a set belonging to the
ultrafilter. Every bounded real sequence has an ultralimit, by
successively bisecting a compact interval and retaining a half in
the ultrafilter. Let k be the subfield of sequences with log height
o(a), with height the maximum absolute numerator or denominator
after reduction. Limits and little-oh in this section are along
the ultrafilter. Write F for the subfield generated over k by all
sequences 2^m with m integral and |m|=O(a). After clearing a common
denominator, any finite list of elements of F consists of finite
sums of terms

    c 2^floor(βa),       c∈k,      β a fixed real number.

Indeed take β to be the limit of m/a and absorb the sublinear shift
in c. Products of such terms are of the same form.

For every large top put Zᵢ=Vᵢ/2^sᵢ. We will construct a derivation
∂ of K fixing F such that all ∂Zᵢ are nonnegative and at least one
is positive. A derivation is additive and satisfies the product rule.
Only the values of this one derivation are required.

Let A be the union of {0} and the sets {Sᵢ−x : x∈Aᵢ} for the large tops.
It is compact, all positive elements are isolated and 0 is an
accumulation point. Assign each actual mark (sᵢ−j)/a to its nearest
element of A, breaking ties arbitrarily. The maximum assignment
error tends to zero by §1. For each fixed δ>0 in A, group the terms
assigned to it across the coordinates of Z, obtaining the vector

    2^(−floor(δa)) k_δ.

Here k_δ is a nonzero vector over k with nonnegative entries. Indeed
the offsets after scaling are o(a) uniformly for that group, there
are at most a+1 marks, and δ is isolated and attained in the limit.
The possible denominator is a power of two of log size o(a).

For sufficiently small ρ>0 the span over k of all k_δ with
0<δ<ρ is a fixed nonzero space W, by nestedness and finite dimension.
Choose a matrix B₀ with columns a basis of W, and a left inverse J
over k. Set U=J Z. Then

    Z = B₀ U + Z₀,        every coordinate of Z₀ belongs to F.               (2)

To see this apply I−B₀ J. Finitely many groups with δ≥ρ belong
to F. In the rest every fixed positive δ is annihilated. For every
ε>0 one may remove the finitely many groups with ε≤δ<ρ on a common
set in the ultrafilter. What remains has denominators dividing a
power of two with exponent at most (ε+o(1))a before applying the
fixed matrix, and bounded size before that application. The fixed
matrix has log height o(a) in every entry. Letting ε decrease proves
that this remainder belongs to k, as required.

### The coordinates of U are algebraically independent over F

Suppose otherwise. Clearing denominators and combining equal shifts
gives a relation

    ∑_β 2^floor(βa) P_β(U) = 0,                                     (3)

with finitely many distinct β and nonzero polynomials over k.
Let h≥1 be the maximum degree and β₀ the largest shift attaining
that degree. Write T for the symmetric h-linear form whose diagonal
is the degree-h homogeneous part of P_{β₀}. It is nonzero, by
expansion of monomials in characteristic zero.

We choose distinct, successively smaller positive δ₁,…,δ_h from A
so that

    T(J k_{δ₁},…,J k_{δ_h}) ≠ 0,

and the limiting position β₀−δ₁−…−δ_h has a unique representation
among the terms of (3), apart from permutations of the selected
positions. The following induction makes uniqueness precise.

Exclude the supports of all shifts β<β₀ by choosing the total of
the δᵢ smaller than every positive β₀−β of that kind. For j=0,…,h
require that any representation

    β₀−δ₁−…−δ_j = β−u₁−…−u_l,       uᵢ∈A,   l≤min(j,deg P_β)

uses β=β₀ and exactly the j selected values, up to order. This holds
at j=0. Given the assertion at j, every sufficiently small new
positive δ has the assertion at j+1. Otherwise take a sequence of
failures tending to zero, fix the shift and number of slots and
pass to limits of the slots by compactness. At least one slot has
limit zero since every positive element of A is isolated and the
left side varies. The other positive slots give a representation at
stage j. They must be exactly the j selected values and hence equal
them eventually by isolation. The sole remaining slot must then be
the new δ, contrary to failure. At each step also keep the partially
evaluated multilinear form nonzero. This is possible since the
vectors J k_δ for arbitrarily small δ span the full coordinate space
of U over k.

Put θ=β₀−∑ δᵢ. There is a positive gap on either side of θ to
every other limiting position in the expansion. Indeed a sequence
of other representations approaching θ would have a limiting
representation by compactness. Its h positive slots are all isolated,
so the representations would eventually agree exactly. Equivalently
one can remove the finitely many isolated selected tuples from the
finite union of compact product sets before taking their images.

Expand (3) using U=J Z and the original actual digits. The terms
assigned to the selected tuples sum exactly to

    2^(floor(β₀a)−∑ floor(δᵢa)) h! T(J k_{δ₁},…,J k_{δ_h}).

Its absolute value is 2^(θa+o(a)). The remaining terms have rates
separated from θ by some fixed η>0, decreasing η to accommodate
the vanishing assignment errors. There are polynomially many terms,
each a power of two times one of finitely many coefficients in k.
Multiply everything by a common denominator of these coefficients
of log size o(a). The lower terms sum in absolute value to at most
2^((θ−η)a+o(a)). The upper terms sum to an integer multiple of
2^floor((θ+η)a), also when that exponent is negative. Thus the
selected and lower terms together are nonzero and too small to
cancel the upper terms. This contradicts (3).

Choose δ>0 small enough that k_δ∈W. Define ∂U=J k_δ and let ∂
vanish on F. Algebraic independence gives this derivation on F(U).
It extends to K by setting derivatives to zero on a transcendence
basis over F(U) and extending over the remaining algebraic extension.
For an algebraic element with minimal polynomial f the rule is
∂x=−(∂f)(x)/f′(x), differentiating the coefficients in the numerator.
This is well defined since f is separable, makes the ideal generated
by f stable under differentiation and gives the unique extension on
each finite subextension. By (2), ∂Z=k_δ, proving the desired signs.

## 4. Incoming payments rule out that variation

All tᵢ, D, 2^a and 2^sᵢ belong to F. Differentiate (1), putting
zᵢ=∂xᵢ/xᵢ and bᵢ=∂Vᵢ/Xᵢ. The vector b is nonnegative and nonzero
since ∂Vᵢ=2^sᵢ ∂Zᵢ. We obtain

    g·z = 0,
    (Δ−R H) z = −b,          R=diag(1+Vᵢ/Xᵢ).

On every nonzero row of H the head pays a positive-rate factor,
so its size tends to infinity. There Vᵢ/Xᵢ≤2/(yᵢ−1) tends to zero,
since Vᵢ<2^(sᵢ−t+1) for t=ν₂(yᵢ+1). On zero rows there is no
change in the matrix. Hence RH tends entrywise to H. The strict
positive vector inequality in §2 persists for RH. For each
sufficiently late actual matrix the geometric series gives
(Δ−RH)^(−1)≥0 entrywise, so z≤0 in K.

Finally the column sums in (1) give g^T=1^T(Δ−H), where 1 is the
vector of ones. Therefore

    g·z = −∑ bᵢ + 1^T(R−I) H z < 0,

contradicting the first differentiated equation. This proves the
theorem. The field and limit arguments are written mathematics,
without a formal verification.
