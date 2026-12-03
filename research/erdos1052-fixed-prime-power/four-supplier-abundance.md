# Four suppliers: elementary abundance caps

Let \(p\) be the sole repeated odd prime, \(e=v_p(n)\), \(a=v_2(n)\), and let \(s=v_2(a)\) for even \(a\). A supplier here means a simple prime \(q\) with \(p\mid q+1\). Suppose there are at most four suppliers. In sequences with \(e\to\infty\), \(a\to\infty\) by fixed-\(a\) finiteness. If the direct seed valuation at a fixed \(p\) stays bounded, at least one supplier escapes to infinity. Its whole simple ancestry contributes logarithmic abundance tending to zero. Consequently at most three suppliers persist in the compact limit. Simple occupancy limits and abundance passage follow from the uniform simple tail, since branching is allowed but every simple vertex still has at most one parent, and every non-Mersenne leaf requires a supplier slot.

In all cases \(p\) itself is bounded. An escaping \(p\) forces all its at most four suppliers to escape, because \(q+1\ge2p\), so deleting their ancestries leaves a pure forest approaching abundance 2, which contradicts the pure gap.

## Improved 3-free cap

The earlier cap \(G=5005901824/3775365855\) for 3-free pure forests can be improved to
\[
 G'=\frac{479080448}{362328975}=1.3222250525\ldots.
\]
Use the same leaf-to-root chain cover. A unary parent has odd binary valuation because all simple primes in the forest are 1 mod 3, and a multiple-child parent of a child \(r\) is at least \(14r-1\). From 103, a parent is 823 or at least 1441. From 823, \(1645,6583,26335\) are composite and any parent is at least 11521. Hence the factor after 103 is bounded by the common value
\[
 (824/823)(11522/11520)=1442/1440=721/720.
\]
From 61 a parent is 487 or at least 853. From 487, both 973 and 3895 are composite, and any parent is at least 6817. This gives
\[
 (488/487)(6818/6816)=854/852=427/426
\]
after 61. Replace the former continuation factors \(824/822\) and \(488/486\) by these values in \(G\). The previous branch comparisons still hold. In particular the 7-chain via 13 and 103 dominates its alternatives, and the 31-chain via 61 dominates its alternatives.

In the following bounds a simple 3 has already been supplied and is isolated after deleting named chains, so it contributes \(4/3\), and the rest of the 3-free projection is bounded by \(G'\).

## Odd a and even a with a negative Fermat simple root

For odd \(a\) and \(p\ne3\), 3 is supplied by the seed and all other simple primes are \(1\bmod3\). A positive supplier has the form \(2pm-1\), with \(m\equiv1\bmod3\) for \(p\equiv1\bmod3\) or \(m\equiv2\bmod3\) for \(p\equiv2\bmod3\). Thus at \(p\equiv1\bmod3,\ a>1\), one has \(p\ge19\) by the cyclotomic residue argument and the four ordinary costs at \(m=1,4,7,10\) are already small enough. At \(p\equiv2\bmod3,\ p\ge11\), the four ordinary costs at \(m=2,5,8,11\) are small enough.

The same applies when \(a\) is even with \(s\ge3\) and a negative-mod-3 simple prime \(r\) is supplied directly by \(F_s\). It is at least 113, and incurs the extra factor \(114/113\) with no ancestors. For \(p\equiv1\bmod3,\ p\ge19\), the four possible supplier charges at \(2p-1,8p-1,14p-1,20p-1\), times \((114/113)(4/3)G'\), are at most \(1.926963362\). For \(p\equiv2\bmod3,\ p\ge11\), the four charges at \(4p-1,10p-1,16p-1,22p-1\) also suffice. Any case where \(r\) itself supplies \(p\) is covered by charging it only once. If \(r\) occurs on another ancestry, terminate that ancestry before \(r\) and then charge \(r\) once.

For \(p=13\) in the high even branch, direct supply cannot occur because \(\operatorname{ord}_{13}(2)=12\). The first candidate 25 is composite, so at most three persistent suppliers beginning at 103,181 and above have ample margin. For \(p=7\) direct supply is impossible because the order is odd. Earliest positive suppliers are 13,97,181,223, since 55 is composite and 139 would supply an impermissible negative simple 5. If 181 and 13 are both present, 181 parents 13, so their joint charge is at most \((14/13)(182/180)\), with a remaining third charge at most \(98/96\). If 181 is present, closure in fact forces 13. Otherwise the first ancestor of 13 is 103 or at least 181, and after 103 the next is at least 823. A parent which is the already charged \(r\) is omitted. The resulting maximum cap for three persistent suppliers is at most
\[
 (14/13)(104/103)(824/822)(98/96)(224/222).
\]
Its product with \((114/113)(4/3)G'\) is \(1.996901323\).

## The small prime 5

When \(p=5\) and \(a\) is odd or \(s\ge3\), direct supply is absent. In the high even branch \(s=2,3,4\) are impossible by Fermat closure and the seed supplies a unique negative simple prime \(r\ge641\) when \(s\ge5\). For odd \(a\) all simple primes except 3 are positive mod 3. Thus there are at most three persistent positive suppliers, and in the high even case an extra \(642/641\) charges \(r\). Since 5 is the repeat, simple additional positive children have size at least 7.

The only positive suppliers below 350 consistent with no negative simple other than a possible \(r\ge641\) are \(19,79,139,199,349\). The candidates \(109,229\) would supply negative 11 or 23, respectively; the other candidates \(q=30j+19\) in range are composite. If 139 or 349 occurs, it supplies 7, so deleting its ancestry leaves 7 in the pure forest without a parent. The 7-chain contribution in \(G'\) drops by the factor \((14/13)(104/103)(721/720)\).

Ancestry caps for 19,199,79, respectively, are
\[
 A=(20/19)(38/37)(74/73)(1022/1020),
\quad B=(200/199)(398/397)(5558/5556),
\quad C=(80/79)(158/157)(314/313)(2504/2502).
\]
For \(A\), the short path is \(19,37,73\), with departures at least 151,517,1021, respectively. For \(B\), 199 has parent 397 or at least 2785, and 397 has parent at least 5557. For \(C\), 79 has parent 157 or at least 631, 157 has parent 313 or at least 2197, and 313 has parent at least 2503. These bounds follow by taking the smallest odd unary binary valuations, testing the indicated composites, and comparing against \(2\cdot7q-1\) for a multiple-child parent. If a parent on these paths also supplies 5, its candidate lower bound is \(10q-1\), with additional binary factors or the next 5-power or simple child as needed. The potentially smaller candidates \(189,369,729,1989,3969,789,1569\) are all composite, and the next possible suppliers are above the corresponding stated departures. As before, truncate at the separately charged negative root. Each alternative branch has a smaller abundance bound than the named branch.

If 139 or 349 is present, the simple cap including \(642/641\) is at most \(1.874732787\). Otherwise, if 19 is missing, use raw charges beginning at \(79,199,379\), giving \(1.838963474\); if 19 is present but 79 is missing, use \(A\) and raw charges at \(199,379\), giving \(1.968772661\). If 19 and 79 are present with a third supplier at least 379, use \(A,C\) and the raw factor at 379, giving \(1.994267559\). The tight triple \(19,79,199\) has overall cap
\[
 (642/641)(4/3)G'ABC
 =\frac{1646145561469911040}{823286165884548291}
 <1.999481626.
\]
All bounds are strictly below 2. They also cover odd \(e\) and even \(a\) for \(p=5\) since in that case 3 is supplied by \(5^e+1\) and all other simple primes are positive mod 3.

## High even \(a\) with Fermat p odd-valuation and negative simple r at least 11

Here \(p\equiv2\bmod3\), and at most three supplier ancestries persist because direct seed valuation is bounded. Also \(p\ge113\) by the same Fermat order and residue conditions. Positive suppliers have charges at most \((452/450)(1130/1128)(1808/1806)\). Delete the ancestry of the unique negative simple \(r\), then isolate 3. If \(r=11\), its first positive parent is 43 or at least 153, and after 43 next is at least 601: unary \(85,343\) are composite, and another simple child forces at least 601. The ancestry is thus at most the maximum of \((12/11)(154/152)\) and \((12/11)(44/43)(602/600)\). If \(r=17\), the first parent is at least 67, giving \((18/17)(68/66)\). If \(r\ge23\), use \(24/22\). Each of these caps times the three positive supplier factors and \((4/3)G'\) is below 2. If the negative simple \(r\) is itself a supplier, the same computation only overcounts. In the absence of a negative simple, omit this charge.

These caps leave the high even exceptional branch \(r=5\) when the Fermat seed has odd \(p\)-valuation, the separate \(p=3\) case, and the small two-adic classes. The even \(s=1\) projected search is handled elsewhere.

## Additional cap and the exceptional 17 base

A further unconditional 3-free cap is
\[
 G''=\frac{1574709493760}{1193295805653}<1.319630461.
\]
First remove Mersenne index 11 from the tail, since \(2047=23\cdot89\). This replaces the old tail logarithmic allowance \(4/3069\) by \(4/12285\) and gives \(G_1=127848448/96786561\). The following two possibilities need no further refinement. If the leaf 7 does not use 13 as its parent, its cap loses the former factor \((14/13)(104/103)(721/720)\) after 7 and gains at most \(182/180\). If the 7-chain uses 13 but 13 does not use 103, its alternative parent is at least 493 because it cannot use already-reserved child 7, and all other available additional children are at least 19. This instead replaces \((104/103)(721/720)\) by at most \(494/492\). Both results are below \(G''\).

Otherwise 7 and 13 are already reserved as simple children. After 103, an alternate parent other than 823 is at least 3913, while after 823 a parent is at least 31273. This replaces \(721/720\) by \((824/823)(31274/31272)\); the alternate parent bound is smaller. After 61, an alternate parent to 487 is at least 1951. After 487 a parent is at least 15583. This replaces \(427/426\) by \((488/487)(15584/15582)\); again the alternate bound is smaller. Finally, the first parent of 127 is at least 4825 without access to extra children 7 or 13, since \(253,1015,4063\) are composite. Thus replace \(1778/1776\) by \(4826/4824\). Together these three replacements give \(G''\).

When \(p=17\), \(v_2(a)=2\), and \(r\) is the unique negative mod 3 simple prime, a negative seed simple is possible only when the direct 17-valuation is two, hence \(17\mid a\). Then
\[
 2^{68}+1=17^2\cdot354689\cdot2879347902817,
\]
with both other factors verified prime. The first is negative modulo 3 and the second is positive. Both factors are seed-supplied, so \(r=354689\). If \(r\) is nonseed then it cannot be supplied by \(17^e+1\), since \(e\) is even and the odd part is \(1\bmod3\). A simple parent has binary valuation at least two unless it supplies \(p\); such a supplier is larger anyway. Thus \(r\)'s ancestry costs at most \(2(r+1)/(2r-1)\). Combine this with the three largest positive supplier charges \((68/66)(170/168)(272/270)\) and \((4/3)G'\). For \(r\ge23\), this gives at most \(1.975070483\). The prime \(r=17\) cannot be simple.

For \(r=11\), any unresolved projected compact limit must have persistent \(p\)-supplier 67. The positive supplier possibilities below 883 are \(67,271,373,577\). If 373 is present, it parents 11, and their joint cap is \((12/11)(374/372)\); without 67 this and the two other possible charges suffice. If 373 and 67 are both absent, use the three charges at \(271,577,883\), the refined 11-ancestry cap \(1.12\), and \((4/3)G''\) to obtain at most \(1.996656084\). The prime 67 has \(v_2(67-1)=1\) and hence must have a simple parent in the original forest, since both \(a,e\) are even.
