# Lower bounds on repeated rows supplying 641

Suppose a repeated odd prime power \(w=q^e\), with \(e\ge2\), supplies at least \(k\) copies of 641. Then \(q^e\equiv-1\pmod{641^k}\). For \(k=1,2,3,4,5\), the respective lower bounds on \(w\) are

| Copies | Lower bound on the row |
| ---: | ---: |
| 1 | 237,169 |
| 2 | 33,430,099,921 |
| 3 | 11,373,416,453,580,841 |
| 4 | 1,874,898,700,279,093,216,225 |
| 5 | 55,823,622,041,966,504,123,939,401 |

For even \(e\), enumerate the square roots of \(-1\) modulo \(641^k\) and square the least positive odd representative. For \(5\mid e\), the same calculation with fifth roots gives an even larger bound. If \(641\mid e\), the trivial bound \(w\ge3^{641}\) suffices. For all other odd exponents, \(\gcd(e,\varphi(641^k))=1\), so raising to power \(e\) permutes the units and fixes \(-1\). Hence \(q\equiv-1\pmod{641^k}\), with \(q\ge2\cdot641^k-1\) since it is odd. The [exact residue replay](erdos1052-fermat-641-return-floors.py) starts modulo 641 and checks each possible lift at every step.

In the [17-row residual component for \((5,17)\)](erdos1052-residual-641-square-five-source.md), the outside input already contributes two copies of 641. With sixteen other rows, exponent at least 19 on 641 forces a donor of at least two copies, exponent at least 35 forces a donor of at least three, and exponent at least 51 forces a donor of at least four. These implications hold over all exponent classes and require no factorisation of the successor of 641.

The ordered component replay optionally uses the bounds after every row selection. For example, a two-copy deficit can be met by one donor meeting the two-copy bound or by two donors meeting the one-copy bound. Both allocations must be allowed when bounding the remaining abundance. The full component still requires an exclusion.

## Combining the return bound with the residue of the abundance

Each remaining row has value \(w\equiv1\pmod4\). Removing one factor of 2 from its abundance leaves the ratio \(((w+1)/2)/w\), which is \(1\bmod4\) for \(w\equiv1\pmod8\) and \(3\bmod4\) for \(w\equiv5\pmod8\). Consequently, if the required remaining ratio after removing its dyadic factor is \(3\bmod4\), some row must be \(5\bmod8\). Its prime base is \(5\bmod8\) and its exponent is odd.

A row that is both \(5\bmod8\) and a donor to 641 has value at least \(56{,}844{,}576{,}125\) for one copy, or \(14{,}983{,}090{,}398{,}057{,}024{,}125\) for two. The same residue replay derives the bounds through five copies. The square case is unavailable. In the fifth-power case the odd fifth root is still \(5\bmod8\), and in the invertible-exponent case the base satisfies both \(q\equiv-1\pmod{641^k}\) and \(q\equiv5\pmod8\). The ordered replay allows either a separate residue row or a shared donor meeting the stronger bound.
