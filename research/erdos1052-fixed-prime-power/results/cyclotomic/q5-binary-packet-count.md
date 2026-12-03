# Distinct binary leaves at repeated prime 5

Let an H2 witness have repeated part \(5^e\), with \(v_2(e)=2\), and write
\(a=2^t m\) with \(t\ge13\) and \(m\) odd. Let \(w\) be the total
binary charge supplied to 5. For \(w\le555\), the exact tests below give
the following restrictions.

- If \(w=34\), then \(m=1\) or \(m\) is prime. In the prime case the
  Fermat packet has charge 12 and the other packet charge 22.
- If \(e=556\), then \(\tau(m)\le8\). In particular \(m\) has at most
  three distinct prime factors. If it has three, it is squarefree.

The low-height binary replay already excludes \(2\le t\le12\).
[Binary height replay](q5-binary-fermat-heights.out)

## Gain and charge normalization

Set \(X=2^{2^t}\) and \(F_d=\Phi_{2d}(X)\) for \(d\mid m\).
The seed \(X^m+1\) is \(2\bmod 5\), so all binary charge comes
from ordinary shifts. The packet \(F_1=X+1\) has the unique terminal
\(r\equiv2\pmod3\) and the ordinary vertex 3 that it supplies.
All other ordinary labels, including the labels of the core forest,
are \(1\bmod3\). In particular, gain off this two-vertex component
is bounded by the ordinary positive-residue leaf path calculation.
The estimate \(r\ge 32769\) and the inherited core subtree
\(313\to157\to79\) are proved in the
[joint 5-packet cut](q5-two-packet-cut.md). The component
\(\{r,3\}\) has gain exactly \((4/3)(1+1/r)\). Any other
branches descending from \(r\) become separate trees on deleting it.

The preceding facts also imply all divisor packets charge when
\(w\le555\). A neutral Fermat packet would have gain
\(2/(1+1/X)\), the sole dyadic multiple of \((1+1/X)^{-1}\)
in \([1,2)\). Together with the mandatory core gain \(320/313\)
this would exceed 2. A different even-support neutral would have
gain at least \(2/(1+1/X)\), incompatible with the Fermat packet's
gain of at least \(4/3\). An odd-support neutral would force
\(P^2\mid d\), where \(P\) is the product of the 30 odd primes
through 127. Then all \(2^{30}\) squarefree divisors of \(P\)
supply distinct charged packets, since none can be odd-support
neutral.
[Neutral residue bounds](neutral-packet-residue-bounds.md)

For a packet of charge \(j\le555\), put
\(D_j=\lfloor\log_2(5^j)\rfloor\), \(R_j=5^j/2^{D_j}\) and
\(U_d=F_d/X^{\varphi(d)}\). Here \(j>0\), and the seed estimate
gives \(1/(1+1/X)\le U_d\le1+1/X\). Since \(X>2\cdot5^{555}\),
the only number of the form \(2^kR_j/U_d\) in the allowed gain
interval \([1,2)\) is \(R_j/U_d\). The same normalization applies
to the whole binary forest, whose seed ratio is \(1+2^{-a}\).
Using \(\sum_{d\mid m}\varphi(d)=m\) gives
\[
\prod_{d\mid m} R_{j_d}=R_w .
\]
Thus every partial sum of packet charges has no dyadic carry.
Indeed each integer carry is nonnegative, so any partial carry
would force a carry in the full product. The core is stratified by
its exact gain \((2/R_w)/(1+5^{-e})\).
[Cyclotomic estimate](seed-packet-bounds.txt)

## Bounding the number of packets

A non-Fermat packet has positive charge and therefore a least
ordinary leaf. These leaves are distinct. At cutoff \(2^{13}\)
enumerate every possible positive-residue label with a complete
ordinary subtree. Remove leaf 79, which is already in the core.
The path gain starting at a remaining leaf \(p\) is at most the
depth-three refined path cap. Arbitrarily many leaves above the
cutoff are allowed by the reciprocals of the sieved progressions
of positive-residue leaves. The resulting fresh-leaf gain cap is
less than \(\min_{1\le j\le555}R_j/(1+2^{-80})\), so each
charged packet contains a leaf below the cutoff.

A packet whose least leaf is \(p\) has gain at least \((p+1)/p\).
It is bounded above both by the product of available path caps
starting at labels at least \(p\), including the fresh-leaf cap,
and by \((3/2)/(320/313)=939/640\), using the disjoint gain of
ordinary 3 and the mandatory core subtree. The exact possible
charges therefore have the following minima.

| Least leaf | 7 | 19 | 31 | 127 | 199 | 499 | 1249 | 1279 | 1999 | 4999 | 5119 | 8191 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Minimum charge | 1 | 10 | 22 | 28 | 28 | 87 | 146 | 146 | 146 | 146 | \(>555\) | \(>555\) |

The Fermat packet alone needs charge at least 2 since its gain is
greater than \(4/3\) and its seed ratio exceeds 1. Three other
packets are therefore impossible at \(w=34\), leaving
\(\tau(m)\le3\). At \(e=556\), the mandatory core charge from
79 gives \(w\le555\). The nine cheapest leaves already cost
more than 555, leaving \(\tau(m)\le9\).

For the last possibility \(\tau(m)=9\), choose the eight distinct
least leaves of the non-Fermat packets and tabulate possible
subtotals \(J\) of their charges with no dyadic carry. A partial set
of \(k\) packets has gain product at most \(939/640\), so its
normalized gain is at most \((939/640)(1+2^{-80})^k\).
The Fermat and core forests share the path caps for the remaining
leaves after paying for their fixed components. Write \(L\) for
the product of those caps, with the fresh-leaf cap counted once.
The disjointness of ordinary labels permits both forests combined
to use at most \(L\). In the Fermat forest delete \(r,3\). In the
core forest delete \(313,157,79\), which is a full core terminal
component. All other leaves of the resulting forests are ordinary
leaves of the original forests.

The Fermat charge \(k\) and the subtotal \(J\) must therefore
satisfy
\[
 \frac43<R_k\le K_B L,\qquad
 \frac{2}{R_{J+k}}\le K_C L,\qquad
 \frac{2}{R_J}\le K_B K_C L,
\]
where \(K_B=(4/3)(1+1/32769)(1+2^{-80})\) and
\(K_C=(320/313)(1+5^{-556})\). The last inequality uses no carry
and assigns the remaining leaf pool only once. The exact replay
finds 116 subtotal states and rejects every one.
[Source](check_q5_binary_packet_count.py) · [Output](q5-binary-packet-count.out)

## Closing the composite odd part at charge 34

All 14 projected low core cuts already contain leaves 79, 127 and
199. The mandatory binary leaf set is \(\{7,19,31,499\}\). The
eligible binary leaves through 512 after forbidding the three core
leaves are exactly these four. Assign them to the proposed binary
packets. For each packet use the gain floor from its assigned
leaves and the gain ceiling from their refined paths and the
fresh-leaf cap. The Fermat packet also gets the two-vertex
component gain interval above. Compare each interval with
\([R_j/(1+2^{-8192}),R_j/(1-2^{-8192})]\) and apply no carry.
[Mandatory leaves and projected core cuts](q5-frontier-paths.md)

For three total packets the only surviving assignment gives charge
11 to the Fermat packet with leaf 19, charge 1 to a packet with
leaf 7, and charge 22 to a packet with leaves 31 and 499. Enumerate
the complete eligible subtrees of labels at most \(2^{14}\).
The proposed charge-1 packet must use 7 and avoid the other three
mandatory binary leaves as well as the core leaves. For this
one packet, any root of the cut has exact gain
\(2^B5^j/p\) from its forced subtree, and total cut charge is at
most the packet charge. Choose disjoint leaf masks, then upper
bound the omitted gain by paths from selected frontier roots
and fresh leaves. The maximal cut gain even with the remaining
paths allowed is too small. This rules out the sole three-packet
assignment and hence all composite \(m\).

In the two-packet case the same calculation removes the first
three of four assignments. The remaining one assigns leaves 7
and 19 to the Fermat packet of charge 12, and leaves 31 and 499
to the packet of charge 22. Its existence remains open.
[Source](check_q5_w34_odd_part.py) · [Output](q5-w34-odd-part.out)
