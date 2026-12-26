# Removing the largest step in every seed tree

Let n be unitary perfect, a=v₂(n), Y=2^a+1, X_p=p^v_p(n) and
t_p=v₂(X_p+1). All logs are binary. Call a prime p of Y a seed,
with payment M_p=p^v_p(Y). Begin at **every** seed with its full
power, even if M_p<X_p. Follow all whole odd payments. Equivalently
put a child q at p when X_q divides X_p+1. The trees are disjoint
because ∏(X_p+1)=2n, a whole child has no other supplier, and
full powers strictly decrease on these links. No seed can be a
whole child of an odd row.

For each vertex v in these trees put

    U_v = (X_v+1)/(2^t_v ∏_{children w} X_w).

This is exactly the product paid by that row to odd recipients
with multiple suppliers. The binary row itself is not counted.
In every tree omit one t_v of our choice, in particular a maximum.
With β=0.36937 define

    Z = ∑ (log U_v)^β + ∑_{t_v≥9, not omitted} t_v^β.

**Theorem.** Uniformly in the omissions, for sufficiently large a,

    Z ≥ a^0.34234.                                                 (1)

The same holds for any subfamily carrying at least δa bits in
seed payments for fixed δ>0, with threshold depending on δ.
There is no bound on the number, depth or arity of the trees.
In particular, arbitrarily many branches and one arbitrarily
large step per tree cannot by themselves account for unbounded a.
The exponent is lower than in [EightSteps](EightSteps.md), but
the largest step of each tree and the direct payments from 2
to split primes are absent.

This uses the external inputs detailed in [FreeStep](FreeStep.md)
and [AllRuns](AllRuns.md). Use the version of AllRuns without abc,
since J_v=1 in its application here. The estimates are written
deductions from the stated inputs.

## Charging the side trees

Fix one tree, take a path from its seed through the omitted vertex
to a leaf, and read it upwards. Write d_v for the odd part left
after removing its one path child, or the whole odd part at the
leaf. Put Z_i equal to this tree's contribution to Z and W_i=1+Z_i.
We claim

    ∑_{path v} (log d_v)^β
       + ∑_{path v, t_v≥9, not omitted} t_v^β ≪ W_i.             (2)

Use the set H consisting of **all** vertices in this tree outside
the path. It is a disjoint union of whole subtrees rooted at the
unchosen children of path vertices. Each root w has external input
I_w=X_w. Every other vertex has its unique whole parent in H.
In the notation of AllRuns every J_v=1 and U_v is unchanged.
The estimate there therefore gives

    ∑_{side roots w} (log X_w)^β
        ≪ 1 + ∑_{v in H} (log U_v)^β + ∑_{v in H, t_v≥5} t_v^β.

The threshold five can be raised to nine. Retain the single
whole-child links with U_v=1 and t_v≤8 inside H. If there are k
resulting paths, the k bottoms either have U_v>1, have t_v≥9,
have no children and X_v in {3,7,31,127}, or have at least two
children. The last type uses at least two distinct targets per
bottom in addition to the |H|−k retained targets, so there are
at most k/2 of them. Hence k≪W_i because no omitted vertex is in
H. The [finite path bound](EightSteps.md#counting-nonunit-steps)
gives O(k) retained nonunit steps, so the cost for 5≤t_v≤8 is
O(W_i). Since d_v=U_v times its side children's full powers,
subadditivity proves (2). The single constant in the side bound
is paid just once per seed, regardless of the number of branches.

## Two estimates for a tree

In [the gap bound](FreeStep.md#1-bounding-the-gaps-between-runs)
replace b by β and r by 1/β. The inequality 2^r>2+1/0.53949 still
holds, so (2) bounds the total path cost outside the omitted step
and one run by O(W_i^r). The two payment estimates then give,
for η=1/20000 and some fixed J,

    log M_p ≪ min( a^(2/3) W_i^(r/3),
                   √a [ W_i^(r(1+η/2)) + (log(2a))^J ] ).

Since r<3, the same optimisation at W_i=a^x gives

    x = 1/[6r(2/3+η/2)] = 36937/400015,
    γ = 1/3 + x(1−r/3) = 136942/400015 > 0.34234,
    log M_p ≪ a^(1−γ) W_i.                                       (3)

## Trees with zero charge

At a leaf of a zero-charge tree the full power is 2^t−1.
If t≤8 this leaf is among 3,7,31,127. At most four trees have
such a leaf. In every remaining zero-charge tree all leaves
must use the single omission, so there is exactly one leaf and
there is no branching. The sole path has all link costs ≤8 and
a Mersenne terminal. By [SeedPathMass](SeedPathMass.md) all these
paths together carry o(a) bits. For a positive-charge tree,
W_i≤2Z_i. Summing (3) and handling the four exceptions gives

    δa ≤ o(a) + O(a^(1−γ)(1+Z)).

The strict margin proves (1).

## Consequences

* If every tree has at most one t≥9, then the sum of
  (log U_v)^β alone is at least a^0.34234 for large a.
  Thus bounded total payments from these odd rows to split
  primes force finiteness under that step condition.
* If those payments are absent, delete the largest step of
  every tree. The remaining large steps have total binary cost
  at least a^0.34234. With k remaining steps of size ≥9, their
  total cost is at least (a^0.34234/k^(1−β))^(1/β) by concavity.
* For fixed bounds on the sum of the odd split payments' log
  sizes and on the total cost of the remaining steps above the
  threshold, a is bounded. A bound on a gives finitely many
  solutions by the integer prefix estimate in TwoSteps.

The lower bound does not exclude large transfers or several
large steps in one tree. The unrestricted finiteness question
remains open.

## Checks

[Accounting tests](check_free_tree.py) reconstruct the payments
independently from the five known examples and enumerate all
20 choices of a path and an omission on it in their nine seed
trees. The 600 synthetic trees exercise 19,971 further choices.
They satisfy the local product identities only. The [transcript](free_tree.log)
and [Lean calculation](FreeStep.lean) check the rational exponent.
These tests do not establish the analytic bound.
