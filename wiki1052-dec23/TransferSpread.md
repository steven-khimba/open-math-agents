# A global alternative without bounding the size of n

All logs are binary. Let n be unitary perfect, a=v₂(n), and X_p=p^v_p(n). Each odd prime q receives the prime powers q^v_q(X_p+1) from suppliers p including 2, ignoring zero valuations. Their product is X_q. At each q select **one** supplier, of payment M_q. Define

    F = Σ_{q odd} log(X_q/M_q).

Taking a largest payment minimises F. The results hold for every selection. F counts only copies from *other* suppliers, even when the selected payment contains many copies. There is no assumption on n/8^a or the odd part of a, and no abc input.

Keep the selected arrows. From 2 they lead into disjoint trees, one per selected child of 2. Write r for the number of these trees. At each odd vertex v put t_v=v₂(X_v+1). For each tree delete one largest t_v from its list. Write D for the sum of all the remaining entries in these trees.

**Conclusion.** With absolute constants,

    a ≤ F + O(√(a r (r+D+F))),                                   (1)
    r ≪ F + √(a/log a)                                           (2)

for a≥2. In particular if F=o(√a) then r≥1 eventually and

    D ≫ a/r.

If F=O(√(a/log a)) then D≫√(a log a). This extends the [largest-child deletion estimate](AggregateSpacing.md) to arbitrary depths, discarding the largest contribution anywhere in each tree. It works even if the entire number is exceptionally large. A component not reached from 2 cannot absorb more than F+1 bits in total over all such components.

## A stronger statement for arbitrary subtree patterns

Let B_v be the sum of t over the subtree at v including v. Independently on each tree i choose any real x_i≥0 and nonnegative integers h_v. Let A range over antichains of that tree, meaning sets of vertices with no ancestor relations. Define

    C_i=max(1, max_A Σ_{v∈A} h_v),
    Q_i=max_A Σ_{v∈A} |B_v−h_v x_i|,
    C=Σ C_i,     Q=Σ Q_i.

Write P_i for the selected payment from 2 to its child at this root, and d_i=ord_{P_i}(2)/2, so d_i divides a. Then

    Σ_i (log P_i)/√d_i ≪ √(C(C+Q+F)),                           (3)
    a ≤ F + O(√(a C(C+Q+F))).                                    (4)

Thus C+Q+F≫√a. This involves maxima across incomparable vertices, not a sum of errors along every path. For example, take h_v=1 everywhere. Then C is the total number of leaves. If F=O(√(a/log a)), the bound below on leaves and (4) force Q≫√(a log a), for any one centre per tree.

## Conservation with cycles

A vertex reachable from 2 has a unique selected incoming edge, so no selected cycle is reachable from 2. For the set of all unreachable odd vertices every selected input comes from inside. Its entire external input therefore has log at most F. Multiplying the abundance factors (X_v+1)/X_v on that set and cancelling internal odd payments gives the product of its binary outputs and external odd outputs divided by its external input. The abundance is less than two since the factor at 2 was omitted. This proves the F+1 assertion.

Let W_i,V_i be the products of the nonselected inputs and outputs on the i-th tree, respectively, with outputs here restricted to odd targets. Every selected odd output of a tree vertex enters its own tree. Thus Σ log W_i≤F and Σ log V_i≤F, even if a nonselected arrow is internal. It is counted at most once on each side. All omitted payments from 2 are among the nonselected inputs globally. Hence

    Σ log P_i ≥ log(2^a+1)−F > a−F.                             (5)

Each leaf either has odd output at least three, charged to V_i, or X_v+1 is a power of two. In the latter case X_v is a Mersenne prime. An even exponent would give X_v+1≡2 mod 8 and an odd exponent greater than one gives a nontrivial odd quotient on division by v+1. Therefore these leaf indices are distinct primes with sum at most a+1. The elementary prime counting bound, splitting at √(a log a), gives O(√(a/log a)) such leaves. This proves (2) also for the total number of leaves.

## Counting antichains without a depth factor

Suppress i. Write l for the number of leaves and N for the number of antichains including the empty one. We claim

    log N ≤ 6l+C_i+Q_i,       l≤C_i+Q_i.                          (6)

The second inequality follows by taking all leaves, since each B_v≥1 and either h_v≥1 or its error is at least one. Split the tree into chains by following unary edges until a branching vertex or a leaf, then restarting at each child. There are at most 2l−1 chains, one per terminal branching vertex or leaf.

In a fixed order of the chains send one bit for whether the chain contains a selected vertex. If it does, encode h_v in unary with a terminator, then the sign and unary magnitude with terminator of floor(B_v−h_v x_i). These integers identify B_v uniquely and B_v strictly decreases on a chain. The code is prefix-free, and the total length is at most 2l+3l+C_i+Q_i+l, proving (6).

## Local approximation and summation

Use [TreeObstruction](TreeObstruction.md) with a replaced by d=d_i. This substitution only uses P=P_i dividing 2^d+1 in the polynomial argument. All actual payments, including the input P and the binary costs, remain unchanged. The divisibility holds since 2^a≡−1 modulo P and the subgroup generated by 2 has a unique element of order two.

We use a small refinement. In the notation of that argument, 2E<a suffices in place of (l+1)M<a. Indeed the only use is positivity of the polynomial exponents. The error at v has magnitude at most E, and the sum of the errors at its children has magnitude at most E since they are an antichain. Thus the integer exponent n_v satisfies a n_v≥−2E>−a. All later bounds already use E.

Put

    J=4+log(N W_i V_i)+Q_i+log C_i,     S=√(d C_i J).

We show log P≤32 S. If 16S≥d this follows from log P≤d+1. Otherwise put u=S/d and L=floor(C_i/u). As in [AggregateSpacing](AggregateSpacing.md), there are 1≤Δ≤L and z≥0 integral with |Δ x_i−d z|≤d/L. Take m_v=h_v z. For b_v=Δ B_v−d m_v the maximum absolute sum E over antichains satisfies

    E≤Δ Q_i+C_i d/L≤3S.

Here C_i/(2u)≤L≤C_i/u and LJ≤S. Moreover

    Δ(2+log W_i+log Δ) ≤ S(1+log(1/u)) < d/2

since J≥4 and u<1/16. Thus 2E<d and the second alternative of TreeObstruction is impossible. The first gives

    log P ≤ (1+log(N W_i V_i))Δ + 2E + log Δ ≤ 8S.

By (6) and conservation, Σ J ≪ C+Q+F. Divide the local bound by √d and sum by Cauchy–Schwarz to obtain (3). Equations (5) and d_i≤a give (4).

Finally on each tree choose a vertex attaining the largest t, put x_i equal to that t, and put h_v=1 on the path from the root to that vertex inclusive and zero elsewhere. Every antichain meets the path at most once. Its subtrees are disjoint, and the errors count exactly their binary contributions except for the deleted term. Hence C_i=1 and Q≤D, proving (1). When F=o(√a), (2) gives r(r+F)=o(a), yielding the stated lower bound for D.

## Scope of verification

[Lean](TransferSpread.lean) checks scalar positivity, approximation and separation inequalities ([axioms](TransferSpread.log)). [Finite controls](check_transfer_spread.py) enumerate all nine parent selections on the five known examples, including two with unreachable vertices, and test the encoding and deletion inequalities on real and synthetic trees ([output](transfer_spread.log)). The general forest argument and inherited resultant proof are written proofs. Neither large F nor large dispersion has been ruled out.
