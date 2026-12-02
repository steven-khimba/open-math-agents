# Compatible subsets of the simple rows for 17029

Assume the fixed-167772161 hypotheses with third repeated odd base 17029. The simple prime **4194271 is compulsory** in both alternatives for \(P=1108813087\). Its successor is \(32\cdot131071\), so it is the unique supplier of 131071. If \(P\mid n\), then **139501567** is also compulsory and supplies a copy of 17029 through \(139501568=2^{13}\cdot17029\). If \(P\nmid n\), exactly one of **1769281** and **2031103** must occur. Each of these three conditional primes requires a simple parent, as their order tests exclude all four origin rows. [Earlier forced primes, supplier identities and order tests](erdos1052-17029-ancestor-horizon.md)

The table lists every possible set of *additional* simple primes below \(10^8\). Start with the small groups through 19423, 223, 63463 and 16381, the row 31, and the compulsory primes 34057, 68113, 155383, 126943, 131071, 524287, 544927, 544903 and 1048573. When \(P\mid n\), also include the already forced 2031103 and 4194271 in the starting set. The simple children of the starting set are included throughout.

| Condition | Additional simple primes below \(10^8\) |
| --- | --- |
| \(P\mid n\) | 16248703, 16248823 |
| | 16248703, 33548287, 33554167 |
| | 16248823, 33548287, 33554167 |
| \(P\nmid n\) | 1769281, 4194271, 16248703 |
| | 1769281, 4194271, 33548287, 33554167 |
| | 1769281, 4194271, 33548287, 56616991 |
| | 1769281, 4194271, 33554167, 56616991 |
| | 2031103, 4194271, 7594933 |
| | 2031103, 4194271, 16248703, 16248823 |
| | 2031103, 4194271, 16248703, 33548287, 33554167 |
| | 2031103, 4194271, 16248823, 33548287, 33554167 |

## Finite catalogue and infinite remainder

Take \(Y=10^{16}\). The [recursive cofactor catalogue](erdos1052-cofactor-terminal-capacity.md#generating-cofactors-from-the-terminals) at cap \(2Y\) contains every eligible simple row \(p\le Y\) as a singleton child product, apart from rows with a prescribed parent. Add those prescribed rows explicitly. Keeping the prime products yields 1193 possible simple row values. For each value, factor its successor and retain the prime divisors outside \(\{2,3967,167772161,17029\}\) as its simple children. Each child has multiplicity one. Exactly 31 possible rows have no simple children.

Bound the unenumerated abundance as follows. In the disjoint path decomposition of the simple forest, each path from a terminal at or below \(Y\) has an upper segment whose rows exceed \(Y\). Its abundance is at most \((Y+1)/(Y-1)\) by the doubling bound on successive \(p-1\). There are at most 31 such paths. For terminals above \(Y\), take the [terminal-tail sum](erdos1052-six-candidate-layer-budget.md#terminal-paths-and-the-shared-abundance-budget) with prime-test limit \(Y\) and subtract \(2/(p+1)\) for each catalogued terminal in \((30000,Y]\). Write \(s\) for this difference. The uncovered abundance is at most

\[
 U=((Y+1)/(Y-1))^{31}/(1-s).
\]

## Exact subset test

Each selected row forces all its simple children. No simple child may have two selected suppliers. Search the rows in increasing order. Excluding a row also excludes all its simple ancestors in the catalogue. Including a row excludes every conflicting supplier and all ancestors of that supplier. At any prefix, multiply all remaining available abundances and \(U\) to bound what can still be supplied. The necessary final simple abundance lies between \(2-2^{-798}\) and 2.

The replay uses integer weights for efficient rigorous product comparisons. With \(Q=10^{30}\), expand \(\log(1+1/p)=2\sum_{k\ge0}u^{2k+1}/(2k+1)\) for \(u=1/(2p+1)\). Truncate when the next power is below \(1/(4Q)\) and round the scaled partial sum down. The weight differs from the exact scaled logarithm by less than two, since \(u\le1/3\). Allow this error at all 1193 rows and bound \(\log U\) above by \(62/(Y-1)+s/(1-s)\). Using the same expansion at \(p=1\) bounds \(\log2\). The gap between \(\log2\) and \(\log(2-2^{-798})\) is smaller than \(1/Q\).

Search every compatible decision through \(10^{10}\), prune using these bounds, and project the survivors to \(10^8\). To test whether the retained profiles can themselves be excluded by this relaxation, complete each profile through \(Y\). Every one of the eleven has a compatible subset whose exact rational abundance \(A\) satisfies \(A<2\) and \(AU>2-2^{-798}\). This permits unspecified larger suppliers for the unfilled inputs of simple rows. Realisability of these supplier chains and the global exponent bound remain open.

Run the [replay](erdos1052-17029-compatible-intervals.py) with Python 3, SymPy and PARI/GP.

```sh
python3 research/erdos1052/erdos1052-17029-compatible-intervals.py
```
