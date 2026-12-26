# A single unrestricted output below a repeated prime

This is a conditional written deduction using the rational-point case
of [OpenAI's truncated Vojta inequality, Theorem A](https://github.com/openai/math/blob/main/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L238-L265)
and the [finite-cover and Laurent estimates](PrefixTorus.md). The
external proofs have not been rebuilt here. All logarithms are binary.

## Statement

In a unitary perfect number start a finite tree at any odd full power
Q=p^f, f≥2, H=log Q. Use distinct odd vertices and actual incoming
edges as in [TreeRamification](TreeRamification.md). Thus a child y
receives P_y, the **entire** part of the parent's successor supported
on its base. Put I_y=Q_y/P_y. Mark up to k vertices for fixed k and
retain the binary payment 2^h_v at each mark, taking h_v=0 elsewhere.
At **one** vertex b of our choice additionally set aside any positive
integer factor Z of the output remaining after tree edges and marks.
In particular Z can pool the outgoing edges to an arbitrary number
of unexamined subtrees. Use

    Q_v+1 = O_v 2^h_v Z^[v=b] ∏_{children y} (Q_y/I_y),
    D = Σ log O_v + Σ_{nonroot y} log I_y,     T = Σ h_v.

All O_v are positive integers. If H→∞ and D=o(H), then

    T ≤ (1/f + o(1)) H,     log Z ≥ (1−1/f−o(1)) H.                 (1)

The error is uniform for fixed k in the sequential sense. There is
no bound on the number, shape, exponents or subsequent payments of
the omitted subtrees. The root can have extra inputs of arbitrary
size. For even exponents we
also have, when T≥εH for fixed ε>0,

    log rad(Z away from p) + ν_p(Z) log p ≥ H−log p−o(H).          (2)

In fact T≥εH is impossible if f tends to infinity. In (2), when the
unrestricted output is coprime to p, the lower bound is for its
radical alone. The final section treats multiple outputs subject to a dependence test.

### A consequence for unbounded numbers of payments

Follow a path from Q through distinct odd prime powers. At the final
row set aside all remaining output as Z. If extra inputs and odd
side payments together cost o(H) bits, then the **first k** binary
payments along the path sum to at most (1/f+o(1))H for every fixed
k, by cutting just after those rows. This works even if the full
number of payments grows without bound. More generally one may
retain k arbitrarily positioned payments in a prefix as long as
the other binary payments in that prefix total o(H). If the path
returns H−o(H) bits to 2, at least (1−1/f−o(1))H bits must come
after any such prefix. For instance with payments in decreasing
order it is impossible to cover the full return to arbitrary
relative accuracy by taking a sufficiently large fixed number of
the largest payments.

## Arithmetic and the two cases

Multiplying gives T+log Z=H+O(D+1) since the product of the
abundancy factors is between 1 and 2. There are at most k+1+D
vertices as every unmarked vertex except possibly b has even O_v.
On a subsequence testing failure we may take T≥εH. Work in the
sequence fields L,k₀ (heights O(H), o(H)), U (log radical o(H))
and K=k₀(U) of [PrefixTorus](PrefixTorus.md). All relevant heights
are O(H) since each child increases log size by at most log I_y.

Treat the marked powers and Z as variables. Expanding any rooted
subtree gives a multi-affine polynomial with coefficients in k₀.
There are boundedly many monomials, and clearing all I_y gives
integer coefficients of magnitude ≤2^(#vertices+D), by the same
stopping choices as in TreeRamification. In particular

    Q = A Z − B,        A,B ∈ K,        A>0.

Here A is the product of the multipliers O_v 2^h_v on the path from
the root to b, all side child payments along that path including
those at b, and the inverses of I_y on the path below the root.
If f is bounded, ν_p(A)=0 eventually since the path multipliers
other than powers of two cost o(H) and every child has a different
base from p. If f tends to infinity, Q itself belongs to U and
Z=(Q+B)/A belongs to K.

### Z transcendental over K

Thus f can be taken fixed. Choose a multiplicative basis u modulo
k₀* for the marked powers, independent algebraically over k₀ by
[PrefixTorus §3](PrefixTorus.md#3-separating-rates). Include the
finitely many small coefficients needed and a transcendence basis
s for their field over the rationals. Work on a smooth projective
model of this coefficient field with u,Z adjoined. Resolve the
zeros and poles of s,u,Z,Q as a reduced normal crossings boundary.
By [the generic-sequence argument](VojtaTwoSteps.md#working-with-generic-sequences)
the height of the log canonical bundle is at most

    log p + log rad(Z away from p) + o(H).

The union count pays p just once. Compare the top logarithmic form
on s,u,Z with the one replacing dlog Z by dlog Q. Both are log
sections. Their ratio is AZ/Q since the coefficient field is
algebraic over the s coordinates. The section height inequality
therefore bounds h(AZ/Q) by the same expression. But its reduced
denominator has log at least H−ν_p(Z) log p, by ν_p(A)=0. Thus
(2) follows, and the left side in (2) is at most log Z. This proves
(1) here, including when Z carries a return to the original prime.

### Z algebraic over K

Use [PrefixTorus §§2–4](PrefixTorus.md). Both Z and, for fixed f,
p are integers algebraic over K, so each is a finite Laurent sum
of U-elements. Each collected term has nonnegative real rate
ρ(x)=lim log|x|/H. Indeed the local estimate there gives negligible
total log denominator for each term by integrality. The archimedean
absolute value of a nonzero such fraction is at least the reciprocal
of its denominator.

For a fixed finite collection of these expansions scale each U-term
x by t^ρ(x), t>0. All the identities used below persist after scaling.
Take one multiplicative basis modulo k₀* for all terms and use its
algebraic independence. The coefficients in k₀ are unchanged.
Evaluating the finitely many identities at actual sequence indices
then gives identities of functions of t on an ultrafilter-large set.
In particular Z(t) stays finite as t decreases to zero. The marked
factors become 2^h_v t^α_v with α_v=lim h_v/H≥0. All O_v,I_y are
left constant. Although the tree can grow, expansion in the fixed
number of variables verifies the identity at its root and at any
fixed number of chosen subtrees. No simultaneous specialisation
of an infinite list of equations is needed.

**Zero test.** Any subtree containing a mark of positive rate has
a root value zero somewhere in 0<t<1. All rows are positive at
t=1. At t=0 every row is finite by the recursion, and a positive-rate
marked row is −1. At the first loss of positivity from t=1 only
the subtree root can be zero, since a zero child makes its parent
−1. This test permits Z(t) of either sign and does not require
a simple zero.

If f tends to infinity then Q(t)=Q t has no positive zero. If f
is fixed and even then Q(t)=p(t)^f cannot be negative. At the
first zero of the root it is possible in principle to touch zero
without changing sign. To rule this out, consider instead the
first zero of **any proper descendant** on decreasing t from 1.
If there is one, its parent is −1 there. When that parent is not
the root it must already have vanished, so this first zero is
at a child of the root, making the root −1. If there is none,
a positive-rate mark must be at the root itself, as any other
marked row of positive rate ends at −1. The root then tends to
−1. This proves the required contradiction in both cases.

For fixed odd f put

    C(x)=(x^f+1)/(x+1)=x^(f−1)−x^(f−2)+…−x+1.

This polynomial is strictly positive on the whole real line,
including C(−1)=f. For each direct child y of the root, of base r,
partition according to r dividing p+1 or not. If r divides p+1,
lifting gives ν_r(C(p))=ν_r(f). Thus the product of all such
child payments **together with** the root's retained binary payment
divides f(p+1), since C(p) is odd. The marked weight in these
child subtrees and at the root is ≤log(f(p+1))+D+1 by cancellation
in the disjoint child subtrees. This is H/f+o(H).

If r does not divide p+1 then P_y divides C(p). We show no such
child subtree can have a mark of positive rate. Otherwise choose
one such child on the sequence, possible since there are at most
k marks. The quotient C(p)/P_y is an integer of height O(H)
algebraic over K, because P_y is given by the subtree polynomial
divided by I_y. Apply the same finite Laurent representation to
this one additional integer. Now

    C(p(t)) = Q_y(t) (C(p)/P_y)(t) / I_y.

The right side has a positive zero by the zero test, whereas the
left side is strictly positive. Thus the remaining marks together
contribute o(H). This proves (1).

## More than one unrestricted vertex

Allow any fixed number m of unrestricted positive integer outputs
Z₁,…,Z_m at distinct vertices, replacing log Z by Σ log Z_i in
the balance and in (1). The bound (1) persists in either case below
in the same sequence field.

* All Z_i are algebraic over K.
* Some Z_j is transcendental over K with **all the other Z_i**
  adjoined.

Indeed in the first case each Z_i(t) remains finite at zero, so
the first-loss-of-positivity proof is unchanged. For f tending to
infinity use Q(t)=Q t. The odd fixed exponent argument works
even if several different children have unrestricted outputs below
them, since only one child with a positive-rate mark is tested at
a time. The retained root binary payment and the selected child
powers still divide f(p+1), irrespective of any unrestricted factor
of the root's successor.

In the second case write Q=A Z_j−B with A,B now depending also on
the other Z_i. The slope A is nonzero at the actual values. For
unbounded f this contradicts Q∈K. For fixed f take a transcendence
basis from the other outputs over K and include their algebraic
dependences by descending finitely many K-coefficients. Explicitly
take the finite list of U-elements needed for these coefficients
and the marked powers, then take a multiplicative basis u as above.
The selected outputs stay independent over this smaller field and
the others are algebraic over it with the selected outputs adjoined.
After adjoining Z_j the logarithmic derivative with respect to Z_j
still fixes every other output, by separability. Compare the same
two top forms with the basis outputs included in both. The union
count is at most log p plus log rad of ∏ Z_i away from p, up to o(H).

The p-order of A is at most Σ_{i≠j} ν_p(Z_i). Indeed A contains
each additional unrestricted multiplier on the path to j once.
Side subtrees enter only through single actual payments of bases
different from p. As before all O and I together have log size o(H)
and contain no p for fixed f. Thus

    H−log p ≤ log rad((∏ Z_i) away from p) + Σ ν_p(Z_i) log p + o(H)
            ≤ Σ log Z_i + o(H).

This proves (1). Consequently for two unrestricted vertices a
counterexample to (1) would require **both** outputs transcendental
over K but algebraically dependent over K. In particular either
output being of negligible log radical suffices for (1) with two
outputs. No assertion of independence is made for actual transfers.

## Scope

[Lean checks](TreeTail.lean) cover local affine substitution, signs
and the numerical inequalities ([output](TreeTail.log)).
[Finite controls](check_tree_tail.py) cover 504 signed tail
polynomials, the possible overlap of p+1 and C(p), and 14,800
valuation comparisons ([output](tree_tail.log)). These are checks
of local steps. They do not prove the Vojta or Laurent deductions.
The result permits large transfers out of several separate branches
and permits all-simple trees.
