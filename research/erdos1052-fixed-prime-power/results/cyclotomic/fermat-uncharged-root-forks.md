# High forks below uncharged Fermat roots

Work in the pure Fermat branch \(a=2^t\) for the cores \(3^{11}\), \(3^{13}\) and \(3^{19}\). Take \(Y=6\cdot10^{15}\). An ordinary child above \(Y\) is called high. As in the [charged-root proof](fermat-root-forks.md), ordinary prime 7 belongs to each fixed core, so ordinary 13 is unavailable in the Fermat packet. Ordinary 5 is already supplied by 19 for \(3^{11}\) at \(t\ge94\), and is fixed in the two other cores. Consequently 3511 is unavailable in the Fermat packet, since it supplies 439, whose shift would supply 5 again.

Let \(s\) be a fixed odd prime for which 2 has order \(s-1\) modulo \(s\). For all sufficiently large \(t\), **every uncharged Fermat root \(r\not\equiv1\pmod s\) has a descendant with at least two high ordinary children**. The first such vertex occurs within a bounded sum of shift exponents from \(r\), where the bound depends only on the core, \(Y\), and \(s\). Its size is at least a constant times \(r\), with the constant independent of \(t\).

## Entry into the denominator walk

Every Fermat root satisfies \(r\equiv1\pmod{2^{t+2}}\). This forces a shift valuation of 1, and each unary pure step preserves the congruence to 1 with one bit less. Suppose the first \(s-2\) steps are all pure and have no odd factor other than the unique high child. They are then unit shifts, giving \(s-1\) successive primes of the form \(1+2^j V\) for consecutive \(j\). For sufficiently large \(t\) these primes exceed \(s\), since their distance from \(r\) is a bounded number of halvings. Because \(r\not\equiv1\pmod s\), the nonzero residues \(2^jV\) run over every unit modulo \(s\). One term is therefore a multiple of \(s\), a contradiction.

Without a high fork, the descending path has at most one high child at a vertex. There must be a high child during the first \(s-2\) steps, once \(t\) is sufficiently large, because the dyadic shift is 1 and the product of low ordinary children and any 3-power in the shift is bounded. Hence some first step within this range removes a nontrivial odd multiplier \(E\) in addition to the factor 2. At that step the vertex is still congruent to 1 to growing dyadic precision, and its sole high child is congruent to \(1/E\) to growing precision. This is a reduced fraction with denominator greater than 1.

## The only remaining stationary denominator fails by parity

We use the positive rational denominator walk from the [effective charged-root proof](../scouting/fermat-fork-effective.md). Write the current reduced residue as \(N/M\) with \(0<N<M\). The next shift valuation is \(k=v_2(N+M)\) while dyadic precision suffices. If the step has odd multiplier \(E'\) from its low children and 3-charge, the next state is the reduction of
\[
 \frac{(N+M)/2^k}{ME'}.
\]
Every prime already in the denominator persists because \(\gcd(N+M,M)=1\). All denominator primes come from previously removed low children or the base 3. Each ordinary low child occurs at most once in the entire path by uniqueness of suppliers, and the total exponent of the base 3 is at most \(e\).

For a stationary segment use the [cycle translation argument](fermat-root-forks.md). Unless \(M\operatorname{rad}(M)\mid2^{\operatorname{ord}_M(2)}-1\), a complete cycle acts by a nonzero translation modulo some prime divisor \(\lambda\) of \(M\). After at most \(\lambda\) cycles a high vertex is composite. If the displayed divisibility holds, the increasing order-dependency argument forces every non-Wieferich prime factor of \(M\) to be linked to a larger Wieferich factor of \(M\). The census below \(Y\) leaves only 1093 and 3511, and 3511 is unavailable as shown above. Any dependency chain ending at 1093 would have odd last predecessor 7 or 13 because \(\operatorname{ord}_{1093}(2)=364=2^2\cdot7\cdot13\). Both are unavailable, so \(M=1093\), with exponent one because ordinary side primes occur once. [Dorais and Klyve, *A Wieferich Prime Search up to \\(6.7\\times10^{15}\\)*](https://cs.uwaterloo.ca/journals/JIS/VOL14/Klyve/klyve3.html)

The [parity replay](check_fermat_uncharged_root_forks.py) checks this last denominator. On its odd unit representatives the map \(N\mapsto\operatorname{oddpart}(N+1093)\) has three cycles, each of dyadic span 364. Each cycle has an even shift valuation. A stationary pure high step has both actual primes \(1\pmod3\), so its shift must be odd. Thus the last stationary denominator also cannot continue through a full cycle.

For an explicit bound put \(B=3^eY^Y\), \(b=\lceil\log_2(YB)\rceil+2\), and \(C=(Y+e+1)(YB+b)\). As in the charged-root walk, a stationary segment spends at most \(YB\) dyadic bits. This covers the 364-bit parity case too. Each step changing the unreduced denominator spends fewer than \(b\) bits, and such a step occurs at most \(Y+e\) times because it uses a new low ordinary child or a unit of charge. The initial stretch in this proof spends at most \(s-2\) bits. For example
\[
 t\ge \max\bigl(94,\ C+b+s+\lceil\log_2(Y+s)\rceil+2\bigr)
\]
leaves enough precision and keeps the initial vertices above \(s\) and every subsequent vertex above \(Y\). The latter follows from the lower bound \(2^{t+1-j}/M\) after at most \(j\) spent bits and \(M\le B\), as in the effective charged-root walk. If all children at a continued step were low, the shift identity would give \(2^{t+1-j-k}\le B\), contradicting that threshold. Before the first high fork, each upward multiplier along the followed path is a power of 2 times low children and 3-charge. Their total product is at most \(2^{C+s}B\), so the reached vertex is at least \(r/(2^{C+s}B)\).

## Two disjoint high fork components at \(3^{11}\)

Take \(t\ge112\) divisible by 4 and use the [terminal charge and reserve-11 cuts](../scouting/fermat-e11-reserved-cuts.md). Exactly one Fermat root \(r_c\) is charged and \(11\nmid r_c+1\). On the other hand
\[
 F_t=2^{2^t}+1\equiv-1\pmod{11},
\]
because \(2^t\equiv6\pmod{10}\). If all uncharged seed roots were \(1\pmod{11}\), the product of the seed roots would force \(r_c\equiv-1\pmod{11}\), which violates the reserve cut. Some uncharged root is therefore not \(1\pmod{11}\), and 2 is primitive modulo 11. For \(t\) also beyond the explicit threshold above, the uncharged-root theorem gives a high fork in that component, in addition to the known high fork in the charged root component. Uniqueness of suppliers keeps the two rooted components disjoint.

Even without the very large threshold for two high children, the same mod-11 argument gives an ordinary branching vertex at depth at most eight in that uncharged component for every \(t\ge112\) divisible by 4. In nine unary initial steps, all vertices would remain above \(2^{95}\), so all below the uncharged root would also be uncharged by the [charge-supplier cutoff](../scouting/fermat-e11-reserved-cuts.md). The root congruence forces nine unit steps, which is impossible modulo 11. A terminal before the ninth step is also impossible because a high uncharged leaf cannot have its shift equal to 2. The branching vertex has size at least \((r-1)/2^8+1\).

## More exponent progressions for \(3^{11}\)

The same argument works with any odd prime \(s=2m+1\equiv3\pmod4\) for which 2 is primitive and \(s\) cannot be a child of \(r_c\). Here \(m\) is odd. If \(d=\operatorname{ord}_m(2)\) divides \(t\), then \(2^t\equiv1\pmod m\). Parity gives \(2^t\equiv m+1\pmod{2m}\), and \(2^m\equiv-1\pmod s\) gives \(F_t\equiv-1\pmod s\). If the selected modulus is fixed in the core, or its shift supplies 5, 7, 17 or 331 already supplied outside that shift, it cannot be a child of the charged root. Thus some uncharged seed root is not \(1\pmod s\).

The first row below uses the reserve-11 cut. The second uses an existing core prime. The remaining rows use a repeated ordinary supply. Each is sufficient on its own.

| \(d\) dividing \(t\) | \(s\) | Obstruction to \(s\) as a child of \(r_c\) |
| ---: | ---: | --- |
| 4 | 11 | Reserve-11 cut |
| 10 | 67 | Fixed core |
| 11 | 179 | Supplies 5 |
| 18 | 379 | Supplies 5 |
| 42 | 883 | Supplies 17 |
| 58 | 6619 | Supplies 331 |
| 69 | 659 | Supplies 5 |
| 102 | 619 | Supplies 5 |
| 123 | 187139 | Supplies 5 |
| 129 | 136067 | Supplies 17 |
| 161 | 2579 | Supplies 5 |
| 166 | 166667 | Supplies 17 |
| 194 | 68683 | Supplies 7 |
| 215 | 26723 | Supplies 17 |
| 222 | 28099 | Supplies 5 |
| 237 | 37619 | Supplies 5 |
| 249 | 2339 | Supplies 5 |

For all sufficiently large \(t\) in any listed progression, there are at least two disjoint high fork components. The union of these progressions has density approximately \(0.424875\) among integer heights \(t\). This density concerns heights and imposes no distribution assumption on putative witnesses. In particular the progression \(11\mid t\) gives a family of odd heights. The exact replay checks primality, the orders, each claimed core or supplier obstruction, and the density by inclusion-exclusion.

## The \(3^{13}\) and \(3^{19}\) cores

For either of these cores, two charged roots already yield two disjoint high fork components by the charged-root theorem. If instead there is just one charged root, use the same residue argument. Each of the rows \((11,179)\), \((69,659)\), and \((123,187139)\) applies to both cores because its modulus supplies 5. The additional rows are below. The fixed ordinary sets are those from the [charge decomposition](q3-charge-bounds.md).

| Core exponent \(e\) | \(d\) dividing \(t\) | \(s\) | Obstruction to \(s\) as a child of the charged root |
| ---: | ---: | ---: | --- |
| 13 | 6 | 19 | Fixed core |
| 13 | 10 | 67 | Supplies 17 |
| 13 | 28 | 59 | Supplies 5 |
| 13 | 29 | 467 | Supplies 13 |
| 13 | 68 | 263171 | Supplies 7 |
| 13 | 92 | 2027 | Supplies 13 |
| 13 | 124 | 769547 | Supplies 13 |
| 19 | 4 | 11 | Fixed core |
| 19 | 6 | 19 | Supplies 5 |
| 19 | 29 | 467 | Supplies 13 |
| 19 | 70 | 145267 | Supplies 23 |

Thus for sufficiently large \(t\) in the applicable progressions every witness has at least two Fermat seed roots and at least two disjoint high fork components. In particular these progressions rule out the prime-seed case and the case with only one high fork component, even if its pure arms have unbounded length.
