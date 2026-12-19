# A physical component with determinant one

**Paper theorem.** In the odd physical graph of a unitary perfect n, a strongly connected component with diagonal block determinant one is either a simple singleton or exactly the closed pair 9,5. Consequently, writing Δ for the full odd determinant, there are at most ⌊log₂ Δ⌋ components containing repeated powers apart from that one pair. This bounds the number of such components, not their sizes.

## One entry and a deepest repeated vertex

Use the [tree expansion](Trees.md) on the component, replacing every incoming edge from outside by an edge from a new root, retaining multiplicities. Every vertex is reachable from this root. An edge selection with one parent at every component vertex and no cycle is counted once. All root edges can individually occur, and even two parallel edges are different choices. Thus determinant one requires a unique root edge. In the unique tree every other unused edge goes from a descendant back to a strict ancestor, since otherwise replacing the target's parent would give another tree.

A singleton has no loop, so its determinant is its exponent. In a nonsingleton component there is a repeated vertex: simple suppliers decrease strictly along odd edges. Choose a repeated vertex q of greatest tree depth, with full power q^e. It receives one tree edge and e−1 copies from descendants. Those descendants are simple. Retain q and precisely the paths down the tree to the suppliers of these returns. Any omitted factor at a retained vertex is absorbed in its even coefficient B_v, including payments to other ancestors. With h_v copies of q returned there, the exact row equations are

    x_v + 1 = B_v q^h_v ∏ x_child,       ∑ h_v=e−1.

Here x_root=q^e, h_root=0. Every retained leaf returns at least one copy. Every simple retained value is at least 2q−1, by descent towards such a return, and so is the root. Put s equal to the vertex count and U=∏ B_v. Cancellation gives

    A=∏(1+1/x_v)=U/q < 2,   0 < U−q = U(1−1/A) ≤ U s/(2q) < s.   (1)

## Branches and nested returns

Use the [return polynomial](../research/erdos1052/erdos1052-self-transfer-polynomial.md) evaluated at zero. Put z_v=B_v·0^h_v ∏ z_child−1 with 0^0=1, and U_v the coefficient product in the subtree. Then z_root is odd and a multiple of q by evaluating the same recursion at q. In particular |z_root|≥q. Every |z_v|≤U_v−1 by induction.

For a child with deficit U_child−|z_child|≥1+D, passing to its parent with coefficient times all sibling products equal to b≥2 gives deficit at least b(1+D)−1≥1+bD. Therefore the quantity (U_v−|z_v|−1)/U_v does not decrease on moving up.

* If a returning vertex has a child, |z_v|=1 and U_v≥4. The root deficit is then at least 1+U/2≥s, impossible by (1).
* If a nonreturning vertex branches, let u≤v be the subtree products of two children and b≥2 the remaining multiplier, so U_node=buv. Its absolute constant is at most b(u−1)(v−1)+1. Thus the deficit is at least 1+bv since b(u−1)≥2. The root deficit is at least 1+U/u≥1+√(2U)>s, since U≥2^s and 2^(s+1)>(s−1)^2 for positive integers s. This too contradicts (1).

Hence there is a single chain with all e−1 returns at the last vertex.

## Rigidity of the chain

Let P_i be the successive products of the coefficients, P₀=1, P_s=U. Substitution gives

    q^e + T = U q^(e−1),       T = ∑_{i=0}^{s−1} P_i ≤ 2P_{s−1}−1 ≤ U−1.

Write U=q+b with b≥1. Then b q^(e−1) ≤ q+b−1. This forces e=2 and b=1, with equality in both estimates for T. All coefficients are two. No unretained odd payment exists at any vertex of the chain, so it is closed. Strong connectivity makes it the entire component.

Now q=2^s−1 is prime, so s is prime. The s−1 simple chain members are

    1+2^i(q−1),     1≤i≤s−1,

in reverse order. For s≥11, powers of 2 run through every nonzero residue modulo 11 in the first ten positions. Since every member is larger than 11, primality forces 11 | q−1. Hence 10 | s−1. Put t=2^((s−1)/5). At i=s−2 the member is

    2^(2s−2)−2^(s−1)+1 = t^10−t^5+1.

It is divisible by t²−t+1 since t³≡−1 and t^6≡1 modulo that divisor. The divisor is proper, a contradiction. For s=3,5,7 the chains contain respectively 25,121,253. Only s=2 remains, giving q=3 and child 5. This pair occurs in 90.

Finally the odd matrix is block triangular in component order. All block determinants count positive numbers of trees, so every component containing a repeated prime other than the identified pair contributes a factor at least two.

## Checks and limitations

[Branch.lean](Branch.lean) checks the two numerical deficit inequalities ([axioms](Branch.log)). [Replay](component_check.py) checks the component statement on the five examples, the small exceptions, the order calculation and the polynomial division. The general graph argument, choice of retained tree and chain classification are on paper. This does not preclude a large component of determinant greater than one or a growing number of components with growing determinant.

## Classification when Δ=1

Combining the paper theorem with the two earlier arithmetic certificates gives exactly **6, 60, 90, 87360** when Δ=1.

* With a repeated odd base, the only possible repeated core is 3². The [small sole core argument](../research/erdos1052/erdos1052-terminal-prime-bounds.md#classification-for-134-small-sole-repeated-cores) and [fresh replay](sole_replay.log) leave only 90.
* Otherwise the odd rows are a pure forest. The [pure gap](../research/erdos1052/erdos1052-terminal-prime-bounds.md#a-strict-abundance-gap-for-pure-forests) and [fresh replay](pure_replay.log) force 2−2/(2^a+1)<2−1/20000000000, so a≤35. Every odd vertex is reached from 2 by following suppliers in reverse, since simple predecessors increase. [Exact seed closure](seed_check.py) therefore suffices. Its [output](seed_check.log) gives 6,60,87360.
* The [component checks](component_check.log) verify the determinant in each case and give Δ=3 for the fifth known example.

This uses the determinant of the physical matrix T from [Pool](Pool.md) before any scaling or cancellation. It is not a classification by the reduced coordinate denominator.

## A bounded determinant in an infinite family

Suppose Δ≤D and a tends to infinity. By [Level](Level.md) we may extract a diagonal limit with no divergent exponent at any fixed odd prime. There is also a uniform bound on the number of vertices reachable from any fixed base p. Indeed T⁻¹ is nonnegative, and its p,j entry is positive precisely at vertices reachable from p (including p). To see this solve T x = e_j with the unit vector on the right. Then x_j>0 and positivity propagates backwards. On the complement of the ancestors of j the system is homogeneous and its principal matrix invertible by the positive log-prime test. Each positive entry is at least 1/Δ by the adjugate formula. Since z=T⁻¹c with c≥1, the reachable count is ≤D z_p. The threshold inequality in Level gives w_p≤log(4/3)/log(3/2) by maximising w in its row equation (or taking the top threshold in (1)). Thus z_p=O(log p).

For a fixed surviving p, successive finite neighbourhoods consequently stabilise to a finite forward closure. At each step the full power is fixed, hence all successor primes are fixed, and each of their exponents stabilises. The count bound stops this induction at bounded depth. Each limiting component containing a repeated prime is therefore finite and is an actual component in all sufficiently late solutions. There can be at most 1+⌊log₂ D⌋ such components, since otherwise a finite selection of their closures violates the component theorem. In particular only finitely many fixed repeated powers survive.

The infinite limiting odd product still equals 2. Thus infinitely many simple primes must survive. Outside the fixed repeated closures only finitely many simple rows can send a direct payment into them, by finite incoming capacity. All other simple rows have only simple odd successors. This leaves an infinite forest that may feed the finitely many exceptional rows and may also have separate pure components. It does not show that the forest cannot achieve the required limiting abundance, or exclude moving repeated components outside the fixed limit.
