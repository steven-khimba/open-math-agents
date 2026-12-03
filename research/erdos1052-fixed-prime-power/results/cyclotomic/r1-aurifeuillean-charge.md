# Packet charges for the residual cores based on 17 and 53

In Hargrave's residual case R1, write the binary exponent as \(a=2m\) for odd \(m\) and let \(w\) be the total number of copies of the repeated prime \(q\) supplied on the binary side. The [exact replay](r1-aurifeuillean-charge-check.py) proves the following results for \(q=17\) and \(q=53\).

- If \(3\mid m\), then \(w\ge343\) for \(q=17\), and \(w\ge125\) for \(q=53\). In particular, when \(q=17\), the case \(e=256\) requires \(3\nmid m\).
- For \(q=17\), \(w\ge22\) and \(w\ne32\). At \(w=22,31\), the odd part \(m\) must be prime.
- For \(q=53\), \(w\ge26\) and \(w\notin\{30,34,41,45,52,56\}\). At \(w=26,37,48\), the odd part \(m\) must be prime.

The input restrictions are \(a\ge562\), \(9\nmid m\), and all other prime factors \(\ell\mid m\) are \(\ell\ge139\), \(\ell\equiv1,3\pmod8\). In particular there is at least one such \(\ell\). These restrictions are Hargrave's [Theorem H](https://doi.org/10.5281/zenodo.24709184).

## Binary packet decomposition

As \(5\mid4^m+1\), the binary side contains 5 and its child 3, with combined gain \(8/5\). Ordinary supplier uniqueness makes these two vertices unavailable in every other packet. All vertices in such packets are consequently 1 modulo 3 and are not 4 modulo 5. The repeated prime \(q\) is the only permitted odd shift factor outside the ordinary forest. The seed has no factor \(q\). In fact \(\operatorname{ord}_{17}(2)=8\) is incompatible with \(v_2(a)=1\), while \(\operatorname{ord}_{53}(2)=52\) would force \(13\mid m\).

For \(\ell\) as above, put

\[
 L_\sigma(\ell)=2^\ell+1+\sigma2^{(\ell+1)/2},\qquad \sigma\in\{-1,1\}.
\]

Their product is \(4^\ell+1\). Exactly one factor has a factor 5, to the first power. Remove that factor of 5 and call the resulting factor divided, and call the other untouched. Each has a separate forced ordinary closure by supplier uniqueness. For \(\ell\equiv1\pmod8\), \(L_+\) is divided, and for \(\ell\equiv3\pmod8\), \(L_-\) is divided. This follows by reducing the displayed formula modulo 5.

If a packet's seed is \(2^k C/c\), where \(c\) is odd and \(C\) is its normalization, then its ordinary gain is a dyadic multiple of \(cq^j/C\), where \(j\) is its charge. This follows by multiplying its ordinary shifts and canceling its ordinary primes. For the divided and untouched factors \(c=5,1\) respectively, and \(C=L_\sigma(\ell)/2^\ell\) differs from 1 by at most \(\delta=2^{-69}+2^{-139}\). Set \(T=(1+\delta)/(1-\delta)\). For positive \(j\), define

\[
 R_j(q,c)=\frac{cq^j}{2^{\lfloor\log_2(cq^j)\rfloor}}.
\]

On every replayed positive-charge range the exact checks establish \(R_j>T\) and \(R_jT<2\). Since gain lies between 1 and 2, its only possible dyadic multiple is therefore \(R_j/C\), between \(R_j/T\) and \(R_jT\). In particular the gain lies within \(2^{-60}\) of its lane.

The untouched factor cannot be neutral. If normalized above 1 it would require gain near 2, exceeding the total gain available after \(\{3,5\}\). Otherwise it is \(L_-(\ell)\) with \(\ell\equiv1\pmod8\). The [even-\(A\) ladder argument](q3-t1-aurifeuille.md) applies since it uses only the absence of 3, absence of charge, and even \(A=(\ell-1)/2\). The divided factor, if neutral, must have gain at least \((5/4)/T\). This exceeds the whole available gain after \(\{3,5\}\) in each of the examined \(q=53\) lanes and in either core when \(3\mid m\). The one-charge checks below also exclude untouched charge 1 for \(q=17\), and divided charge 1 for \(q=53\).

## Three packets when \(3\mid m\)

Since \(\ell\ge139\), the factors \(5,13,L_-\) and \(L_+\) after one removal of 5, and the extra cyclotomic factor

\[
 M=\Phi_{6\ell}(4)=\frac{4^{2\ell}-4^\ell+1}{13}
\]

occur in the cyclotomic factorization of \(4^{3\ell}+1\). Here 5 is counted only in the first factor, and \(13=\Phi_6(4)\). All the resulting ordinary packets have disjoint closures. In particular 13 supplies 7, so the four ordinary vertices \(\{3,5,7,13\}\) together have gain \(128/65\). The combined gain of all remaining packets is less than \(65/64\).

The normalization of \(M\) relative to \(4^{2\ell}/13\) differs from 1 by less than \(\delta\). Its neutral gain would be near \(13/8\) and is impossible within the available gain. The two Aurifeuillean packets and \(M\) therefore all need positive charge. If their respective charges are \(u,v,j\), one has

\[
 R_u(q,5)R_v(q,1)R_j(q,13) < (65/64)T^3.
\]

The exact replay enumerates every possible triple below the stated charge bounds. The first totals allowed by this necessary inequality are 343 for \(q=17\) and 125 for \(q=53\). These test three simultaneous lanes and are independent of any lower bound on the core's dyadic height.

## Two Aurifeuillean packets and the remaining binary seed

The core-side [enumeration](r1-core-charge.md) has already excluded \(w\le20\) for \(q=17\) and \(w\le22\) for \(q=53\). The normalized binary gain is exactly \(R_w(q,1)\), so the remaining gain after removing \(\{3,5\}\) is below \(R_w(q,1)(5/8)\). For \(q=53\), \(w=24,25\) give \(R_w(q,1)\le8/5\), which is already impossible. In all remaining tabled lanes the exact inequality \(R_w(q,1)(5/8)<(5/4)/T\) excludes divided neutrality. The replay enumerates positive divided and untouched charges with \(u+v\le w\) and

\[
 R_u(q,5)R_v(q,1) < R_w(q,1)(5/8)T^2.
\]

It excludes divided charge 1 for \(q=53\) and untouched charge 1 for \(q=17\) by the single-packet prefix checks. For each of the remaining pairs, the residual charge \(r=w-u-v\) belongs to the ordinary closure of the seed quotient

\[
 \frac{4^m+1}{4^\ell+1} = 4^{m-\ell}\frac{1+4^{-m}}{1+4^{-\ell}}.
\]

Its normalization again lies in \([1/T,T]\). If \(r>0\), the quotient's gain must lie within \(2^{-60}\) of \(R_r(q,1)\). Thus the prefix tests require three disjoint sets: the divided and untouched packet prefixes and, when there is a positive residual charge, the prefix of this quotient. With zero residual charge the test uses an empty third set, which can only admit extra cases.

| \(q\) | \(w\) | Remaining charge pairs \((u,v)\) |
| ---: | ---: | --- |
| 17 | 21, 32 | none |
| 17 | 22 | \((8,14),(10,12)\) |
| 17 | 31 | \((8,23)\) |
| 53 | 23, 30, 34, 41, 45, 52, 56 | none |
| 53 | 26 | \((15,11)\) |
| 53 | 37 | \((26,11)\) |
| 53 | 48 | \((12,36)\) |

For example, at \(q=53,w=23\) the only initial pair is \((12,11)\). Every surviving prefix of each packet contains ordinary prime 211, producing an incompatible double supply. For \(q=17,w=21\), the only two-packet pair with disjoint prefixes is \((8,12)\). The residual charge 1 must realize the excluded lane \(17/16\).

Whenever a tabled lane survives, the two packet charges use the whole budget \(w\), and the three-packet result implies \(3\nmid m\). A second distinct prime \(\ell'\mid m\) would give another untouched nonneutral packet. Also \(\ell^2\mid m\) would provide a nonneutral positive-normalized second-level Aurifeuillean quotient. Indeed the normalized quotient extending \(L_-(\ell)\) is strictly above 1, by the [divisibility and normalization calculation](q3-t1-aurifeuille.md), has no factor 5, and would require near-2 gain if neutral. Thus \(m=\ell\) in each surviving tabled lane.

## Exact finite prefixes and tails

The replay uses smallest prime factors through \(N+1\), with \(N=10^6\), to enumerate ordinary vertices whose shifts factor as \(2^b q^j\) times distinct, earlier, eligible vertices. A finite packet must use each earlier vertex as an ordinary divisor at most once. Enumeration tests this rule and spends the charge \(j\) each time a vertex is added. Every possible actual prefix is therefore generated unless a gain bound safely excludes it.

Above any free vertex the next possible supplier starts an upward path. A path starting at \(p\) contributes at most \((p+1)/(p-1)\), by telescoping the slowest allowed growth \(x\mapsto2x-1\). Use the first eligible remaining supplier at or above the step's cutoff, or use \(N+1\) when no such supplier occurs within the exact range. Every vertex outside a known prefix can be covered by such a path or a path from a vertex with no ordinary children. Repeated counting at merges only increases the cap. A new path above \(N\) with a positive charge spends at least one unit, so a charge budget of \(j\) caps the tail of all such starts by \(((N+2)/N)^j\). A zero-charge new start above \(N\) must be \(2^b-1\) with odd \(b\). Starting at the first possible odd exponent \(h\) with \(2^h-1>N\), their full product of path caps is at most

\[
 \left(1-\frac{8}{3(2^h-2)}\right)^{-1}.
\]

This follows from the geometric sum of \(2/(2^b-2)\) and the elementary inequality \(\prod_i(1+s_i)\le (1-\sum_i s_i)^{-1}\) when the sum is below 1. A backward integer-budget calculation takes the maximum over using or skipping each eligible known start, charging its minimum initial cost. Costs at internal vertices are ignored in this upper bound. The search stops if the current gain reaches the high end of its lane interval or if the cap on every continuation falls below the low end. All comparisons use exact rational numbers.

## Keeping only the prefixes needed for disjointness

The replay can discard an admissible prefix if it properly contains
another admissible prefix from the same lane. Any set disjoint
from the larger prefix is disjoint from the smaller one. This
preserves the result of the finite disjointness query, including
when the other two packets are joined before making the query.

For example, the \(q=53,w=23\) collision test keeps 65 of 457
divided prefixes and three of 14 untouched prefixes. The
mandatory common prime 211 is unchanged. The replay indexes each
prime by a bit set of the remaining prefixes containing it, so
testing whether a pair blocks every candidate needs only the
union of its hit masks. The optimized replay reproduces all the
preceding charge-pair results.
