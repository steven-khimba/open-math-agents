# A linear cost for every perfect power in a payment tree

**Conditional written deduction.** Use the rational-point case of
[OpenAI, Theorem A, effective truncated Vojta inequality](https://github.com/openai/math/blob/main/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L252-L265).
The statement was checked against the TeX source. Neither the external
proof nor the argument below has been independently verified here.
All logs are binary. The constants need not be effective in this proof.

## Application to #1052

In a unitary perfect n let a=ν₂(n). Use the trees of
[TwoReturns](TwoReturns.md), trimming each first branch to paths to
at most k marked vertices, for fixed k≥1. Retain the full binary
payment at each mark. At a vertex v let Q_v be its full odd power,
I_v its ratio to the incoming edge, and O_v the remaining factor
of Q_v+1 after removing tree edges to children and any retained
binary payment. For a tree put

    D = Σ log(I_v O_v),    T = sum of its marked exponents.

For **every** vertex v with repeated base, writing D_v for the
same cost on its subtree, we obtain

    log Q_v ≪_k 1+D_v.                                             (1)

This includes squares and all higher powers with no scale condition
on the marks. There may be arbitrarily many unmarked vertices.
In particular, for B=a+1−ΣT+2Σ log I_v across the trimmed trees,

    Σ_{trees containing a repeated base} T ≪_k (B+1) a^(1−1/k).    (2)

For k=2 the right side is O((B+1)√a). For k=3 it is O((B+1)a^(2/3)).
There is no extra count of zero-cost trees. This strengthens the
conclusions of [BalancedTrees](BalancedTrees.md) and
[OddFactorTrees](OddFactorTrees.md) using a stronger external input.

To deduce (1) use the general statement below on the subtree rooted
at v. Its multipliers are

    R_y = 2^h_y O_y / ∏_{z child of y} I_z,

with h_y=0 off the marks. There are at most k+D_v vertices since
each unmarked O_y is even. The unmarked multiplier heights sum to
at most D_v and the union of prime supports at marks costs at most
1+D_v. Every descendant has log size ≤log Q_v+D_v, since the incoming
odd edge divides half the parent's successor. If D_v>log Q_v there
is nothing to prove, otherwise use C=2 in (3).

For (2), any such tree has a mark below or at a repeated base.
The sum of all marks in that subtree is at most log Q_v+D_v+1 by
multiplying the identities and using ∏(1+1/Q_y)≤2. Drop one of
these marks, keeping the vertices. The new cost is O_k(1+D).
With k−1 marks the local polynomial bound of TwoReturns gives

    T ≪_k a^(1−1/k)(1+D)^(1/k) + 1+D.

If no marks remain use the dropped mark bound directly. Positive
D are at least 1, and ΣD≤B+1 by [cancellation](ForkRigidity.md).
When D=0 a repeated base is bounded by (1), so only O_k(1) such
trees occur by disjointness. This proves (2). In fact the sum of
the log sizes of the **highest** repeated vertices (those with no
repeated ancestor in their trimmed trees) is O_k(B+1), by applying
(1) to their disjoint subtrees and the same zero-cost argument.

## Reduction to one canonical forest

Starting at 2, follow only edges into odd primes of exponent one.
Each such prime has exactly one incoming edge, so all reached paths
are forced. Within each first branch of this simple forest keep
the k largest binary payments or all if fewer. Put E_k=a+1 minus
the total kept. Then

    1+E_k ≍_k 1+min B,

where the minimum ranges over spanning trees and up to k marks per
first branch. In fact every spanning tree contains those forced
paths, so min B≤E_k, with all retained inputs whole. For the other
direction take any trimmed forest and remove every subtree starting
at a highest repeated vertex, including a whole first branch if its
root is repeated. The removed marked weight is O_k(B+1) by the
subtree payment bound and disjointness above. Every remaining mark
lies on a forced path. Choosing the largest payments on these
canonical branches can only increase the retained weight. Hence
E_k≤B+O_k(B+1).

This removes the optimisation over split inputs up to constants.
For instance any lower bound tending to infinity proved for E_k
carries over to every B for this fixed k. The statement says
nothing uniform as k grows. [A finite check](check_simple_pruning.py)
enumerates all spanning trees on the five known examples and tests
the payment comparison after pruning for k=1,2,3 ([output](simple_pruning.log)).

## A general tree theorem

Let X_v be positive integers on a finite rooted tree and let

    X_v+1 = R_v ∏_{w child of v} X_w

for positive rationals R_v. Put H=log X_root and assume all log X_v
are ≤CH for fixed C≥1. Suppose the root is any integer perfect power
greater than one. Mark at most k vertices. Write h for log height
of a reduced fraction and rad* for the product of the distinct primes
in the numerators or denominators of a **list**, counted once across
the list. Then

    H ≪_{k,C} #vertices + Σ_unmarked h(R_v)
                         + log rad*((R_v)_marked).                 (3)

For a bounded tree one may mark every vertex. Thus even when the
multipliers have large denominators, their combined prime support
must have log size comparable to H. This uses the height cap.

### Passing to a fixed Laurent polynomial

Assume a sequence violates (3). Then H tends to infinity and its
right side without the implied constant is o(H). Pass to a
nonprincipal ultrafilter. Use the sequence fields L of height O(H)
and k₀ of height o(H) from [VojtaTwoSteps](VojtaTwoSteps.md#working-with-generic-sequences).
The latter is relatively algebraically closed in L by the rational
root bound. The number of marks may be fixed. Each marked R_v has
height O(H) by the following direct estimate. At a vertex the positive part
of log R_v is at most log(X_v+1). The total signed sum over the tree
is H+Σ log(1+1/X_v). Thus the sum of negative parts in absolute
value is O_{k,C}(H), since the unmarked heights total o(H). Now
the log of the denominator is bounded by Σ_children log X_w
= log(X_v+1)−log R_v, which suffices.

Write the root as a multi-affine polynomial in the marked R_v.
There are at most 2^k monomials. Each coefficient has height o(H),
since the expanded terms correspond to choices of stopping at −1
or continuing at each vertex. Clearing the product of all unmarked
denominators gives integer coefficients of magnitude at most

    2^(#vertices + Σ_unmarked h(R_v)).

This accounts for growing tree size without taking a model of
growing dimension. The polynomial may vary along the sequence.

Take positive representatives u₁,…,u_r of a basis for the subgroup
generated by the marked multipliers modulo k₀*. It is free abelian
since h(x^m)=|m|h(x). Each representative is a fixed monomial in
the marked multipliers and has log radical o(H). The u are
algebraically independent over k₀ by [PrefixTorus, separating
rates](PrefixTorus.md#3-separating-rates). Specifically, on a minimal
dependent list the logarithmic partial derivatives of the last entry
would be small by comparing top log forms with negligible count.
Taking norms to the rational function field makes the constant
derivatives rational. Clearing denominators then gives a multiplicative
relation modulo k₀*, impossible by the basis choice.

Substitution gives X_root=P(u), a Laurent polynomial over k₀.
It is nonconstant since H is the root height. In particular r≥1.
The substitution at a marked vertex is a positive small coefficient
times u to an integer vector, with these vectors spanning rank r.

### Why some irreducible factor has multiplicity one

Take an integer direction in u-space nonorthogonal to at least one
marked vector. At each index vary u_i by the factor exp(b_i s) in
this direction b, keeping all coefficients fixed. The resulting
functions of s compute the original tree on an ultrafilter-large
set by the polynomial identity. Individual rows remain real analytic
for finite s. Choose a deepest varying multiplier and orient the
line so it decreases. Its children are constant and it reaches a
zero of its row in finite time. At the first boundary of simultaneous
positivity, no nonroot row can vanish, since its parent would be −1.
So only the root vanishes.

Before the boundary, ln(X_v+1) is affine plus the sum of the child
logarithms, and y ↦ ln(exp(y)−1) is increasing and concave for y>0.
Thus ln(X_root+1) is concave, starts positive and reaches zero
smoothly with strictly negative derivative by the secant bound.
This is the simple-zero argument of [BalancedTrees](BalancedTrees.md).
If every nonunit factor of P over k₀ had multiplicity at least two,
specialising the fixed factorisation would preclude that simple
zero, as Laurent monomials never vanish on the positive line.
Hence P=gJ with g irreducible nonunit and g not dividing J.

### A logarithmic tensor on the cover

Write X_root=x^e, with integer x>1 and e≥2. Either e is constant
along the ultrafilter or e tends to infinity. Descend the coefficients
of P,g,J to a finitely generated F⊂k₀ with transcendence basis s over
the rationals. Work on a smooth projective model of F(u,x) in the
constant case and F(u) otherwise. In the first case this is a finite
extension of F(u). Use the reduced normal crossings boundary D
of zeros and poles of s,u and the nonzero coefficients of P,g,J,
resolving maps and boundary. In the unbounded case also include
the zeros and poles of P, since log rad(X_root)≤H/e=o(H).

In either case the count is o(H). All coordinates are rational
sequences. The points are generic on this fixed model, so applying
Theorem A at every fixed positive loss gives h(K+D)≤o(H), as in
[the model convention](VojtaTwoSteps.md#working-with-generic-sequences).
Consequently the ratio of two nonzero sections of any one fixed
positive tensor power of K+D belongs to k₀ by the section height
bound. Use the nonzero top form

    Ω = ∧ dlog s ∧ ∧ dlog u.

If e tends to infinity, replace one dlog u_i by dlog P. This is
another log form and its ratio is u_i P_i/P, with P_i the partial
derivative. For some i this is nonconstant over k₀, since P has
two different monomials. Independence contradicts the ratio bound.

For fixed e replace dlog u_i by dlog g, giving Ω_g. We claim

    Ω ⊗ Ω_g is a section of 2(K+D).                              (4)

It suffices to check divisors on the smooth model. Along D both
forms have at worst simple poles since a wedge of logarithmic
differentials has this property in a local parameter. Outside D
the form Ω is regular. Here g has no pole, and Ω_g has at worst
a simple pole at a zero of g. At each such divisor E, Ω must vanish.
To see this we make explicit a localisation of the coefficient field
when choosing the model.

Choose a nonzero polynomial b(s) so that F is represented by a
finite étale integral algebra over Q[s,1/b] with fraction field F,
containing all required coefficients and their nonzero inverses.
This is possible by a primitive element and localisation. Include
b(s) in the old boundary at the outset, at negligible cost.
Outside that boundary these elements are regular by normality.
The resulting map to this smooth base times the u-torus has full
rank wherever Ω does not vanish. It is étale there by the Jacobian
criterion. The divisor g=0 on the target is generically reduced and
shares no component with J=0 after further localisation in s.
Indeed this holds over F by the factorisation, and vertical components
can be removed by shrinking the base, again at negligible cost.
An étale map sends the generic point of E to a codimension-one
point and preserves the order of its local parameter. Thus P has
order one along E, contradicting P=x^e. This proves (4).

Now take the ratio of (4) to Ω ⊗ Ω. It is u_i g_i/g, nonconstant
for a coordinate i on which the monomial powers differ. This is
impossible by independence over k₀ and the section height bound.
The proof of (3) follows.

## Checks and limitations

[Lean checks](TreeRamification.lean) cover the order inequality,
the integer valuation contradiction, and two local real-variable
steps ([output](TreeRamification.log)). [Exact tests](check_tree_ramification.py)
use polynomial gcds and real-root counts to test simple positive zeros
in 958 Laurent restrictions, including zero and mixed slopes
([output](tree_ramification.log)). These do not check the algebraic
geometry or the global proof.

The constants depend on k. A sequence with an increasing number of
large payments per branch remains possible. Even for fixed k, (2)
allows most retained payments to come from wholly simple branches.
