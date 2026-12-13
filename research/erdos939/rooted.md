# A fourth-power residue obstruction for both parities at 2

Let E be the even term in a positive primitive 4-full solution and e=v₂(E)≥4. Write O for the odd primes of odd valuation in abc, H for the odd primes of valuation 2 modulo 4. Every other odd prime is unrestricted at valuations divisible by four.

**Theorem.** No solution has all of the following properties.

1. O is the disjoint union of a prime a₀≡3 modulo 8, a set P of primes 1 modulo 8 and an even-sized set R of primes 3 modulo 8.
2. On {a₀}∪P draw an edge for a quadratic nonresidue between distinct primes. This is a tree. Every member of R is a square at all p in P. No conditions are placed on mutual characters between primes 3 modulo 8.
3. For each q in H congruent to 1 modulo 4, the number 2ᵉ∏_{u∈O}u is a nonsquare modulo q.
4. The binary matrices below have the indicated ranks.

For p in P, write bₚ(q)=0 or 1 for a square or nonsquare modulo p. For q square modulo p write fₚ(q)=0 or 1 for a fourth power or a square that is not a fourth power. On squares the latter bit is additive under multiplication. Both −1 and 2 are squares at p and −1 is a fourth power.

Use rows p in P. Form columns F for q in R with entries fₚ(q), columns B for q in H with entries bₚ(q), and a single column u with entries fₚ(2). Require

    rank [F B] = |R| + |H|.

For odd e also require

    rank [F B u] = |R| + rank [B u].

In particular the extra column may belong to the span of B. For even e it plays no role. A matrix with no columns has rank zero.

## Three uses of the same tree

Root the tree at a₀. Quadratic reciprocity makes every edge symmetric since at least one endpoint is 1 modulo 4. Whenever a collection of edges has even degree at each p in P, it is empty. Otherwise a nonempty forest would have at least two leaves, at most one of them the root.

**Placement in the original equation.** Colour the vertices by the terms in which they occur. At p in P, the two other terms agree up to sign modulo p. Their product is square there. All bases outside the tree contribute squares, including 2, so the edges crossing colours have even degree at each p. The tree lies entirely in one term T.

Take the ratio of the two remaining terms. At each p in P it is ±1, hence a fourth power. Their individual bases either are squares there or have even exponent. The vector of fourth-power bits therefore gives

    F x + B y + δ u = 0,

where x and y indicate the members of R and H outside T, and δ=1 precisely if e is odd and T is odd. Signs in the ratio do not affect these binary coefficients. The rank hypotheses first give x=0. Thus the whole of O is in T.

If T were odd, its residue modulo 8 would be 3 since exactly 1+|R| of its odd-valuation primes are 3 modulo 8. The other odd term would be 1 modulo 8. These residues are neither equal nor opposite, contrary to 16 dividing E. Hence T=E, δ=0 and the independence of B forces y=0. Both odd terms are fourth powers.

**Placement in the sum of two squares.** The odd terms are 1 modulo 16, so E=x⁴−y⁴ with coprime odd x>y. Let m,n be the odd and even members of the half-sum and half-difference. Then

    E=8mnW,    W=m²+n²,    n=2ᵏh,    k=e−3,    h odd.

The odd factors m,h,W are pairwise coprime. Every prime of W is 1 modulo 4. Separate the vertices in W from the others. At p in P outside W, W is square modulo p. At p in P inside W, put i=m/n modulo p. Then i²=−1, so 2i=(1+i)² and 2mn is square. Because 2 and all members of R are squares at p, the crossing degree is even in either case. The tree cut is empty and the root cannot divide W. Therefore no prime of O occurs in W.

If q in H divides W it is 1 modulo 4. The same identity makes 2mn square modulo q. The square class of 2mn is 2ᵉ∏_{u∈O}u since W is square and E=8mnW. This contradicts condition 3. Thus W=z⁴. This argument works even for k=1 and k=2.

**Placement in the Pythagorean parameters.** Write

    m=r²−s²,    n=2rs,    z²=r²+s²

with coprime r>s of opposite parity. Every odd prime p of m has 2 square modulo p, since z²≡2s². In particular neither the root nor any member of R divides m. Cut the tree between m and h. At p in P dividing m the relation n≡±2s² makes h square there. At p in P dividing h one of r,s vanishes modulo p, making m square up to sign and hence square. The cut is empty. Since the root is outside m, no member of O divides m. Thus m=v² and z⁴−v⁴=n²>0 contradicts [Fermat's descent, Theorem A.1](https://kconrad.math.uconn.edu/ross2007/descent.pdf#page=9).

## Infinite families with unrestricted e

Fix any even size of R and any size of H. Choose the root 3. Take |R|+|H|+1 primes in P starting with 17. To realise any specified rooted tree on these labelled vertices, prescribe each successive p≡1 modulo 8 and choose its nonzero residue at 3 and each preceding prime according to the required edges. Reciprocity, the Chinese remainder theorem and Dirichlet's theorem allow the choices. In particular 3 is a nonsquare at 17, so label a child of the root by 17.

Choose the primes of R congruent to 3 modulo 8 and those of H congruent to 3 modulo 4. At 17 prescribe zero entries in F and B. On the other rows prescribe the identity matrix for [F B]. For F use squares of the specified fourth-power status, and for B choose the specified quadratic character. Again the prime choices exist by the Chinese remainder theorem and Dirichlet's theorem. Since 2 is not a fourth power at 17, u is independent of these columns. Condition 3 is vacuous. The same configuration is excluded at every e≥4, for all odd valuations on O and all valuations 2 modulo 4 on H.

## Replays

Run python3 rooted.py and python3 rooted_controls.py. The latter uses direct residue sets to enumerate term assignments and both cuts without computing ranks or using a tree traversal. In these checks a placement is discarded only on a necessary condition, and all signs and odd valuation residues are allowed. The controls are finite consistency tests of the proof.

| a₀ | P | R | H | Exclusion |
|---|---|---|---|---|
| 3 | 17,89,257,1481 | 1123,1699 | 1913 | both parities |
| 3 | 17,73,409,937 | 1259,4523 | 463 | both parities |
| 3 | 17,89,257 | 307,523 | 11 | both parities |
| 3 | 17,89 | 179,307 | empty | even e |

The second example uses a path. In the third, u equals the column for 11. The fourth demonstrates the advantage of dropping u for even e. The rank test for odd e is inconclusive there. These results are on paper and do not handle all supports.
