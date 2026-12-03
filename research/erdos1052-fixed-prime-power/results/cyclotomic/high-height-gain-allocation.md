# Allocating ordinary labels between the core and the binary packet

For each of \(q=41,53,257\), there is no H2 witness with \(1\le w\le180\), \(v_2(a)\ge2\), and \(q\nmid2^a+1\), where \(w\) counts copies of \(q\) supplied by the binary packet. For \(q=41,53\) the last condition holds at every height \(v_2(a)\ge2\). For \(q=257\) it leaves height \(3\) outside the result. There is no restriction on the odd part of \(a\), the width, the forks, or the parity of the core exponent \(e\).

The proof uses the shared supply budget of three Mersenne primes and four arithmetic progression labels. It does not enumerate forests or all primes in a numerical cut.

A [pooled charge estimate](uniform-high-height-charge-cut.md) gives a uniform result for every repeated prime \(q\ge7\) when the ordinary binary seed is \(2\bmod3\) and the effective charge is at most 180. The allocation derivation below is also used in the separate analysis of [height 3 for \(q=257\)](q257-binary-seed-height.md).

## Exact binary and core gain

Take a witness with \(a=2^t m\), \(t\ge2\), odd \(m\), repeated prime \(q\ne3\), and \(q\nmid2^a+1\). Each ordinary prime belongs to the unique downward closure of one of the two seeds. The two packets are disjoint by ordinary supplier uniqueness. Put
\[
 D=\lfloor\log_2(q^w)\rfloor,\qquad R=q^w/2^D.
\]
Ordinary cancellation gives a dyadic multiple of \(R/(1+2^{-a})\). The binary gain is at least 1 and below 2, so the possible multiples are 1 and 2. The multiple 2 would give the core gain \(1/[R(1+q^{-e})]<1\). Hence
\[
 \rho_B=\frac{R}{1+2^{-a}}
\]
including when the binary ordinary packet is empty. The binary span is \(a-D\). From the exact total gain and cancellation on the core,
\[
 \rho_C=\frac{2/R}{1+q^{-e}},\qquad
 B_C+v_2(q^e+1)=D+1,
\]
where \(B_C\) is the dyadic span of the ordinary core vertices. In particular \(B_C\le D\). This only uses \(q^e+1\) even. The core has at most \(D\) positively charged vertices because each one has a positive dyadic shift. The binary packet has at most \(w\) positively charged vertices because each uses at least one of its \(w\) charges. Also \(e\ge w\), giving the usable lower core gain bound \((2/R)/(1+q^{-w})\).

## Deleting the binary supplier of ordinary 3

Since \(2^a+1\equiv2\bmod3\), it has a prime divisor \(r\equiv2\bmod3\). Every such prime supplies ordinary \(3\), so there is exactly one, it supplies one copy, and \(3\) cannot be in the core. Delete this terminal \(r\) from the binary packet, leaving ordinary \(3\) isolated. All remaining labels in either packet, except the isolated \(3\), are \(1\bmod3\).

The order of 2 modulo \(r\) has 2-valuation \(t+1\). Thus \(r\equiv1\bmod2^{t+1}\) and \(r\equiv1\bmod8\). The supplementary law for the quadratic character of 2 gives \((2/r)=1\), so the order divides \((r-1)/2\). Hence \(r\equiv1\bmod2^{t+2}\).

In fact \(r\ge113\). At \(t=2\), the residues give \(r\equiv17\bmod48\), but \(17+1=18\) supplies 3 twice and the next possibility \(65\) is composite. At \(t=3\) and \(4\), the residues respectively give \(65\bmod96\) and \(65\bmod192\), and \(65\) is composite. At \(t\ge5\) the lower bound \(2^{t+2}+1\) already exceeds \(113\). Also \(a=4\) is impossible because its seed is \(17\), so a witness under these hypotheses has \(a\ge8\). The reduced binary gain \(\rho_B'\) therefore satisfies
\[
 \frac{R}{(1+2^{-8})(1+1/113)}\ \le\ \rho_B'\ <R .
 \tag{1}
\]
The deleted vertex may spend charge. Using the original \(w\) for the reduced packet still gives an upper bound.

## Neutral and charged paths

Cover each packet by paths starting at neutral leaves and at charged vertices, stopping before a subsequent charged vertex. Every vertex is covered. Overlap can only increase the upper gain bound. A path from \(p\) has gain at most \((p+1)/(p-1)\) by comparison with the slowest possible growth \(p\mapsto2p-1\).

In the absence of an ordinary supplier of 3, the [refined caps](isolated-three-charge-cap.md) for neutral leaves \(7,31,127\) are respectively \(64/51,256/243,64/63\), allowing all forks. For a neutral path from \(7\), an uncharged unary step uses odd shift exponent, a fork has multiplier at least \(14\), and the possible successor \(13\) cannot have neutral unit successor \(25\). This gives \((8/7)(14/13)(104/102)=64/51\). The same comparison from \(31\) uses \(61\), then the composite \(121\), giving \((32/31)(62/61)(488/486)=256/243\). The \(127\) cap is the unrefined comparison. The only other neutral leaf is the isolated \(3\) in the reduced binary packet, or one of the Mersenne leaves with odd prime exponent \(k\ge13\). The omitted exponent 11 gives \(2047=23\cdot89\). The reciprocal geometric bound from the earlier proof allows the latter leaves a combined cap
\[
 T_{\rm n}=\left(1-\frac{8}{3(2^{13}-2)}\right)^{-1}
\]
in each packet independently.

A positively charged ordinary label is odd, \(1\bmod3\), and \(-1\bmod q\). Such labels lie in one arithmetic progression \(p_j=p_0+6qj\), with \(p_0=2q-1\) for \(q\equiv1\bmod3\) and \(p_0=4q-1\) for \(q\equiv2\bmod3\). The first four progression values are treated as controlled labels, whether prime or composite. Every actual charged vertex below \(p_4\) is one of these, and each actual one has a unique owner. Allowing a composite to be selected only adds assignments. It does not remove any actual assignment.

Assign each of \(7,31,127,p_0,p_1,p_2,p_3\) to the core, to the reduced binary packet, or to neither. A selected neutral label contributes its refined upper path factor in that packet, and a selected early charged label contributes its generic upper path factor. Each selected charged label costs one unit toward the relevant count bound \(D\) or \(w\). The remaining charged labels in a packet must be beyond the controlled prefix. For remaining capacity \(n\), multiply its upper bound by
\[
 \prod_{j=4}^{4+n-1}\frac{p_j+1}{p_j-1}.
\]
This is valid because the path factor decreases with \(p_j\), and the actual starts are distinct. The same tail upper bound is allowed independently on both sides, even though their actual labels must be disjoint. This relaxation again only enlarges the permitted set. Take \(T_{\rm n}\) on both sides and \(4/3\) for the binary isolated \(3\).

Every selected label also contributes its exact individual gain factor \((p+1)/p\) to a lower bound for its owner. An allocation fails if one of its gain floors is at least the strict upper gain \(2/R\) or \(R\), or if a packet's gain cap is below its required lower gain. If all \(3^7\) allocations fail, there can be no witness.

## Exact results

The [replay](check_high_height_gain_allocation.py) compares only rational numbers. The [full output](high-height-gain-allocation.out) lists the excluded \(w\) in \(1\le w\le180\) for each repeated prime. These counts apply whenever \(t\ge2\) and \(q\nmid2^a+1\).

| \(q\) | Excluded by allocation | Near-one cases discharged separately |
|---:|---:|---:|
| 11 | 73 | — |
| 17 | 80 | — |
| 19 | 74 | — |
| 23 | 105 | — |
| 41 | 179 | \(w=179\) |
| 53 | 179 | \(w=147\) |
| 257 | 178 | \(w=1,178\) |

In the four listed near-one cases, \(R<4/3\), exactly as checked by the replay. The binary packet already contains ordinary \(3\), so its gain is at least \(4/3\). The unconditional normalized gain is below \(R\), excluding all four cases. Finally the orders of base 2 modulo \(41,53,257\) are respectively \(20,52,16\), so the repeated prime can enter these binary seeds only at heights \(1,1,3\) respectively.

### Short independent check for \(q=53,w=78\)

Even without the four-label progression split, ordinary \(7\) is demanded on both sides in this lane. If \(7\) is absent, use the unrefined \(31\) cap \(16/15\), the \(127\) cap \(64/63\), and the same neutral tail. Multiply by the first 78 arithmetic progression path caps for the reduced binary packet or the first 446 for the core, allowing the two lists to overlap. The exact binary upper bound with the isolated \(3\) is below the lower bound at \(t=2\) from \(r\ge17,a\ge4\). The exact core upper bound is below \((2/R)/(1+53^{-78})\). Thus dropping \(7\) on either side is impossible, violating unique ordinary supply. The two inequalities are also recorded in the replay.
