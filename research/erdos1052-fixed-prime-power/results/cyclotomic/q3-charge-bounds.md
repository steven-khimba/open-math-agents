# Extra cyclotomic packet charges for the core \(3^e\)

Write \(a=2^tm\) with \(m\) odd and \(X=2^{2^t}\). The packets attach to the cyclotomic factors \(F_d=\Phi_{2d}(X)\), \(d\mid m\), and to the core seed \(3^e+1\). Their charge is the number of copies of 3 they supply, with total charge \(e\). Each ordinary prime belongs to one packet, and the product of packet abundances is below 2. A packet with seed \(F_d\), abundance \(\rho_d\), and charge \(v\) satisfies

\[
 F_d\rho_d=2^u3^v.
\]

For \(d>1\), put \(A=2^t d/\operatorname{rad}(d)\) and \(Y=2^A\). The normalized seed \(F_d/2^{2^t\varphi(d)}\) lies between \(1/(1+1/Y)\) and \(1+1/Y\), with the upper or lower side of 1 determined by parity of the number of prime divisors of \(d\). The normalized \(d=1\) seed is \(1+1/X\). These estimates come from the alternating cyclotomic product in [seed-packet-bounds.txt](seed-packet-bounds.txt).

In the following bounds a charged source is an ordinary prime \(p\equiv2\pmod3\), hence \(3\mid p+1\). An uncharged ordinary prime is \(1\pmod3\). After removing charged sources, the remaining primes are covered by paths from Mersenne starts and by paths ascending from the removed sources. One can truncate a Mersenne path at its first charged source and count that source's upward path separately. When all remaining primes are at least 7, a pure upward step between uncharged primes has multiplier 2 or at least 8, since its dyadic exponent is odd. A step with an additional ordinary factor has multiplier at least 14. The generic tail starting at \(r\) has abundance at most \(1+2/(r-1)\). This follows by telescoping the slowest allowed path \(r_i=1+2^i(r-1)\).

Use the following Mersenne path caps, also justified in [e2-large-t-proof.md](e2-large-t-proof.md).

| Start | Cap |
| --- | ---: |
| 7 | \(64/51\) |
| 31 | \(2048/1947\) |
| 127 | \(112/111\) |
| All starts of exponent at least 13 | \(12285/12281\) |

Write \(B=6679429120/5013362101\) for their product and \(B_{\ne7}=B\cdot51/64\). Ordinary Mersenne exponents below 13 are 3, 5 and 7, since 9 is composite and \(2^{11}-1=23\cdot89\).

## The Fermat packet spends at least three units when \(t\ge7\)

The seed \(F_1=X+1\equiv2\pmod3\) contains an odd number of charged source primes, since 3 itself does not divide \(X+1\). If the charge is at most 2, there is exactly one charged source \(r\) in the seed. It obeys \(r\equiv1\pmod{2^{t+1}}\) by the order of 2 modulo \(r\), so \(r\ge257\) at \(t\ge7\). Its abundance cap is therefore \(258/257\). A zero charge is impossible.

For charge 1, the unique possible dyadic scaling of \(3\) is \(3/2\), giving required abundance \((3/2)/(1+1/X)\). The prime \(r\) is the only charged source, so no other source than a Mersenne start remains. The upper bound \((258/257)B\) is smaller than the required abundance.

For charge 2, the unique scaling is \(9/8\), and the required abundance \((9/8)/(1+1/X)<9/8\) excludes 5 and 7. If \(r\) supplies both charges, the upper bound is \((258/257)B_{\ne7}\). Otherwise \(r\) and one internal source \(p\) supply one charge each. For the path above \(p\), a pure next step to an uncharged prime has even dyadic exponent because \(p\equiv2\pmod3\). The seed prime \(r\) is omitted from this path and counted separately. The cases are as follows.

| Internal source | Cap before multiplying by \(258/257\) |
| --- | ---: |
| \(p=11\), 43 absent | \((12/11)(1+2/174)(112/111)(12285/12281)\) |
| \(p=11\), 43 present | \((12/11)(44/43)(1+2/1374)(12285/12281)\) |
| \(p=23\) | \((24/23)(1+2/366)B_{\ne7}\) |
| \(p\ge29\) | \((30/29)(1+2/114)B_{\ne7}\) |

The prime 17 cannot supply one unit because \(17+1=18\). If \(p=11\), then 31 is absent since \((12/11)(32/31)>9/8\). Without 43, the first pure successor is at least 175. Any other child of a mixed successor has a descendant at a different path source and is at least 127, since 5, 7 and 31 are excluded. If 43 is present, also exclude 127 by \((12/11)(44/43)(128/127)>9/8\). The first pure options over 43 are 85 and 343, both composite, giving next prime at least 1375. A mixed successor is larger because another path now starts at least at 8191. If \(p=23\), the first pure option 91 is composite. A mixed successor is larger than 367 because its other child has a Mersenne descendant of at least 31. For \(p\ge29\), either a pure or mixed first step gives at least \(4p-1\).

Every displayed cap, including the case with \(r\) alone, becomes strictly less than \((9/8)/(1+1/65536)\) after multiplying by \(258/257\). This contradicts the required abundance, since \(X\ge65536\) at \(t\ge7\).

## Unit-charge packets use a small ordinary prime

Assume \(t\ge2\) and \(d>1\). The seed \(F_d\) is \(1\pmod3\) because \(X\equiv1\pmod3\) and \(2d\) is divisible by distinct primes. If the packet has charge 1, its single source \(p\equiv2\pmod3\) is therefore internal. The unique lane is \(3/2\), requiring abundance at least \((3/2)/(1+1/16)=24/17\). If \(p=23\), 91 is composite, and a mixed successor has at least \(2\cdot23\cdot7-1=321\), so its path plus all Mersenne paths has cap \(B(24/23)(1+2/320)<24/17\). If \(p\ge29\), the corresponding upper bound is \(B(30/29)(1+2/114)<24/17\). These exclude all sources except 5 and 11.

For \(p=11\), without 43 the next successor is at least 153, and with 43 the next successor above it is at least 601, since 85 and 343 are composite and a mixed successor is at least \(2\cdot43\cdot7-1\). The maximum yields a path cap \(28/25\), so total packet abundance is at most \(28B/25<(3/2)/(1+1/256)\). Thus a unit-charge packet must use 5 whenever \(t\ge3\). Also, for any odd-support packet \(d>1\) at \(t\ge2\), its normalized seed is below 1 and abundance must exceed \(3/2\), excluding source 11 again.

For \(t=1\), every odd-support packet \(d>1\) still has normalized seed below 1. The lane \(3/2\) is the only one in range since the lower adjacent lane has abundance at most \((3/4)(1+1/4)<1\). The required abundance exceeds \(3/2\). The caps above rule out 11 and every larger source, while 5 already lies in the Fermat packet. Thus these packets cannot spend one unit.

## Charge counts and core examples

For \(t\ge7\), let \(N\) be the number of charged \(A\)-side packets \(F_d\). The Fermat packet spends at least three units and at most one other packet spends one unit, since every unit packet must use the same prime 5. Thus the A-side spends at least \(2N\). If the core forest already has 5, it must spend at least \(2N+1\). Write \(w_C\) for the core charge and combine these lower bounds with the budget \(e-w_C\). When \(X\ge3^e\), all squarefree packets charge by the packet bounds, so \(N\ge2^{\omega(m)}\).

For \(e=11\), the core closure is \(\{7,17,67,83,331,661\}\) and spends 3 units. An A-side count \(N=4\) would use all eight remaining units, forcing charges \(3,1,2,2\), with 3 spent in the Fermat packet. The required Fermat and unit-packet gains alone exceed 2 since \((27/16)(3/2)/(1+1/X)^2>2\). Therefore \(N\le3\) and \(\omega(m)\le1\).

For \(e=13\), the core closure \(\{5,7,13,17,19,103,617,398581\}\) spends 4 units and uses 5. The A-side budget is 9; \(N=4\) forces charges \(3,2,2,2\), again giving required product greater than 2. Thus \(\omega(m)\le1\). For \(e=19\), the core closure \(\{5,7,11,13,23,31,131,389,2851,101917\}\) spends 5 units and uses 5, so \(2N+1\le14\). Hence \(\omega(m)\le2\). For all three examples \(t\ge7\) ensures \(X\ge3^e\).

The exact rational inequalities and forced core closures are replayed by `python3 q3-charge-check.py`. The results constrain the number of prime divisors of the odd part and the charges of its packets. They leave unbounded \(t\) and, when allowed, unbounded sizes of those odd primes.

## Two possible small-prime families for a charge-2 packet outside the \(3^{11}\) core

Suppose \(e=11\) and a non-Fermat packet has charge exactly 2. If its normalization parameter \(Y\) is at least \(2^{64}\), that packet necessarily contains one of the following sets:

\[
 \{11,47,127,751\},\qquad \{23,31,47,61,367\}.
\]

In particular it contains 47, and two such packets cannot coexist. The condition \(Y\ge2^{64}\) holds for every \(d>1\) when \(t\ge6\). The proof uses a finite prefix enumeration with an exact tail bound, replayed by `python3 q3-e11-charge2-check.py`.

The only dyadic scaling that can give abundance in \([1,2)\) with charge 2 is \(9/8\). The adjacent lower and higher scalings are \(9/16\) and \(9/4\), and the normalization factor is within multiplication by \(1+2^{-64}\) of 1 in either direction. Consequently the abundance must be between \((9/8)/(1+2^{-64})\) and \((9/8)(1+2^{-64})\).

Enumerate all ordinary vertices up to 20,000 in increasing order. Exclude the six vertices in the core closure and prime 3. For each candidate \(p\), factor \(p+1\) into powers of 2 and 3 and its ordinary children. Those children are strictly smaller than \(p\), must appear in the prefix, and cannot have been supplied by any earlier chosen parent. An ordinary factor with multiplicity greater than one is therefore impossible. The remaining possible choices are generated in increasing order, retaining the current vertices without a known upward parent and the charge spent so far.

If the first unseen prime is at least \(P\), each known vertex whose parent is still unknown contributes at most one continuation path, with its unseen segment having product at most \(1+2/(P-1)\). There is at most one additional start per unspent unit of charge. All other unseen vertices can be covered by paths from unseen Mersenne starts. To see the cover, descend from an unseen vertex through smaller ordinary children until visiting the prefix, reaching a charged vertex, or reaching a vertex whose shift is purely dyadic. A known vertex adjacent to an unseen vertex cannot already have a different known parent. This argument also allows overlapping paths, since counting shared vertices twice only increases an upper bound.

If \(k\) is the smallest odd exponent with \(2^k-1\ge P\), the reciprocal sum of the unseen Mersenne paths is at most

\[
 \sum_{i\ge0}\frac{2}{2^{k+2i}-2}\le\frac{8}{3(2^k-2)}.
\]

Use the reciprocal sum bound \(1/(1-s)\) for their product and multiply by the path caps for the other starts. The resulting bound is monotone as \(P\) increases, so a branch ends whenever its current gain times that tail cap falls below the required lower bound. Branches whose current gain already exceeds the required upper bound also end. The replay visits 109 prefixes and finds 16 cuts consistent with the arithmetic bounds. Five cuts contain the first displayed set and eleven contain the second. This proves the claimed finite alternatives without assuming whether the surviving cuts extend to actual packets.

## Exponent shape for \(e=11\) at \(t\ge7\)

The core seed identity is \((3^{11}+1)\rho_C=2^{13}3^3\), so the A-side supplies eight copies of 3 and its total abundance is \((6561/4096)/(1+2^{-a})\). For a charge \(v\) between 1 and 8, the dyadic lane is \(R_v=3^v/2^{\lfloor\log_2(3^v)\rfloor}\). Every packet has \(Y\ge X\ge2^{128}\), which is more than enough to make this scaling unique for all eight charges. Total A-side dyadic exponent is \(a-12\), so the positive charges satisfy \(\sum_v\lfloor\log_2(3^v)\rfloor=12\). The Fermat packet cannot have charge 3 or 5 because in either case its own abundance would exceed the total A-side allowance. It also cannot have charge below 3 by the earlier argument. The resulting exact list of possible positive-charge patterns, written with the Fermat charge first, is

\[
 (4,4),\quad(4,2,2),\quad(6,2),\quad(7,1),\quad(8).
\]

The pattern \((4,2,2)\) is impossible by the shared prime 47. The pattern \((7,1)\) is also impossible. A unit-charge packet must use 5, and without 7 every Mersenne start is at least 31, for aggregate path cap \(1/(1-(8/3)/30)=45/41\). The path from 5 starts next at least at 19, because its pure step has even dyadic exponent and any extra factor in a mixed step is at least 31. Its product is at most \((6/5)(1+2/18)=4/3\). The combined bound \((45/41)(4/3)\) is below the required gain. Thus the unit-charge packet must also use 7, already in the core closure.

Only \((4,4),(6,2),(8)\) remain. If \(m>1\), all squarefree packets charge and \(m=\ell^h\). At most one non-Fermat packet charges. The already established odd-index exclusions force charge at both \(d=\ell\) and \(d=\ell^3\) for \(\ell\ne5\) and for \(\ell=5\) with odd \(t\). For even \(t\) and \(\ell=5\), charge is forced at both \(d=\ell\) and \(d=\ell^2\). Therefore \(h\le2\), and \(h\le1\) if \(\ell=5\) and \(t\) is even.

## Necessary prime 5 after removing every Fermat seed in the pure \(e=11\) branch

Let \(m=1\) and \(t\ge7\). Let \(P\) be the terminal seed primes of \(F_t=2^{2^t}+1\). Each is \(1\pmod{2^{t+2}}\): the order of 2 modulo \(p\) is \(2^{t+1}\), so \(p\equiv1\pmod8\), and the quadratic-residue criterion for 2 then forces the order to divide \((p-1)/2\). Removing every prime of \(P\) leaves a downward-closed set \(S'\), with total charge at most 7 since at least one seed prime is \(2\pmod3\). The ordinary boundary of this set consists of the ordinary children of the removed primes. They occur without repetition. If \(J=\sum_{p\in P}v_3(p+1)\), it satisfies

\[
 3^J\prod_{r\text{ in the ordinary boundary}}r
 =\prod_{p\in P}\frac{p+1}{2}\equiv1\pmod{2^{t+1}}.
\]

The seed gain is bounded by the reciprocal sum of the removed primes. Since their product is \(F_t<2^{2^t+1}\), their reciprocal sum is at most

\[
 \frac{2^t+1}{(t+2)2^{t+2}}\le\frac{43}{1536}.
\]

Thus the gain of \(S'\) is at least

\[
 \frac{6561}{4096}\frac{1-43/1536}{1+2^{-128}}>1.55.
\]

If \(S'\) omitted 5, its charged source primes would be at least \(11,23,29,41,47,53,59\) in increasing order because 17 belongs to the core. There are at most seven sources, regardless of charge multiplicity. For the first use \(28/25\). For the second use \(20/19\), the maximum of the bound for 23 and the decreasing bound for \(p\ge29\). For the rest use \((p+1)/p\cdot(1+2/(4p-2))\), since the first uncharged pure parent of a source \(p\equiv2\pmod3\) uses an even exponent of 2. A mixed parent is larger. Truncate paths at later charged sources and count those as separate starts. Core prime 7 is unavailable, so every other path begins at a Mersenne prime with aggregate cap \(B_{\ne7}\). Multiplying these caps gives at most \(14731737825280/9900800342169<1.488\), a contradiction. This proves \(5\in S'\) and permits one unit of charge and the gain \(6/5\) to be fixed in any further search.

If the Fermat seed itself is prime, one can also replace a solution at \(a=2^t\) by a solution at \(a'=2^t-1\) with the same core, by deleting that prime and using \(2^{2^t}+2=2(2^{2^t-1}+1)\) in the exact balance. For even \(t\ge7\), that derived exponent is an odd multiple of 3 and is excluded by the separate [odd-exponent argument](../scouting/ODD-MULTIPLES-OF-3.md). For odd \(t\), the charge bound for odd exponents gives \(\Omega(2^t-1)\le7\), and primitive divisors of \(2^d-1\) for odd \(d\mid t\), \(d>1\), then imply \(\tau(t)\le8\). These conclusions leave composite Fermat seeds in the pure branch.

### Filtered exact gaps in the pure \(e=11\) branch

Let \(R=6561/4096\). When removing \(s\) charged terminal vertices from the Fermat seed, the gain of the remaining closed set is strictly below \(R\) and differs from it by less than

\[
 R\left(2^{-2^t}+s\,2^{-(t+2)}\right).
\]

This follows from the exact original gain \(R/(1+2^{-2^t})\), the lower bound on each removed prime, and the inequality \(1-\prod_i(1+x_i)^{-1}\le\sum_i x_i\) for nonnegative \(x_i\). The charge budget decreases by the aggregate charge of the removed vertices.

The same exact [packet-gap search](../scouting/e11-fermat/README.md) gives these narrower checks at target \(R\), with the ordinary core primes excluded throughout.

| Allowed charge | Additional excluded prime | Gap width | Nodes |
| ---: | ---: | ---: | ---: |
| 7 | 5 | \(2^{-24}\) | 1 |
| 7 | 11 | \(2^{-24}\) | 1 |
| 7 | 19 | \(2^{-50}\) | 57,351 |
| 4 | None | \(2^{-50}\) | 337,042 |

For example, the last two rows follow by respectively running

```sh
./packet_gap 11 50 1000000 0 1 0 7 6561 4096 19
./packet_gap 11 50 1000000 0 1 0 4 6561 4096
```

Removing one terminal source leaves cap 7. Since \(2^{-2^t}<2^{-(t+5)}\) for \(t\ge7\), its gain deficit is bounded by \(R(1/32+1/4)2^{-t}<2^{-(t+1)}\). Thus 5 and 11 are mandatory at \(t\ge23\), and 19 is mandatory at \(t\ge49\). The presence of 19 determines the unique supplier of 5.

If the total terminal charge were at least 4, one could remove at most four charged terminal primes with aggregate charge at least 4, leaving cap 4. The gain deficit would be bounded by \(R(1/32+1)2^{-t}<2^{1-t}\), which is at most \(2^{-50}\) for \(t\ge51\). The final search row therefore gives terminal charge at most 3. As the number of Fermat seed primes congruent to \(2\pmod3\) is odd, the remaining possibilities are one such prime with charge 1, 2 or 3, or three such primes each with charge 1. This restriction does not exclude the pure branch.

## Reusing the odd-case gap in the pure Fermat branch

For the (3^{11}) core, the replayed
[J≥1 certificate](../scouting/prime-gap-j1-certificate.zip)
also provides a purely numerical gap below normalized abundance 2
at residual charge at most four, with 5 and 11 included and active.
Its state-space statement does not require the binary exponent to
be odd. The derivation of the state parameters in the odd branch
used one charge on each of 5 and 11, one in the odd seed itself,
and another unit removed from the binary-side forest.

In the pure Fermat branch put (a=2^t) and assume (tge94).
Here 5 and 11 are mandatory by the filtered gaps above, neither
is a terminal vertex, and the even seed itself spends no 3.
The ordinary binary-side budget beyond 5 and 11 is therefore six.
Every terminal prime is at least (2^{t+1}+1), because the order
of 2 modulo it equals (2^{t+1}). If the terminal primes together
spent at least two units, strip one or two of them saving at least
two units. This would create a downward-closed set with spare
charge at most four. The multiplicative loss is at most
((1+2^{-95})^2), so its normalized gain is within (2^{-90})
of 2 after including the binary correction (1+2^{-a}).
The replayed gap excludes this possibility. The Fermat seed is
2 modulo 3, so at least one of its terminal primes is 2 modulo 3.
Thus the total terminal charge is exactly one.

Moreover if a different ordinary vertex (pge2^{95}) spends
any charge, strip its full upward path along with the unique
charged terminal. These deletions preserve closure and do not
remove 5 or 11. The path from (p) loses at most ((p+1)/(p-1))
by telescoping, so the resulting normalized gain is again in
the same excluded interval with spare charge at most four.
Consequently the other charge suppliers are below (2^{95}).
The many-tail possibility for the pure Fermat branch remains.

## The odd part at \(t\ge7\) for \(3^{13}\) and \(3^{19}\)

For either core, put \(n=e-w_C\), so \(n=9\) or \(14\), respectively.
The total A-side gain is \(3^n2^{-L(n)}/(1+2^{-a})\), where
\(L(v)=\lfloor\log_2(3^v)\rfloor\). For each positive charge \(v\le14\),
the only permitted dyadic scaling is \(3^v2^{-L(v)}\).
Indeed the normalized seeds differ multiplicatively from 1 by at most
\(1+2^{-128}\), and both distances of each of the 14 candidate lanes
from the endpoints 1 and 2 exceed \(2^{-128}\) by a direct integer
comparison. The same check applies to the A-side total. Multiplying
all exact packet identities shows that the positive charge list
\((v_1,\ldots,v_s)\) satisfies
\[
  \sum_i v_i=n,\qquad \sum_i L(v_i)=L(n).
\]
Here the product of the normalized factors is \(1+2^{-a}\), since
\(\sum_{d\mid m}\varphi(d)=m\). All packets charge: all positive-sign
ones charge since \(X\ge3^e\), and a neutral negative-sign packet would
require \(e\ge59,048\) by the residue bounds. A single packet cannot
spend 1 or 3 because either lane, even after dividing by \(1+2^{-128}\),
exceeds the entire A-side gain. The Fermat packet spends at least
three, so its charge is at least four.

The resulting unordered partitions are
\[
  n=9:\ (2,7),(9),\qquad
  n=14:\ (2,12),(7,7),(14).
\]
They can be checked by listing the partitions into parts in
\(\{2,4,5,\ldots,n\}\) and keeping exactly those with the indicated sum
of binary logarithm floors. In either case there are at most two
packets, so \(m=1\) or \(m=\ell\) for an odd prime \(\ell\).

For \(e=19\) the partition \((2,12)\) can also be excluded. The core
already uses \(5,7,11,23,31\). A charge-2 packet outside it either has
one charged source at least 17, or two charged sources at least 29 and
41, since 17 alone spends two. As in the preceding path estimates, cut
a path on meeting a second charged source. The first uncharged pure
parent of a charged source \(p\) is at least \(4p-1\), and the same
lower bound holds for a mixed parent. The uncharged path after that
first step has gain at most \(1+2/(4p-2)\). The remaining paths begin
at Mersenne primes of at least 127. Their combined cap is
\(M=(112/111)(12285/12281)\). Both bounds
\[
  M\frac{18}{17}\left(1+\frac{2}{66}\right),\qquad
  M\frac{30}{29}\left(1+\frac{2}{114}\right)
   \frac{42}{41}\left(1+\frac{2}{162}\right)
\]
are strictly below \((9/8)/(1+2^{-128})\), the minimum gain of the
charge-2 packet. Thus the \(3^{19}\) branch has just charge 14
when \(m=1\), or charges 7 and 7 when \(m\) is prime.

The [disjoint-packet replay](q3-high-dyadic-purity.md) excludes every two-packet alternative for \(3^{11}\), \(3^{13}\), and \(3^{19}\) when \(t\ge7\).
