# A superlogarithmic lower bound for the binary forest defect

Let n be unitary perfect, a=v₂(n)≥1, and X_p=p^v_p(n). Thus
∏(X_p+1)=2n over the primes dividing n. All logarithms are binary.
Start at 2. At any reached vertex p follow any number of odd q
for which the **entire** X_q divides X_p+1. A prime can have only
one such supplier by the product identity, so the reached odd
vertices form a forest. Take V to be their number and put

    Δ = a+1−V.

This includes both the simple forest stopped at repeated bases
and the larger forest stopped only at primes with more than one
supplier. Branching and transfers at internal vertices are allowed.
There is no bound on the number, support or size of the repeated
powers outside the forest.

**Result.** For every such forest,

    a ≤ 2^Δ+1.

More strongly, as a tends to infinity,

    Δ ≥ (1−o(1)) log a · log log a / log log log a.                 (1)

This improves the [branchwise iterated-logarithm bound](../erdos1052-research/research/erdos1052/erdos1052-defect-branchwise-tower-new.md)
for the simple forest. The proof uses the positive expansion from
[the odd-index binary weight argument](../erdos1052-research/research/erdos1052/erdos1052-odd-index-binary-weight.md)
on the entire forest. For 2^a+1 itself, counting ones in the final
integer would give almost no information. We instead track how far
the lowest positive term must carry to make the single bit of 2^a.
The result permits large Δ and leaves the uniform bound on a open.

## 1. Integer multipliers and the first three levels

Define E₀ and E_v by the exact equalities

    2^a+1 = E₀ ∏_{roots r} X_r,
    X_v+1 = 2 E_v ∏_{children w} X_w.

All E are positive integers. Let P=E₀∏ E_v. Cancelling forest
vertices gives

    2^V P = (2^a+1) ∏_{v in forest} (1+1/X_v) ≤ 2^(a+1),

so P≤2^Δ. In fact P>1. A leaf has E_v=(X_v+1)/2≥2, and an empty
forest has E₀=2^a+1. If D denotes all odd factors left over, with
multiplicity, and t_v=v₂(X_v+1), then P=D·2^(Σ(t_v−1)). The
bound allows both sources of defect to vary.

Call a vertex marked if E_v>1 and also allow a mark at 2 if E₀>1.
Depth starts at 0 for 2. **There is a mark at depth at most three.**
Suppose otherwise. At each unmarked odd vertex the child product
is (X_v+1)/2. A value X_v equal to 2 modulo 3 therefore needs a
child with base 3. A value divisible by 3 needs a child with value
2 modulo 3, since its child product is 2 modulo 3.

For odd a the seed is divisible by 3 and the unmarked seed has a
root with base 3. For even a the seed is 2 modulo 3 and has a root
of residue 2, which in turn needs a child with base 3. In both
cases the vertex with base 3 would then have a child of residue 2
which would need base 3 again. Reusing the vertex is impossible.
This argument works for every exponent on 3, including even ones.

## 2. A positive polynomial

Define polynomials recursively, starting at the leaves.

    f_v(z) = z [(E_v−1) + E_v (∏_w(1+f_w(z)) − 1)],
    f(z)   =    (E₀ −1) + E₀  (∏_r(1+f_r(z)) − 1).

Here w runs over children and r over roots. The coefficients are
nonnegative integers and the constant term of each f_v vanishes.
The recurrence gives 1+f_v(2)=X_v. Evaluating at 1 instead multiplies
all the E factors in the subtree. Consequently

    f(2)=2^a,      f(1)=P−1 < 2^Δ.

Each mark contributes a positive singleton term at its depth by
taking that mark's E−1 and carrying it up through the ancestors.
Thus the least degree d with nonzero coefficient is at most 3.

Regard the coefficients as P−1 individual powers of 2. Replacing
two equal powers by the next higher one reduces the count by one.
The final binary representation is the single power 2^a. A copy
at depth d must pass through a−d such replacements, giving
a≤d+P−2≤2^Δ+1.

## 3. Counting degrees by leaves

Let K be the number of distinct degrees in f. The gap between any
successive occupied degrees i<j is less than Δ. Indeed the positive
sum up to i is at most 2^i f(1)<2^(i+Δ) and is divisible by 2^j,
since j≤a, the total is 2^a and all remaining powers are divisible by 2^j. The same estimate reaches a from the final degree.
Therefore

    a ≤ 3 + (Δ−1) K.                                               (2)

Each nonempty choice of terms in f selects an antichain of marked
vertices. At a vertex one either chooses its own E−1 or uses
nonempty choices from some children. A chosen antichain determines
the term uniquely because it determines the union of paths to 2.
In particular its degree is the number of odd vertices in that
union. The mark at 2, if present, only adds the constant term.

Write L for the number of leaves of the odd forest, s for its
number of marks, excluding 2. When L≥1, partition the vertices
into L chains by continuing down one chosen child at each nonleaf.
If chain i contains s_i marks, an antichain uses at most one.
Including the empty choice to allow for the constant term gives

    K ≤ ∏(1+s_i) ≤ (1+s/L)^L,       s ≤ Δ.

The leaf multipliers (X_v+1)/2 are distinct integers at least two,
so (L+1)!≤P≤2^Δ. Combining these estimates yields a finite bound

    a ≤ 3 + (Δ−1)(1+Δ/L)^L,       (L+1)! ≤ 2^Δ.                  (3)

For L=0 one has Δ=a+1. With L≥1, the factorial implies
L≤(1+o(1)) Δ/log Δ. Since L log(1+Δ/L) increases with L,
(3) gives log a≤(1+o(1)) Δ log log Δ/log Δ. Inverting the
increasing asymptotic scale gives (1). Explicitly, putting
H=log a, substituting Δ=(1−ε)H log H/log log H on the right gives
(1−ε+o(1))H for every fixed ε>0, which cannot suffice.

## 4. What this measures

For the maximal forest stopped at the first split prime, let U be
the number of odd bases outside the forest and let m be the number
of all odd bases. The valuation at 2 gives the unconditional identity

    Δ = U + (a+1−m) = U + Σ_{all odd p} (v₂(X_p+1)−1).

Thus in any growing family, either many odd bases are unreachable
by whole payments or many units of the valuation at 2 are spent
beyond the first at each odd base, or both. Repeated powers with
one supplier do not by themselves remove a vertex from this larger
forest. The estimate gives no upper bound on either term.

## Checks

[Lean](DefectCarry.lean) checks the general positive-sum bound (2)
for an arbitrary finite collection of exponents with repetitions,
as well as the two local residue implications. [Axiom report](DefectCarry.log).
The tree argument, counting and asymptotic deduction are written proofs.

[Python](check_defect_carry.py) enumerates 51 distinct choices of
whole edges over the five examples, expands the polynomial with
individual antichains retained and checks the identities, height
bounds and leaf inequalities. [Output](defect_carry.log). These
examples do not exercise a repeated reached base or a fork below
2. The accompanying synthetic controls in [the separate test](check_defect_trees.py)
cover branching, carries and the local residue cases.

## 5. When few primes receive the leftover odd factors

Let D be the odd part of P as above. If D has at most r distinct
prime divisors, for fixed r≥0 the leaf argument improves to

    Δ ≫_r (log a / log log a)^(1+1/(r+1)).                         (4)

Indeed every leaf multiplier E is supported on at most the same
r+1 primes, including 2. At most (1+y)^(r+1) such integers have
log E≤y by counting exponent vectors. At least half the L leaves
have log E≤2Δ/L. Thus L≪_r Δ^((r+1)/(r+2)) for Δ≥1. Substitution
into (3) and inversion give (4).

If D is fixed, or more generally Ω(D)=o(log a / log log a), then

    Δ ≫ (log a)² / log log a.                                     (5)

For the proof assume Δ≤(log a)², the other case being immediate.
By (3), L≫log a/log log a. At most Ω(D) leaves have an odd factor
in E, so at least L/2 are of the form X=2^t−1 at large a. These
are prime. Indeed if X=q^e with e even then X≡1 modulo 8, making
X+1 twice an odd integer greater than one. For odd e>1 the quotient
(q^e+1)/(q+1) is odd and greater than one. Primality forces the
distinct t to be prime. The sum of t−1 over these leaves is at
least a constant times L² log L by the elementary prime counting
upper bound recalled in [SparseComplement](SparseComplement.md).
This sum is at most Δ, proving (5). In particular (5) covers the
case of no leftover odd factors, with all branch widths allowed.

[DefectLayers](DefectLayers.md) gives a different strengthening using
the factorisation of a. [SignedLayers](SignedLayers.md) treats partial
payments with an explicit cost for the additional suppliers.
