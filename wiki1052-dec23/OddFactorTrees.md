# An odd divisor of an exponent removes one payment variable

Fix k≥2. Use the trimmed trees of [ForkRigidity](ForkRigidity.md)
with up to k full binary payments marked per tree. All leaves are
marked. Let a=ν₂(n) be large, L=log₂ a, and T the sum of the marked
exponents in one tree. Put D=log₂(WV), where W multiplies the extra
input ratios I and V multiplies the remaining output multipliers O.
In particular D can be zero. All logs below are binary.

**Local bound.** If any vertex has full power q^f with an odd prime
dividing f, then

    T ≪_k a^(1−1/k) [(1+D)(D+L)L]^(1/k) + 1+D.                  (1)

There is no ratio condition on the payments, and no simplicity
condition on children. The argument uses Matveev, with no abc input.
If the children of the chosen vertex receive only first powers on
their incoming tree edges, D+L inside the brackets can be replaced
by 1+D.

**Global consequence.** Write B=a+1−ΣT+2 log W_total, and let Z
count the trees in (1) with D=0. Then

    Σ_{trees in (1)} T ≪_k (B+1+Z) a^(1−1/k) L^(2/k).            (2)

Indeed ΣD≤B+1 by cancellation as in ForkRigidity, D≥1 when positive,
and [(1+D)(D+L)L]^(1/k)≪(1+D)L^(2/k). If first recipients are
unmarked then Z=0. In that case a positive fraction of the weight
on these trees requires B ≫_k a^(1/k)/(log a)^(2/k), improving
the exponent 1/(k+1) from the general tree bound for this case.
For k=2 the final section shows Z≤1. The general bound (2) retains Z. It does not cover exponent 2 or
higher pure powers of two.

## Exact factorisation at one vertex

Let h_j denote the marked exponents of the tree. For each vertex y
write T_y for their sum in its subtree, Q_y for its full power,
P_y=Q_y/I_y for its incoming edge, and

    b(x)=log(1+1/x),    S_y=Σ_{z in subtree y} b(Q_z).

Cancellation gives P_y=A_y 2^T_y 2^(−S_y), with A_y the product
of O/I on the subtree. We have S_y≤1 by unitary perfection.
Thus |log Q_y−T_y|≤D+1. There are at most k+D vertices since
each unmarked vertex has even O.

At v with Q=Q_v=w^ℓ, ℓ an odd prime, w an odd prime power,
write h for its mark or zero. Then

    Q+1=O_v 2^h ∏ P_y

over its children. The entire binary part divides w+1. For an odd
child base r dividing w+1, the r-valuation of Q+1 exceeds that of
w+1 by exactly ν_r(ℓ) by lifting. Each edge contains the entire
r-part of Q+1. Select the children whose bases divide w+1. Then

    w+1 = o 2^h ∏_{selected} P_y / d,

where o divides O_v and d=ℓ if ℓ occurs as a selected base,
otherwise d=1. A selected base ℓ requires edge exponent at least 2.

Put U=h+Σ_selected T_y, S=Σ_selected S_y and R=Σ_omitted S_y.
The two exact formulae are

    w = C 2^U 2^(−b(w)−S),     Q = A 2^T_v 2^(−b(Q)−S−R),

where C=(o/d)∏_selected A_y and A=O_v∏_all A_y. Their rational
heights (log maximum of numerator and denominator) are at most
D+log d and D respectively.

## A short relation between payments

We show there is a nonzero vector c with entries 0,1,−1 and

    |Σ c_j h_j| ≪_k (1+D)(D+L)L =: H.                            (3)

Here H denotes the product on the right, with an implied constant
in the inequality. We can assume D≤a since otherwise (1) is trivial.
Then ℓ≪a by the bound on log Q. If any mark is at most K H, for
a sufficiently large fixed K, use that mark alone. Assume henceforth
every mark exceeds K H.

All Q_y have log at least KH−D−1. If U>0, log w≥KH−D−log d−2
by the exact formula. Consequently

    |C^ℓ A^(−1) 2^(ℓU−T_v) − 1| ≤ 2^(−KH/2)

for large a and K, since at most k+D terms occur and ℓ≪a.
For U=0 take C=w instead, of height ≤D since w+1=o/d, and the
same estimate follows from Q alone.

By [Matveev's theorem, as stated in Theorem 2](https://arxiv.org/pdf/1707.07519#page=4)
a nonzero difference has log absolute value ≥−C₀(1+D)(1+D+log d)L
for an absolute constant C₀. Indeed the three positive rational
numbers are C,A,2, their heights are as above, and all exponents
are O(a²). Omit trivial factors. Thus for large enough K there is
exact equality. If d=1 this reasoning throughout permits H=(1+D)²L.
For U=0 equality is impossible since w is odd and T_v>D, by
taking 2-valuations. Hence U>0 and the original C applies.

Taking logs and cancelling the leading terms now gives

    ℓ (b(w)+S) = b(Q)+S+R.
    2 (b(w)+S) ≤ R ≤ ℓ (b(w)+S).

The lower bound uses Q≥w and ℓ≥3. In particular at least one child
was omitted. Choose the largest individual term in R and the largest
in b(w)+S. Their ratio in either direction is at most ℓ(k+D+1).
Since 1/(2x)≤b(x)≤2/x for x≥1, the corresponding log sizes differ
by O_k(L). The omitted term has log size of its argument within
D+1 of some T_z in an omitted subtree. The other argument has log
size within D+log d+2 of U or some T_y in a selected subtree.
These two sums involve disjoint, nonempty sets of marks. Their
difference gives (3), in fact with error O_k(D+L) in this case.

## Removing a variable from the polynomial estimate

For completeness, write H' for a sufficiently large constant times
H covering (3) and 1+k+2D. If H'≥a use T≤a+1. Otherwise take
M=floor((a/H')^(1/k)). Bounded M is also trivial. Choose an index
with coefficient ±1 in (3). Apply simultaneous Dirichlet approximation
to the other at most k−1 marks divided by a. Obtain 1≤Δ≤M^(k−1)
and nonnegative integers n_j with |Δh_j−an_j|≤a/M for these marks.
Recover the missing n_j by the signed relation, setting it to zero
if negative, which only decreases its error. Thus

    E=Σ |Δh_j−an_j| ≤ 2k a/M + ΔH' ≤ (2k+1)a/M,
    a/Δ ≥ M H'.

Use the [local polynomial argument of TwoReturns](TwoReturns.md#a-local-estimate-with-k-marked-vertices)
with these n_j and Δ. Its complexity C_tree≤1+k+2D≤H'.
For clarity, if all n_j vanish, T≤E. Otherwise the resultant
alternative there gives either

    T≤C_tree Δ+2E+log Δ+log W+1,

or the common factor alternative requires

    a/Δ−E/Δ−2 ≤ log W+log Δ.

The latter fails for sufficiently large M in terms of k since
E/a≤(2k+1)/M, log W≤H' and log Δ≤(k−1)log M. The root-product
error used there is valid since Δ 2^(−a/Δ)≤M^(k−1) 2^(−M).
This proves T≪_k a/M and hence (1).

## Scope and checks

In the two-vertex zero-cost case the child is Mersenne prime and
t≤2 by [TwoReturns](TwoReturns.md). At the root, w+1>4 forces
the child to divide w+1, impossible since its edge exponent is one
and the odd quotient exceeds one and cannot divide 2^t. If w+1≤4
then w=3 and 3^ℓ+1=4 times the child. These exceptions involve
the single base 3, so at most one tree. A terminal with successor
a power of two cannot have an odd exponent factor by the same
geometric quotient. Thus for k=2 one may replace Z by 1.

[Lean](OddFactorTrees.lean) checks three local inequalities or
identities ([output](OddFactorTrees.log)). [Finite tests](check_odd_factor_trees.py)
cover factor splitting and approximation recovery ([counts](odd_factor_trees.log)).
The Matveev application and global deduction are written mathematics.
