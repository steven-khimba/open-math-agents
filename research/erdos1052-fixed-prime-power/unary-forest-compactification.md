# Compactness for unary simple forests

Write (I(q^e)=(q^e+1)/q^e). An odd simple prime has exponent one. Direct an edge from a simple prime (q) to each odd simple prime dividing (q+1). Each simple prime has at most one incoming edge, and every edge strictly decreases the prime. Call a simple prime dirty if it supplies any repeated prime or has two or more simple children. A clean simple prime is either a Mersenne prime with no children or has one child (r) and (q=2^k r-1). Incoming capacity one ensures the child occurs exactly once in (q+1). Assume at most (D) dirty simple primes and (k≤4) on every clean non-leaf.

## Finite paths and limits

Upward along clean edges, the allowed mod 15 transitions between primes coprime to 15 are:

| Child | Parent residue and (k) |
| --- | --- |
| 1 | (1) at (k=1), (7) at (k=3) |
| 2 | (7) at (k=2), (1) at (k=4) |
| 4 | (7) at (k=1), (1) at (k=3) |
| 7 | (13) at (k=1) |
| 8 | (1) at (k=2), (7) at (k=4) |
| 11 | (13) at (k=2) |
| 13 | (13) at (k=3) |
| 14 | (13) at (k=4) |

An infinite path would eventually enter one of the two loops and use constant (k). Starting at a prime (u), such a run has (u_j=2^{kj}u-∑_{i=0}^{j-1}2^{ki}). If (2^k≠1 mod  u), then (u divides u_j) when (j=ord_u(2^k)). Otherwise take (j=u). The path is increasing, so that vertex is composite. Primes 3 and 5 can occur at most once each. Finite branching then gives only finitely many admissible clean paths starting from any fixed (u).

Take an infinite family with fixed finite repeated support and the stated bounds on (D,k). Pass to a subsequence where each simple occupancy bit converges and each repeat exponent stabilizes or tends to infinity. The edge relation and its capacity persist. Cover its simple vertices by chains, choosing one child at each branching vertex. The bottom of each chain is a Mersenne prime or a dirty vertex without a simple child. From a chain member (r), later members have (q_j−1≥2^j(r-1)). Chains with bottom at most (Y) are at most (D+O(log Y)), and each contributes (O(1/Y)) in logarithmic abundance above (Y). The chains beginning at larger Mersenne primes contribute (O(1/Y)) in total because their bottoms grow geometrically with their indices. The other chains contribute (O(D/Y)). Hence the simple logarithmic abundance tail is uniformly (O((D+log Y)/Y)). Along (a→∞), the limit abundance of the simple set together with the retained finite repeated components is exactly 2.

There are at most (D) persistent dirties. Delete those vertices and every ancestor of each. The deleted set is finite since paths are eventually clean and the mod 15 argument excludes infinite clean paths. The deleted contribution from the ancestry starting at (r) is at most ((r+1)/(r-1)). This follows by doubling (q_j-1) and the telescoping product
$$
  \prod_{j\ge0}\left(1+\frac{1}{1+2^j(r-1)}\right)=\frac{r+1}{r-1}.
$$
The remaining set is closed under odd factors of successors. Each component is a finite clean unary chain rooted at a Mersenne prime.

## A bounded-exponent result for sole repeated base 3

Suppose (3) is the sole repeated base and (D≤2). Then (v_3(n)) is bounded throughout this class. For otherwise take a subsequence with (v_3(n)→∞), and then (a→∞) by fixed-(a) finiteness. The compactness argument yields exact simple abundance 2, and 3 cannot be in the simple set.

After deleting all dirty ancestries, the closed forest has Mersenne roots at least 7. The chain rooted at 7 begins (7,13,103) if extended, and thereafter has (k=3). Its contribution after 103 has logarithm at most (1/(7·102)) by geometric growth. The maximal chain rooted at 31 is (31,61,487), since the alternatives 247 and 121 are composite and the next possible parent is (973=7·139). Root 127 has no parent because its only candidate is (253=11·23). With (m≥11) all other possible roots (2^m-1) have logarithmic contribution at most
$$
 \sum_{m\ge11}\frac{2}{2^m-2}\le\frac{2}{1023}.
$$
Thus the total closed abundance is bounded by the rational number
$$
 U=\frac{(8/7)(14/13)(104/103)(32/31)(62/61)(488/487)(128/127)}
          {1-1/714-2/1023}
   =\frac{2042407944192}{1545833557679} <1.321235,
$$
using (exp(x)≤(1-x)^{-1}).

A dirty prime either is 2 mod 3 or has two distinct simple children at least 5 and 7, in which case it is at least 69. If neither dirty is 5, the two smallest possible dirties are 11 and 17, with total cost at most ((6/5)(9/8)). If one is 5, its first parent, if any, is at least 19 (9 is composite), so its ancestry costs at most ((6/5)(20/18)=4/3). If the other dirty is at least 17, the product of ancestry costs is at most (3/2).

It remains to consider 5 and 11. If their ancestries overlap, the two initial parts are disjoint and the common part should be counted once. In fact overlap is impossible when there are only these two dirty vertices. A first common ancestor would otherwise be a third dirty vertex with two simple children, or one of 5 and 11 would be an ancestor of the other. The latter is impossible because the first parent of 5 is at least 19 and every parent is larger than its child.

The two disjoint ancestries of 5 and 11 are clean beyond their initial vertex. A clean first parent of 5 is 19 or 79. In the 79 branch the tail bound gives ((6/5)(80/78)=16/13). In the 19 branch the next member is 37 or 151. Choosing 151 costs at most ((6/5)(20/19)(152/150)=32/25). Choosing 37 leads only to 73 and stops since (8·73-1=583=11·53). The entire path costs ((6/5)(20/19)(38/37)(74/73)=96/73), the largest of the bounds. The ancestry of 11 costs at most ((12/11)(44/42)=8/7) because its first parent, if any, is at least 43 (21 is composite). Both rational bounds (3U/2) and (U(96/73)(8/7)) are strictly less than 2. This contradicts exact abundance in every case.

## The set of possible targets has small Hausdorff dimension

Consider logarithmic abundances of closed clean forests, including infinite forests. A Mersenne root is (r=2^m-1) where (m) is prime. For odd (m), its mod 15 residue is 1 or 7, so its upward path has at most two variable stages, the initial (k=1) run at residue 1 and the terminal (k=3) run at residue 13.

Fix (K=16), and for each (1≤n≤K) choose a prime divisor (ℓ_n) of (2^{2^n}+1). Then (ord_{ℓ_n}(2)=2^{n+1}). If (v_2(m-1)=n), then (r-1=2(2^{m-1}-1)≡-4 mod ℓ_n), and the (k=1) run becomes divisible by (ℓ_n) at index (2^{n+1}-2). For all roots above the finitely many (ℓ_n), the initial run is uniformly bounded in length unless (m≡1 mod 2^{K+1}). The exceptional prime indices have density (2^{-K}) among primes.

For other indices the terminal run can start after fewer than (2^{K+1}) initial steps, so there are at most (2^{K+1}+1) possible affine prefixes taking a Mersenne root into terminal residue 13. Fix (ℓ=1000000000547). Both (ℓ) and ((ℓ-1)/2=500000000273) are prime, as checked by trial division. Since (ℓ≡3 mod 8), the element 2 is a quadratic nonresidue and has full order (ℓ-1); 8 has full order too because (3) is coprime to (ℓ-1). Under (u↦8u-1), the quantity (7u-1) is multiplied by 8. Therefore the run from (u) hits a multiple of (ℓ) within (ℓ-1) steps unless (7u≡1 mod ℓ). Each fixed affine prefix, whose multiplier is a power of two, turns the latter condition into at most one class of (m mod ℓ-1). For all roots above (ℓ), an unbounded terminal run therefore occurs for at most a fraction ((2^{K+1}+1)/500000000272) of prime indices outside the first exceptional set.

At resolution (Y=2^T), discard primes above (Y); the error in logarithmic abundance is uniformly (O(T2^{-T})). Each Mersenne index (m≤T+O(1)) with two free run lengths gives (O(T^2)) truncated path choices. An index with one free run length gives (O(T)), and all others have (O(1)) choices with constants independent of (T). The finitely many small roots have finitely many path choices without truncation. By the prime number theorem for fixed arithmetic progressions, the possible truncated products have cardinality at most (exp((c+o(1))T)), where
$$
 c=2^{1-K}+\frac{2^{K+1}+1}{500000000272}.
$$
Consequently the Hausdorff dimension of this set of logarithmic abundances is at most (c/log2<0.000045). Multiplying abundance by a rational factor from finitely many deleted vertices or retained repeat components corresponds to translating logarithmic abundance by one of countably many constants and gives the same dimension bound. This dimension bound does not determine membership of a specified rational target.
