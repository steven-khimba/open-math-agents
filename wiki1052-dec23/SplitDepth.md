# How far can a split payment travel?

Let n be unitary perfect, a=v₂(n), Y=2^a+1 and X_p=p^v_p(n).
Use binary logarithms, β=0.36937 and γ=0.34234. At each odd
prime p put t_p=v₂(X_p+1). The q-part of X_p+1 is a payment
to q if q is odd and the part exceeds one. Allow p=2.
Incoming payments multiply to X_q. A split prime receives two
or more payments. A seed is a prime dividing Y.

Join each odd supplier to every recipient whose **entire** full
power it pays. These links strictly decrease full powers, since
the recipient is at most (X_p+1)/2. They give disjoint trees
covering every odd prime, with roots precisely the union of the
seeds and the split primes. Contract each tree to its root.
Keep all other payments from odd suppliers as directed edges,
called transfers. Every transfer ends at a split root. Parallel
edges and loops are allowed.

Choose any set B of transfers whose removal leaves no directed
cycles. Let d be the largest number of split roots on any surviving
directed path, counting an isolated split root as one, with d=0
when none exist. For a transfer e of size m_e put w_e=(log m_e)^β.
Use either of these conventions for omitting steps.

* **I.** Omit a largest step in each tree except those rooted
  at split primes of exponent two. Put u=1.
* **II.** Omit a largest step in every tree. Put u=2+η for
  any fixed η>0.

Define the remaining cost over the **entire** forest by

    T = 1 + ∑_{e in B} w_e + ∑_{t_v≥9, not omitted} t_v^β.

No surviving transfer, however large, contributes directly to T.
No payment from 2 is charged.

**Result.** With the external inputs of [FreeTree](FreeTree.md)
and [rational abc](Height.md#input-and-scope), for large a,

    log a ≪ (u/β)^d log(2T).                                     (1)

Under I there is also a bound using the number of suppliers.
For a path π of split roots let b_i be the number of surviving
incoming transfers to root i, increased to one if zero. Then
for some absolute C≥1,

    a^γ ≤ C T max_π ∏_{i in π} (C b_i^(1−β)).                    (2)

The empty product is one. Every choice of B works. For example
one may take just the transfers to roots at least as large as
the sending tree's root in full power, including loops.

In particular, bounded T forces d ≫ log log a, and under I with
bounded numbers of suppliers it forces d ≫ log a. Bounded T
and bounded d give finiteness even with no bound on the number
of trees, the number of suppliers or the sizes of surviving
payments. This leaves long paths, costly cuts and large remaining
steps as possible ways to sustain unbounded a.

## Local estimate at a split root

In tree i let U_v be the product of transfers paid by v,
including removed ones. Write

    H_i = log X_i,     W_i = 1 + ∑_{v in i} (log U_v)^β
                              + ∑_{v in i, t_v≥9, not omitted} t_v^β.

For **every split root**, including split seeds, we claim

    H_i^β ≪ W_i^u.                                                (3)

Write P=X_i=p^e, e≥2, E=W_i^(1/β). Take a path through an
omitted step t, temporarily choosing one even if none was omitted.
The [side-tree bound](FreeTree.md#charging-the-side-trees) and
[gap induction](FreeStep.md#1-bounding-the-gaps-between-runs)
use no seed hypothesis. They give the expansion of FreeStep (5)

    P= A 2^(t+h) − B₀ 2^h + C₀,      A 2^t>B₀>C₀≥1,

where h is a run length, possibly zero, and log(2AB₀C₀)≪E.
In particular H_i≤t+h+O(E). Also t+h≤H_i+1 by multiplying
the tree identities

    P ∏_{v in i}(1+1/X_v) = 2^(∑_{v in i} t_v) ∏_{v in i} U_v

and bounding the product of abundance factors by 2.
The run modulus gives h≪t+E from the size of its input.
Thus with no omission we have t≤8+E and H_i≪E.

For an omission apply abc with loss 1/10 to the two sums

    P + (B₀ 2^h−C₀) = A 2^(t+h),
    (A 2^t−B₀) 2^h + C₀ = P.

In the first sum the common gcd divides A because P is odd.
In the second it divides C₀. Each has log O(E), so restoring
the gcd after applying abc costs O(E). The radicals give

    0.9 H_i ≤ log p + h + O(E),
    0.9 H_i ≤ log p + t + O(E).

For e≥3 add and use t+h≤H_i+1. The coefficient left over
is at least 1.8−2/3−1=2/15, proving H_i≪E. For e=2 the
first inequality gives H_i≪h+E. In FreeStep (7) the exponent
in the dense divisibility estimate is t+O(E). If t=O(E) we
already have h≪E. Otherwise the proof there yields

    h ≪ E^(2+η) + (log(2t))^J

for fixed J. Since t≤H_i+1, the last term is o(H_i) as
H_i grows. Absorption gives H_i≪E^(2+η), proving (3).

In particular only O(1) split roots can have W_i=1, by the
distinctness of the full powers. For all others W_i≤2(W_i−1).

## Propagating the bound

Put y_i=H_i^β at split roots. Set the level of each split root
to one plus the maximum level of any retained successor, taking
zero for the empty maximum. Let S_j be the sum of y_i at levels
at most j, so S_0=0. All transfers retained from these levels
end at levels at most j−1. Into any root i the total retained
weight satisfies

    ∑ w_e ≤ min(H_i, b_i^(1−β) y_i).

Indeed every log payment exceeds one, their sum is at most H_i,
and concavity gives the second bound. By subadditivity at each
sending row, (3) and the bounded number of zero-cost split roots,

    S_j ≪ (T + S_{j−1}^(1/β))^u.

Here we used ∑ H_i≤(∑ y_i)^(1/β). The seed-tree bound of
FreeTree, keeping a step if necessary under I, gives

    a^γ ≤ T + S_d^(1/β).

Taking logs of max(2T,S_j) and iterating a geometric sum gives
(1), with the constant independent of d.

For (2) put c_i equal to the charged steps in i plus the weight
of removed outgoing transfers, adding one when W_i=1 at a split
root. Thus ∑ c_i≪T. For each retained edge from i to j set
r_e=w_e/y_j. Under I the local bound gives, at split roots,

    y_i ≤ C (c_i + ∑_{e from i retained} r_e y_j).

The seed bound is at most ∑ c_i plus the sum of r_e y_j
over retained edges from seed trees. Enlarge this to all retained
edges. To sum the recursion, give each split root j initial
coefficient ∑_{e into j} r_e. Substitute in topological order,
sending the current coefficient times C r_e along each outgoing
edge and paying C times the coefficient times c_j locally.
If the resulting coefficient before substitution is L_j, then

    L_j ≤ b_j^(1−β) (1 + C max_{i→j, i split} L_i),

with empty maximum zero. By induction this is bounded by the
largest path product ending at j with factors (1+C)b_i^(1−β).
Summing the local payments proves (2) after enlarging C.
This argument uses column sums even when a supplier has many
recipients.

## Verification

[Finite checks](check_selected_trees.py) verify the partition and
the tree product across the five examples, including two loops.
They also test the propagation of coefficients on 500 synthetic
acyclic graphs with possible parallel edges. [Transcript](selected_trees.log).
The [Lean checks](SplitRun.log) include the linear inequality for
exponent at least three. In its notation take x=h and increase the
error to absorb t≤H_i+1−h. These checks cover local calculations.
The whole argument has not been formalised.
