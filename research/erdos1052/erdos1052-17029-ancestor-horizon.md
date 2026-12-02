# A compulsory large ancestor of 155383

In the [fixed-167772161 branch](https://github.com/lefttosolve2/open-math-agents/pull/147041) with third repeated base \(w=17029\), the simple row on \(155383\) has an ancestor that is a simple prime at least **667242685301887**. If the largest simple prime on this path is exactly that bound, the repeated exponent at \(3967\) is divisible by the prime \(12356346024109\).

The [path and abundance calculation](erdos1052-six-candidate-capping-paths.md) forces 155383 to be simple and to occur. Its unique supplier is either a simple parent, the binary origin, or one of the repeated origins \(r=3967,z=167772161,w=17029\). Repeat this argument at each simple parent. The values strictly increase since a simple parent \(q\) of \(P\) satisfies \(q+1=tP\) with even \(t\ge2\). The set of prime divisors of \(n\) is finite. Thus the path ends at a simple prime supplied directly by one of the four origins.

Put \(L=667242685301887\). At every step with \(q\le L\), the multiplier satisfies \(t\le M=\lfloor (L+1)/155383\rfloor=4294180736\). Both \(P\) and \(q\) are simple primes greater than five, hence are 1 modulo 3 under these branch hypotheses. Thus \(t\equiv2\pmod6\). Its odd factors consist of repeated bases and the other immediate simple children of \(q\). Their simple product \(m\) is squarefree and satisfies \(2m\le M\). For \(m>1\), the [cofactor forest catalogue](erdos1052-cofactor-terminal-capacity.md#generating-cofactors-from-the-terminals) contains every such \(m\) at cofactor cap \(M\). In its prescribed-parent filter, no child prescribed to a smaller parent can be immediate at \(q\), since the prescribed parents used by the catalogue are below 155383. The replay includes \(m=1\) and allows every cofactor independent of compatibility with the branch through \(P\). This enlarges the candidate set and preserves exhaustiveness.

There are 89 nonempty forest products, giving 395 multipliers after combining them with powers of 2 and of the three repeated primes and enforcing the congruence. Starting at 155383 and testing \(tP-1\) through \(L\) gives 73 reachable primes including the start. PARI/GP certifies primality and tests the parent candidates. The [source phase restrictions](erdos1052-six-candidate-source-phases.md) and [bound on prime factors of the exponent at 3967](erdos1052-six-candidate-three-cuts.md) give the following necessary tests if an origin with base \(b\) supplies a reached prime \(P\). Write \(o=\operatorname{ord}_P(b)\). Since \(b^e\equiv-1\pmod P\), one needs \(v_2(o)=v_2(e)+1\) and \(o/2\mid e\).

| Origin | Required order test |
| --- | --- |
| 2 | \(v_2(o)=24\) |
| 3967 | \(v_2(o)=1\), with every odd prime divisor of \(o\) at least 67 |
| 167772161 | \(v_2(o)\ge8\) |
| 17029 | \(v_2(o)\ge18\) |

Only \(P=L, b=3967\) passes, with \(o=24712692048218\). This proves the claimed floor and the prime divisor of the exponent in the equality case. At equality the successor also splits as \(L+1=128\cdot155383\cdot33548287\), with \(33548287+1=2048\cdot16381\). Thus that case joins the paths through 155383 and 16381. The direct-source test at the boundary is necessary and its arithmetic feasibility remains open.

Run the [replay](erdos1052-17029-ancestor-horizon.py) with Python 3, SymPy and PARI/GP.

```sh
python3 research/erdos1052/erdos1052-17029-ancestor-horizon.py
```

## Competing supplier paths at 155383, 126943 and 131071

Write \(P=1108813087\). The branch requires both \(524287\) and \(544927\) as simple primes. It also requires the simple supplier edges \(544903\to68113\) and \(1048573\to524287\). If \(P\) occurs, then \(2031103\) is another compulsory simple prime, and \(4194271\to131071\) is compulsory too.

If \(P\) is absent, the first simple parent above 155383 is at least 5091590143. The only candidates through this floor are \(P\) and 5091590143. In the other alternative \(P+1=32\cdot223\cdot155383\). The paths above 223 and 155383 then merge at their unique common supplier. The multiplicative orders of \(2,r,z,w\) modulo \(P\) are respectively 554406543, 1108813086, 1108813086 and 38234934. The order tests in the table exclude all four direct sources, so \(P\) also has a simple parent. The first possible one is 567712300543. The same catalogue screen certifies both parent floors.

To bound the abundance above a simple top \(p\), enumerate all simple parents through \(H=10^{12}\). Use the same multiplier catalogue with cap \(\lfloor(H+1)/223\rfloor\), since 223 is the smallest top used here. Every parent considered exceeds the prescribed parents in the catalogue. For each admitted \(q\le H\), the contribution is at most \(A(q)U(q)\), where \(A(q)=1+1/q\) and \(U(q)\) bounds the rest of the path. For a first parent above \(H\), put \(Q=\max(H+1,2p-1,\text{known first-parent floor})\). The earlier [infinite path bound](erdos1052-six-candidate-capping-paths.md) gives contribution at most \((Q+1)/(Q-1)\). Define \(U(p)\) as the maximum of these upper bounds. It also allows the path to end at \(p\). This finite recursion covers the full range of heights and permits parents with other children.

Use the [previously certified mandatory groups](erdos1052-six-candidate-capping-paths.md), include the compulsory rows 31, 155383, 34057, 68113, 126943 and 131071, and split on the presence of 524287 and 544927. These last two complete the five eligible terminals between 30000 and two million. For each present terminal or group take its exact known abundance times the new path cap above its top. When \(P\) occurs, count its row and the single path above it once for the merged group. Else use separate path caps for 223 and 155383. Assign any further shared ancestors once in the actual forest. Allowing independent capped paths in the calculation gives an upper bound since paths can stop at an earlier row.

For every other eligible terminal \(p\) between two million and \(10^{10}\), allow the full contribution \(A(p)U(p)\). Remove the old \(2/(p+1)\) term for every enumerated terminal from the [infinite tail sum](erdos1052-six-candidate-layer-budget.md#terminal-paths-and-the-shared-abundance-budget). If \(s\) is the remainder, multiply by \(1/(1-s)\) for all remaining paths. The original source bounds require simple abundance strictly above \(2-2^{-798}\) and below 2. The table gives upper enclosures from the rational comparison, rounded up.

| \(P\) | Neither terminal | Only 544927 | Only 524287 | Both terminals |
| --- | ---: | ---: | ---: | ---: |
| Absent | 1.9999920750 | 1.9999957535 | 1.9999977980 | 2.0000014764 |
| Present | 1.9999907341 | 1.9999944125 | 1.9999964571 | 2.0000001355 |

Only the final column survives. In that column, exclude a candidate edge \(q\to p\) by recomputing \(U(p)\) with the first-parent floor raised from \(q\) to \(q+1\). Omitting either \(544903\to68113\) or \(1048573\to524287\) now makes the upper bound smaller than the threshold in both rows. In the second row, omitting \(4194271\to131071\) likewise contradicts the threshold. Removing the entire optional terminal factor \(A(2031103)U(2031103)\) also contradicts the threshold there. Both main alternatives still have an abundance interval meeting the required range when the compulsory rows are included. These intervals give necessary conditions for realising a forest.
