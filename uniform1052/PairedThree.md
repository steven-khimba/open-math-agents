# Single-entry chains and forks with a separate pair at determinant three

Use the graph classification in [Shapes](Shapes.md). Write q for the entry base, h=1 if the nonunit component pays the extra 3 into the pair 9,5 and h=0 if the binary group does. As in [Chain](Chain.md), take the groups of all repeated bases in the nonunit component, including their simple descendants up to the next repeated payments. With total dyadic cost C their abundance is

    B = 2^C 3^h / q,      1 < B < 3/2.

The upper bound follows from the factor 4/3 for the pair and the separate seed. Thus C is the bit length of floor(q/3^h). There are at least two groups and q≥7.

## Suffix bounds

Every later stem base exceeds q. Indeed a suffix beginning there receives just that base once and pays at least one earlier base, since the component is strongly connected. Its abundance is less than 3/2 and the dyadic multiplier is at least two. Induct along the stem.

Write p for the final base in a chain, or the smaller leaf of a fork with larger leaf y. In a chain, p receives three external copies from the stem and pays back to the stem. In a fork, the leaves as a set receive py and pay back to the stem. Individually each receives two external copies and pays the other leaf once. Consequently

    chain      p³ > 4q/3,
    fork       py > 4q/3,    p² > 4y/3,    y² > 4pq/3.

For the last inequality, either y pays a stem base, or p does and then p² > 4yq/3, which also suffices. Thus p³ > 4q/3 in both shapes. The cost c of the p group satisfies 2^c < 3p³/(2q), using the outgoing factor ≥q in the chain or ≥y in the fork. The least nonunit base is min(p,q), below 2^49 by [Anchor](Anchor.md). Hence q<2^147 and C≤147.

## Large entries

Put Q=524288 and suppose q≥Q. Delete the nonunit repeated rows and every simple ancestor leading to one of them. The retained odd product is below 2(1−1/64) by the 83-state forest check in [pair_chain.py](pair_chain.py). This allows up to one remaining payment to 3. We bound the log abundance of the deleted product including the binary row.

* Stem powers and simple rows in the nonunit groups leading to stem payments cost at most 147/(Q−1) in total. Each has full power at least q. The binary group can have only one simple path paying q, costing at most 1/(q−1), and its seed costs at most 1/(q−1). We round these contributions together up to 150/(Q−1).
* The terminal powers cost at most 1/p² and, for a fork, 1/y². For each terminal base b a simple row paying it is 2mb−1. Its chain of simple ancestors including itself costs at most 1/(mb−1), since subtracting one from each successive prime at least doubles the preceding adjusted value. Overlaps can be counted repeatedly. There are at most 149 starts for a base, since there are at most C−1 simple rows in its own group and at most three external copies. Thus their combined cost is at most H₁₄₉/(b−1), where H is the harmonic sum.
* For p≥1000 these estimates already total less than 1/64. For smaller p there are at most c+2 starts paying p. Use the bit length of floor(3p³/(2Q)) as an upper bound on c. Take the first that many plus two positive m with 2mp−1 prime. This maximises the sum of the decreasing bounds, even allowing starts that violate other payment rules. For y use the harmonic estimate at max(p,floor(√(4pQ/3))). Including this extra term even for a chain is safe.

[Exact calculation](paired3_tail.py) gives a maximum below 1/64 at p=97 over the small range. Since log(64/63)>1/64 this contradicts the retained deficit, so q<Q.

## Small entries

[Filter](paired3_filter.py) tries every prime 7≤q<Q and both choices of h satisfying the cost and abundance tests. Use the least prime b≥7 with b³>q as a lower bound for all nonunit bases. In [core_screen](chain.py) expose simple rows in the nonunit groups through 2b−2. They cannot pay a nonunit base. They can pay visible roots and up to h copies of 3, with 3,5,q forbidden as simple bases. At the completed cutoff, if the visible abundance is A and the remaining cost is r, we need r≥2 and

    B ≤ A (1+1/q²)(1+1/b²)(1+1/(2b−1))^(r−2).

This reserves two repeated rows and bounds every other unseen row by the smallest possible full power. Testing the inequality at every prefix may admit extra cases.

[Binary search](paired3_fast.cpp) begins with cost w=C+2, an available q and an available 3 precisely when h=0. Write D for the product of available factors, including visible binary simple roots. The abundance so far including the pair and nonunit groups is 2^w/D. Adding a simple prime consumes a subset of available factors, inserts that prime and increases w by the valuation of its successor. At closure the seed requires D=2^(w−1)+1. Every equality prints a close record. Even then the search continues, since another simple row could still occur.

With at least one more row the final binary exponent is at least w. In general use the lower bound w−1, increasing to w after recording equality. For this lower bound a, let T=2^(a+1)/(2^a+1). The visible abundance A is now below T by integrality of D and A<2. If there are s available factors, the next simple row is at most

    floor((2s+8)/(1−A/T))+1.

Indeed above this horizon each available factor pays for at most one path of simple ancestors, with new Mersenne terminals contributing at most eight divided by the horizon as in [Anchor](Anchor.md). The code enumerates every subset and possible dyadic shift in increasing prime order, allowing probable primes and abandoning a subset only when even the minimal shift exceeds the horizon. The next prime must exceed the previous one, so the first shift is the bit length of floor((previous+1)/odd), with a minimum of one.

## Reproduction and outcome

With Python, SymPy and GMP, run from this directory. Add the GMP include and library paths if needed.

```sh
c++ -O3 -std=c++17 paired3_fast.cpp -lgmpxx -lgmp -o /private/tmp/paired3recheck
python3 -B paired3_check.py /private/tmp/paired3recheck
```

All [three interleaved searches](paired3_shards.log) completed. The 43,144 surviving (q,h) pairs generated 20,657,233 binary states with zero closures. An earlier [single-stream traversal](paired3_fast.log) using bit masks instead of recursive subset generation agrees on the total state count and maximum horizon. Together with the large-entry bound this excludes both paired shapes on the paper argument.
