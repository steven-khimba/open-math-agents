# Unpaired chains and forks at determinant three

**Computer-assisted paper result.** Subject to the [prime-transfer dependencies](PrimeTransfer.md), the unpaired single-entry chains and forks in [Shapes](Shapes.md) have no solution. This is a finite search with a coverage argument. Its code is not a Lean proof.

Use just the least-base bound and weighted cancellation in [WeightedThree](WeightedThree.md). We have 83≤p<2^38, p²<q<p³, q≥524289. In the chain the terminal power is at least p⁴. In the fork p<y<p² and y²>pq. The stem bases are at least q. Number the groups from the entry towards p as in the weighted identity, giving p weight n and the other fork leaf weight n−1. The smallest possible p is at least 83 because p³>524288 and p is prime. All lengths n≥11 are impossible since (n−1)(n−2)/2 ≤ W−(n−1) < log₂ p < 38 in the notation of WeightedThree. We test every chain of length 2 through 10 and every fork of length 3 through 10. Thus neither the sharper endpoint argument nor the [reciprocal series](ReturnSeries.md) is needed here. Write A_i and c_i for full group abundance and cost. We use

    ∏ A_i = 2^(∑ c_i)/q,       ∏ A_i^i = 2^(∑ i c_i)/p³.

## The common cutoff

[weighted_prefix.py](weighted_prefix.py) exposes all simple rows, including binary ones, through 2p−2. With visible abundance A and b unsupplied roots take

    H=floor((2b+42)/(1−A/2))+1.

If 2p−2>H and no further simple row is at most H, unseen simple paths paying visible roots and new Mersenne terminals cost at most (2b+8)/H in log abundance by [Anchor](Anchor.md). For paths paying terminal bases allow 2H₁₄₉/(p−1)<24/H, by the harmonic estimate in [WeightedThree](WeightedThree.md). The stem, paths paying it, the two terminal powers and the binary seed cost at most 150/(p²−1)+2/p²<4/H since p≥81. This contradicts the deficit. Thus at every prefix test for completion in the range ceil((seen+2)/2)≤p≤floor((H+2)/2) and enumerate each possible next row through H. Extra rows past the actual cutoff merely enlarge the search.

Each whole visible subtree belongs to its root's group. Let P_i be the product of roots assigned to i and omit the binary roots. Put w=∏P_i^i, D=∏P_i, and let m and l be the weighted and ordinary costs still unseen in the repeated groups. By cancellation the residual weighted and ordinary abundances are

    T = 2^m w / p³,       U = 2^l D / q.

Each group still contains its repeated row. Hence m≥n(n+1)/2 and m−l≥n(n−1)/2. Since T/U≤U^(n−1)<(2/A)^(n−1) and q>p²,

    2^(n(n−1)/2) w/D < p(2/A)^(n−1).

[weighted_tags.py](weighted_tags.py) uses this restriction while assigning roots. Binary or index-one roots do not increase w/D, while an index-i root r multiplies it by r^(i−1). [weighted_joint.py](weighted_joint.py) then tries dyadic multiples t=2^m w with p³<t<p³(2/A)^n, verifying integer cube roots. It also checks the weaker ratio bound using exponent n.

For a fixed t one need only scan down from min(hi,floor(cuberoot(t))). The remaining rows each have power at least 2p−1, so 2p(1−p³/t)≤m by summing their deficits with weights. As p decreases the left side increases while p³≥t/4. Thereafter it exceeds 3p/2≥124.5, whereas m≤124 by t<2^(114+n). Thus failure allows an immediate stop. The other stopping inequality t A^n<2^n p³ is monotone.

## Joint search

[joint_cut.py](joint_cut.py) maintains T=a/b, remaining weighted cost r and the roots and payments in each group. With g groups still under consideration, each retains its repeated row, so r≥g(g+1)/2. The least remaining full power is at most

    J=floor(r a/(a−b))+1,

by the weighted deficit. Before the next unknown base, only simple rows occur. Enumerate them in increasing order through J and below the upper bound on that base. A simple successor uses a power of two, a subset of its own available roots and any permitted copies of smaller repeated bases. A row of weight i and cost d reduces r by id and multiplies T by (row/(row+1))^i. Unknown self-returns are bounded by the bit length of the horizon. At every prefix try the cut just before the unknown base if J reaches its lower bound.

* In a chain the next base is q. The last stem group can pay p three times and the terminal can pay itself. Since p⁴>q both repeated powers and every other stem power remain unseen.
* In a fork first stop before y. The last stem group and y can each pay p once, and p can pay itself. No repeated power has yet been seen. If the remaining p-group cost is c, it has h visible self-returns and root product P, put u=p^(2+h)/(2^c P). Its remaining abundance is V=y/u. Hence 0<y−u≤c by the deficit estimate at y. Try all such primes in range, enforcing T/V^n>1 and the corresponding deficit bound on the other groups.

For the fork, [finish](unpaired_two.py) searches the p group independently from this cut. It keeps its exact required abundance, cost, root set and self-return count. At each step the same deficit horizon allows a simple row or any repeated power p^e with e≥2 plus the self-returns already made. Once chosen it allows precisely e−2 self-returns overall. It permits one outgoing y, ignoring any unverified direct payment at the repeated row and collisions with other groups. Thus failure is conclusive. After success remove this group's abundance and weight, then continue the other groups up to q. Their powers are greater than q since y²>pq. The last stem can pay y once, y can pay itself, and the previous budgets for p remain in effect.

## Recovering the entry

At the cut before q take g remaining groups, root product D across them, and h and k visible copies paid to p and y by these groups. With ordinary remaining cost l, the residual ordinary abundance is u/q, where

    chain     u=2^l D / p^h,
    fork      u=2^l D p² / (p^h y^(1+k)).

The fork formula reflects the two payments to p and one incoming y from the removed p group. The code checks the corresponding weighted identity exactly at each cut. Try g≤l≤r−g(g−1)/2. As all remaining powers exceed q, 1−q/u≤l/q. Hence u−q≤l+l²/(q−l). More precisely the right side is below l+1 since l≤124 and q≥524289. Try all integers from floor(u)−l through floor(u) subject to the base inequalities and u/q≤T≤(u/q)^g.

The [two-group run](joint_two.log), [longer runs](joint_cut.log) and [extended runs](joint_extended.log) leave ten distinct entry candidates. [joint_binary.py](joint_binary.py) uses the binary gap calculation in [Chain](Chain.md) with one available q, initial abundance 2^C/q and C=bit_length(q). None has a [binary completion](joint_binary.log). The separate [two-group calculation](unpaired_two.log) instead recovers q from the terminal group as in [TwoEntries](TwoEntries.md) with denominator p³ and three payments from q to p. It is a cross-check only.

## Replay

Run with Python and SymPy from this directory, assertions enabled.

```sh
python3 -B weighted3.py
python3 -B joint_cut.py 2c > joint_two.log
python3 -B joint_cut.py 3c 4c 3f 4f 5f > joint_cut.log
python3 -B joint_cut.py 5c 6c 7c 8c 9c 10c 6f 7f 8f 9f 10f > joint_extended.log
python3 -B joint_binary.py
python3 -B unpaired_two.py
```

Combining this result with [PairedThree](PairedThree.md), [TwoEntries](TwoEntries.md) and [Cube](Cube.md) leaves only Wall's number at physical determinant three. No bound on the physical determinant in general follows here.

[Replay checker](joint_replay.py) compares the unpaired runs against the saved outputs byte for byte. [Controls](joint_controls.py) also compare assignment pruning against 40 direct enumerations and check multiplicity examples and paired log totals.

### Independent two-group cross-check

In [unpaired_two.py](unpaired_two.py) the variables x,y stand for p,q. The terminal and entry abundances are X=2^c y/x³ and Y=2^d x³/y², so X²Y=2^(2c+d)/x³. The same prefix proof applies. This run uses the wider first interval of [TwoEntries](TwoEntries.md) since 2b+42<lo is checked at each prefix and lo≥81. Before y, only simple rows can occur since x^4>y. If the remaining terminal cost is i and its remaining abundance is U=y/u, then 0<y−u≤i as for the smaller fork leaf. At the initial cutoff u=x³/(P·2^i) for visible terminal roots of product P. The code updates u by multiplying by the abundances of additional terminal simple rows for a fixed choice of initial cost. That initial cost is at most bit_length(x), since y>x² and X<2. The other group may pay up to three copies of x in one or several simple rows. The completion searches require e−3 and e−2 self-returns respectively. The controls include 17+1=2·3² and 53+1=2·3³. Of the 13 candidates tested, none passes terminal completion.
