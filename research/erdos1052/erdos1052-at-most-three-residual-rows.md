# At most three residual rows leaves only 90

Let \(n\) be a unitary perfect number with a repeated odd prime base, and use the [compressed-supplier decomposition](erdos1052-compressed-suppliers.md). The residual rows are the odd prime powers outside the binary group. If there are at most three such rows, then \(n=90\). Consequently every other unitary perfect number with a repeated odd prime base needs at least four residual rows.

## Three rows

There is at least one repeated residual row. The three possible counts of repeated rows are all excluded by the linked proofs.

| Repeated rows | Exclusion |
| ---: | --- |
| 1 | [Fork or chain classification](erdos1052-k3-sole-repeated-exclusion.md) |
| 2 | [Mutual and non-mutual supply](erdos1052-k3-two-repeated-exclusion.md) |
| 3 | [Reciprocity and Mersenne cycles](erdos1052-k3-all-repeated-exclusion.md) |

## One or two rows

A singleton residual row would be repeated. Its successor has a nontrivial odd prime divisor, which cannot be its own base. If there are two repeated residual rows each must supply the other. The [reciprocity argument](erdos1052-k3-all-repeated-exclusion.md) forces both costs to equal one. This gives transfer 3 by the residual identity and residual abundance \(4/3\). But the repeated rows are at least 9 and 25 in increasing order and their abundance is at most \((10/9)(26/25)<4/3\).

The remaining shape consists of a repeated row \(p^e\) supplying a simple prime \(q\). If \(v_2(q+1)\ge2\), the [two-row reduction](erdos1052-simple-row-predecessors.md) gives

\[
 p=2^d-1,\qquad q=(p^e+1)/(p+1)=2^c-1,\qquad
 D=p^e,
\]

with Mersenne primes \(p,q\) and odd-prime \(e\). At binary exponent \(a\ge14\) the existing [sole repeated base bound](erdos1052-sole-core-terminal-exclusions.md) allows only the Mersenne base 3. The two-row result at base 3 leaves only \(e=3,q=7\). For \(a\le13\), \(p^e\le2^{13}+1\) leaves only \((p,e)=(3,3),(3,5),(3,7),(7,3)\). Their quotients are 7, 61, 547 and 43, so only 7 is Mersenne. Both ranges therefore give transfer 27, [excluded at every phase](erdos1052-low-three-five-binary-phases.md#the-complete-exclusion-at-transfer-27).

Finally suppose \(v_2(q+1)=1\). Then \(p^e+1=2^d q\) and \(q+1=2p^v\) with \(v\ge1\). Reducing modulo \(p\) gives \(p\mid2^d+1\). For odd \(e\), \(d=v_2(p+1)\) and \(2^d+1\le p+2<2p\), so \(p=2^d+1\). This contradicts \(d=v_2(p+1)\) both for \(d=1\) and for \(d\ge2\). For even \(e\), \(d=1\), forcing \(p=3\). Then \(3^e+3=4\cdot3^v\) gives \(v=1,e=2,q=5\), and the binary transfer is 3. Its [exact classification](erdos1052-transfer-three-analytic.md) gives \(n=90\), which indeed has those two residual rows.

The result uses exact arithmetic certificates and the previously stated supplier reductions. It leaves the case of at least four residual rows open, as well as numbers outside its repeated-odd-base hypothesis.
