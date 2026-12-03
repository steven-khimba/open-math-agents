# Width-free charge caps at high binary 2-adic height

Fix \(q\ne3\). A supplier forest has ordinary prime labels, unique ordinary suppliers, at most \(w\) copies of the repeated prime \(q\), and isolated ordinary \(3\). Let \(p_1<p_2<\cdots\) be the candidate charged labels defined below. Its ordinary gain is at most
\[
 C_q(w)=
 \frac43\frac{64}{51}\frac{256}{243}\frac{64}{63}
 \left(1-\frac{8}{3(2^{13}-2)}\right)^{-1}
 \prod_{i=1}^{w}\frac{p_i+1}{p_i-1}.
 \tag{1}
\]
This covers arbitrary width, depth, and forks. It applies to a finite packet after deleting its binary supplier of ordinary \(3\), as well as to a limit with isolated \(3\).

## Neutral path caps including all forks

Cover the ordinary vertices by upward paths from every neutral leaf and every charged vertex. Each path stops just before the next charged vertex, if there is one. This covers every ordinary prime by descending to a charged vertex or a neutral leaf, then following the unique path up. A vertex occurring on several paths only increases the gain bound. Because the next label from \(p\) is at least \(2p-1\), a path starting at \(p\) has gain at most \((p+1)/(p-1)\) by telescoping the slowest growth.

The isolated vertex \(3\) contributes \(4/3\), and all other ordinary labels are \(1\bmod3\). Along an uncharged unary step the local shift exponent is therefore odd. An uncharged fork has multiplier at least \(14\) relative to any one child because an additional ordinary child is at least \(7\).

For the neutral leaf \(7\), the first uncharged supplier can be \(13\). If it is different, it is at least \(55\), giving the cap \((8/7)(56/54)<64/51\). After \(13\), the unit successor \(25\) is composite, so the next uncharged step, if it exists, has label at least \(103\). This gives
\[
 (8/7)(14/13)(104/102)=64/51.
\]
For \(31\), the first uncharged supplier can be \(61\). Alternatively it is at least \(247\), giving \((32/31)(248/246)<256/243\). After \(61\), the unit successor \(121\) is composite, so the next uncharged step has label at least \(487\). The path gain is at most
\[
 (32/31)(62/61)(488/486)=256/243.
\]
No assumptions about the actual first suppliers are needed. A path can end early, and a fork is covered by the same comparisons.

The next possible neutral leaf is \(127\), with cap \(64/63\). The remaining Mersenne exponents are distinct odd integers at least \(13\), since a prime exponent of this kind cannot be \(11\) as \(2^{11}-1=23\cdot89\). Their caps have increments at most \(2/(2^k-2)\). The sum of those increments is at most \(8/[3(2^{13}-2)]\), by a geometric comparison on odd \(k\). The reciprocal of one minus that sum bounds the product of those caps. This gives the neutral part of (1).

## Eligible charged starts

A charged label \(p\) is an odd prime with \(p\equiv-1\bmod q\) and \(p\equiv1\bmod3\). Factor \(p+1\), remove its factors \(2\) and \(q\), and recurse into its remaining prime factors. Every such ordinary factor must occur once, must be \(1\bmod3\), and must have a valid descendant closure. The closures of different children must be disjoint, or one ordinary prime would be supplied twice. These are necessary tests even when the closure contains more charged vertices or forks. They define the candidate list used in (1). The replay does not require the candidates chosen for different charged starts to be mutually compatible, which only enlarges the bound.

Every actual charged vertex passes these tests. There are at most \(w\) distinct charged vertices, since each spends at least one copy of \(q\), and \((p+1)/(p-1)\) decreases in \(p\). This proves the product factor of (1).

## Finite witnesses, with no hypothesis of isolated 3 before deletion

Let the binary exponent be \(a=2^t m\), with \(m\) odd and \(t\ge2\). Assume \(q\) does not divide the binary seed \(2^a+1\), and the binary packet spends exactly \(w\) copies of \(q\). If its gain lane is \(R_w=q^w/2^{\lfloor\log_2(q^w)\rfloor}\), its ordinary gain is \(R_w/(1+2^{-a})\). For all replayed inequalities \(R_w>C_q(w)\), we have \(R_w>1+2^{-a}\); since the packet gain must lie strictly between 1 and 2, the displayed normalization is the only possible dyadic scaling.

The seed is \(2\bmod3\). It has a unique prime divisor \(r\equiv2\bmod3\) because each such prime supplies ordinary \(3\), and ordinary suppliers are unique. As \(q\) is absent from the seed, \(r\) is an ordinary terminal of the binary packet. The order of 2 modulo \(r\) has 2-valuation \(t+1\), so \(r\ge2^{t+1}+1\). Deleting \(r\) leaves a downward-closed packet with isolated \(3\) and charge at most \(w\). Its gain is at least
\[
 \frac{R_w}{(1+2^{-2^t})(1+1/(2^{t+1}+1))}.
 \tag{2}
\]
Whenever (2) exceeds (1), the entire binary branch is impossible at that height and every greater height with \(q\) absent from the seed. This proof allows every odd part \(m\); in particular it applies to pure Fermat heights. The condition \(q\nmid 2^a+1\) excludes at most one possible height for each fixed \(q\), which is left outside this comparison.

## Exact replay

The [replay](check_isolated_three_charge_cap.py) factors the forced shifts by trial division and checks every eligible charged label up to the 180th candidate for each of the six bases. It then uses exact rational comparisons. The [full output](isolated-three-charge-cap.out) gives 109 pairs \((q,w)\) with a finite height cutoff.

| \(q\) | Number of excluded height lanes with \(1\le w\le180\) | Examples \((w,\text{first excluded }t)\) |
|---:|---:|:---|
| 11 | 9 | \((13,5),(37,4),(148,4)\) |
| 17 | 16 | \((11,4),(22,6),(102,6)\) |
| 19 | 12 | \((4,4),(24,10),(141,7)\) |
| 23 | 24 | \((19,3),(63,3),(168,3)\) |
| 41 | 24 | \((25,4),(67,3),(165,3)\) |
| 53 | 24 | \((26,4),(37,4),(48,4),(129,4)\) |

In the \(v_2(a)=1\) residual branch, ordinary \(3\) can instead stay with the ordinary terminal \(5\) throughout. The height cutoff above concerns \(t\ge2\) and does not apply to that residual case.
