# Charged layers determine the binary exponent

Let \(n\) be unitary perfect with a nonempty repeated odd core, let \(a=v_2(n)=km\) with \(k\) a power of two and \(m\) odd, and let \(D\) be the odd transfer from the binary group to the repeated bases. For \(d\mid m\), write \(F_d\) for the corresponding [cyclotomic seed factor](erdos1052-compressed-suppliers.md#the-budget-of-a-layer) and \(D_d\) for the layer's transfer. The latter counts direct repeated factors in \(F_d\) and returns from all of its simple descendant components. Thus \(D=\prod_{d\mid m}D_d\). Call layer \(d\) charged if \(D_d>1\). These results use no bound on residual width, number of simple roots, depth, or terminal count.

In this setting \(D>1\), by the [strict-loss identity](erdos1052-compressed-suppliers.md#the-outgoing-valuations-determine-the-2-adic-cost). In the least-common-multiple formulas below, \(r\) ranges over prime divisors of \(D\).

## No distinct solutions at odd-multiple binary exponents

Two solutions with the same repeated odd prime powers cannot have distinct binary exponents \(a<b\) with \(b/a\) an odd integer. For \(a<8\), the [small-exponent certificate](erdos1052-compressed-suppliers.md#exact-searches-on-the-binary-forest) gives only \(90\) with repeated odd part. Inclusion of its seed closure in the larger solution follows from the [odd-multiple comparison](erdos1052-seed-and-mersenne.md#an-odd-multiple-of-the-binary-exponent-forces-a-mersenne-terminal); in particular the larger solution has the same binary transfer \(3\), where the certificate again gives only \(90\). Equivalently, the larger binary forest would add no further repeated output, as all valuations at the repeated core are already full.

For \(a\ge8\), the [prime-multiplier theorem](erdos1052-seed-and-mersenne.md#the-multiplier-in-a-comparable-pair-is-prime) shows that the only possible pair is \(a=k\ell^v,\ b=k\ell^{v+1}\) for an odd prime \(\ell\) and \(v\ge1\). The added layer \(d=\ell^{v+1}\) would have to be pure. This is impossible in each dyadic phase:
- At \(k=1\), [every noninitial layer is charged](erdos1052-pure-prime-square.md#every-noninitial-layer-at-k1-spends-transfer).
- At \(k=2\), [every nonsquarefree negative layer is charged](erdos1052-pure-prime-square.md#the-split-seed-excludes-all-other-pure-negative-layers-at-k2), and \(d=\ell^{v+1}\) is such a layer.
- At \(k\ge4\), the [negative-layer sieve](erdos1052-pure-prime-square.md#replay-and-consequences) requires \(315\mid d/\operatorname{rad}(d)\) for a pure negative layer, whereas \(d/\operatorname{rad}(d)=\ell^v\).

Consequently, the odd parts of the binary exponents realised by solutions with a fixed repeated odd core and a fixed dyadic part \(k\) form a divisibility antichain.

## Exact recovery from charged roots and direct valuations

Let \(L\) be the least common multiple of the charged layer indices. The [charged-layer pruning identity](erdos1052-seed-and-mersenne.md#keeping-only-the-layers-that-supply-repeated-primes) retains the layers with indices dividing \(L\) and gives a unitary perfect number with binary exponent \(kL\), the same repeated odd core, and the same transfer. Since \(L\mid m\), the odd-multiple exclusion forces \(m=L\).

Let \(U\) be the set of simple seed roots whose trees supply at least one repeated-prime factor. For a prime \(p\mid 2^a+1\), write \(t_p=\operatorname{ord}_p(2)/2\); then \(t_p\mid a\) and \(a/t_p\) is odd. If \(p\) is a simple seed root, its valuation in \(2^a+1\) is exactly one, so it belongs to the single layer indexed by \(t_p/k\).

For each prime \(r\mid D\) that divides the seed directly, put \(v_r^0=v_r(2^a+1)>0\) and \(b_r=v_r(2^{t_r}+1)\). Write \(t_r=k d_r\), with \(d_r\) odd. The seed factors containing \(r\) have indices \(d_r r^j\) for \(0\le j\le v_r^0-b_r\). Indeed, for any odd divisor \(d\mid m\), the valuation of \(2^{kd}+1\) is zero if \(d_r\nmid d\) and otherwise is \(b_r+v_r(d/d_r)\) by LTE. This is exactly the sum of the claimed layer contributions over the divisors of \(d\), with \(b_r\) in the first layer and one in each subsequent layer. Hence their index least common multiple, multiplied by \(k\), is \(t_r r^{v_r^0-b_r}\).

Every charged layer has one of these two sources of return. We obtain the exact formula
\[
a=\operatorname{lcm}\bigl(\{t_p:p\in U\}\ \cup\
                 \{t_r r^{v_r^0-b_r}:r\mid D,\ v_r^0>0\}\bigr).
\tag{1}
\]
The arguments share the same dyadic part \(k\), determined by any one of them. In particular for fixed \(D\), put
\[
B(D)=\operatorname{lcm}_{\substack{r\mid D\\ \operatorname{ord}_r(2)\ \mathrm{even}}}
         t_r r^{v_r(D)-b_r},
\tag{2}
\]
omitting terms with \(b_r>v_r(D)\) and taking an empty least common multiple to be \(1\). Then
\[
a\mid\operatorname{lcm}(B(D),\{t_p:p\in U\}),\qquad
a\le B(D)\prod_{p\in U}(p-1)/2.
\tag{3}
\]
Since \(|U|\le\Omega(D)\), when \(a>B(D)\) some charged simple seed root satisfies \(p\ge 1+2(a/B(D))^{1/\Omega(D)}\). If the only moving charged root is \(p\), exact recovery gives \(a=\operatorname{lcm}(a_0,t_p)\) for some fixed \(a_0\) along a subsequence stabilising the other roots and direct valuations. In particular \(a/t_p\mid a_0\), and \(p\ge1+2a/a_0\). These bounds locate the necessary growing roots specifically in components supplying the repeated core.

For fixed \(D>1\), finiteness of complete solutions is therefore equivalent to a bound on the sizes of the *charged simple seed roots*. In the nontrivial direction, (3) bounds \(a\) once those roots are bounded, and the [Lean-checked bounded-exponent theorem](https://lefttosolve.com/p/Erdos1052.erdos_1052.R3.H1) then gives finiteness. This reduction imposes no bounds on the sizes or counts of uncharged roots. For a sequence with \(D\) fixed, the direct valuations and the charged root count can be held fixed on a subsequence. The increasing tuple of charged roots can then be diagonalised so each entry is either fixed or tends to infinity. If the total transfer from the fixed entries and the direct factors is \(D_{\mathrm{fixed}}\), at most \(\Omega(D/D_{\mathrm{fixed}})\) entries can move: the tree and its return at each fixed root are determined by its prime successors and the fixed repeated support, which can be fixed using the [residual enumeration](erdos1052-compressed-suppliers.md#fixing-the-binary-transfer-makes-the-other-groups-finite). Freezing the fixed terms in (1) gives an integer \(a_0\) and a product lower bound \(a/a_0\) for the moving half-orders.

When all transfer is direct, (1) gives the single candidate \(a=B(D)\), provided all primes in \(D\) qualify in (2) and their half-orders share the same dyadic part. This subcase has a bounded binary exponent for every fixed \(D\), regardless of the uncharged simple forest.

## A uniform multiplicity budget in the odd binary exponent

In fact
\[
                         \Omega(m)\le \Omega(D).
\tag{4}
\]
There are \(\Omega(m)\) noninitial prime-power indices \(d\mid m\). The pure-layer results above charge each one, except possibly \(d=3\) when \(k=2\). Suppose this exception occurs. If \(5\mid D\), the initial factor \(5\) spends a direct unit. If \(5\nmid D\) but \(3\mid D\), simple \(5\) spends one unit at \(3\) through \(5+1=6\). Either way an initial unit pays for the exceptional pure layer.

Otherwise \(3,5\nmid D\), so the initial layer contains simple \(5\) and simple \(3\). If \(m\) has another prime divisor \(\ell\ne3\), the mixed index \(3\ell\) has positive cyclotomic error. If it were pure, its abundance would be at least \(8/5\), while it omits simple \(3\) and the [no-3 pure cap](erdos1052-pure-prime-square.md#every-noninitial-layer-at-k1-spends-transfer) is \(1.319\). Thus the mixed index provides the extra unit.

The remaining case is \(m=3^v\). If \(v=1\), then both layers are pure and \(D=1\), impossible for a nonempty repeated core. If \(v\ge2\), the layer \(d=9\) has seed factor
\[
F_9=4^6-4^3+1=4033=37\cdot109.
\]
The prime \(109\) must be repeated, since its simple successor would supply the already supplied simple \(5\). Likewise either \(37\) is repeated, or it supplies \(19\) and that prime must be repeated, since \(19+1=20\). Thus this layer pays at least two units, instead of the single unit already counted for it. In all cases there are at least \(\Omega(m)\) units in \(D\).

Equations (1) and (4) restrict a bounded-transfer escape to incomparable exponents with uniformly bounded odd factor count. They still permit moving charged seed roots and unrestricted simple descendants.

## A separate budget for transfer primes that are two modulo three

Assume \(a\) is odd and \(3\nmid D\). Let \(E=\sum_{r\mid D,\ r\equiv2\bmod3}v_r(D)\). The seed supplies simple \(3\) and no other binary simple row can be \(2\bmod3\), since that row would supply another copy of \(3\). Also \(3\nmid a\), by LTE and the capacity at simple 3. For each noninitial index \(d\mid a\), let
\[
 \epsilon_d=\sum_{r\mid D,\ r\equiv19\bmod24} v_r(F_d)\pmod2.
\]
The layer \(d\) spends at least one unit of \(E\) whenever either of the following holds:

- \(d=\ell^j\) for a prime \(\ell\equiv2\bmod3\);
- \(\epsilon_d\ne\mu(d)^2\).

For the first test, write \(F_d=\prod_{c\mid d}((2^c+1)/3)^{\mu(d/c)}\); the factors of 3 cancel because \(d>1\). For odd \(c\mid a\), \((2^c+1)/3\equiv c\bmod3\), by expanding \((-1+3)^c\bmod9\). The integer product \(\prod_{c\mid d}c^{\mu(d/c)}\) equals \(\ell\) if \(d=\ell^j\), and one otherwise, by comparing prime valuations. Hence \(F_d\equiv2\bmod3\) exactly in the first case. As all its simple seed primes are \(1\bmod3\), at least one direct repeated factor then spends a unit of \(E\).

For the second test, the original signed product gives \(F_d\equiv3^{\mu(d)}\bmod8\), since only \(c=1\) contributes. Every seed prime is \(1\) or \(3\bmod8\), by the quadratic character of 2 and the fact that its order has dyadic part 2. A seed factor \(3\bmod8\) is either a neutral direct factor counted in \(\epsilon_d\), a direct factor \(11\bmod24\) which spends from \(E\), or a simple root. In the last case its dyadic cost is two. Its successor is \(2\bmod3\), so its odd output includes a repeated factor \(2\bmod3\), as the simple children are all \(1\bmod3\). Thus a mismatch with \(\epsilon_d\) spends from \(E\) at the root itself or directly in the seed.

The layers are disjoint, so the count of indices in the union of the two tests is at most \(E\). If both tests apply at an index and the layer has no direct repeated factor \(11\bmod24\), then it spends at least two units: the first requires a direct factor \(17\bmod24\), which contributes no parity change modulo 8, and the second still requires an additional unit.

Write \(r=\omega(a)\). If \(N\) transfer primes \(19\bmod24\) have squarefree half-order \(h=\operatorname{ord}_p(2)/2\) coprime to 6, then \(2^r-1\le E+2N\). Indeed, each such prime can contribute to at most two squarefree indices, \(h\) and \(hp\), by the direct valuation formula above. If no such neutral primes exist, the bound sharpens to
\[
 E\ge 2^r-1+\sum_{\ell\mid a,\ \ell\equiv2\bmod3}\bigl(v_\ell(a)-1\bigr).
\]
In particular, at powers of five there are no direct odd seed factors, and every prime divisor of \(a\) is \(1\bmod6\).

For arbitrary fixed \(D\), choose \(B\ge\max_{p\mid D}p\). If \(s\) of the \(r\) distinct prime divisors of \(a\) exceed \(B\), none of the \(2^{r-s}(2^s-1)\) squarefree indices containing one of those primes can have a direct repeated factor. Each therefore spends from \(E\). The prime-power test also shows that all these large primes are \(1\bmod6\). With \(E=1\), any odd exponent having a prime divisor above \(B\) is consequently a power of one prime \(\ell\equiv1\bmod6\). Its first prime-index layer has exactly one simple seed root \(3\bmod8\), and that root spends the unique residue-two unit. These bounds allow arbitrary branching and terminal counts.
