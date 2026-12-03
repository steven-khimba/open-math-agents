# Aurifeuillean charge bounds for the core \(5^e\) with \(v_2(e)=1\)

Suppose \(e\ge6\), \(v_2(e)=1\), and the fixed-core balance holds for \(a\ge5\). In this range the existing [supplier restrictions](q5-odd-exponents.md) give \(a=2m\), \(m\) odd and \(5\nmid m\), and put the unique ordinary supplier \(s\) of 3 in \(\{11,23,29,47,59\}\). The core forces the ordinary chain \(13\to7\), with gain \(16/13\). Write \(w_A\) for the total 5-charge from the binary-seed side.

Every prime \(\ell\mid m\) is at least 19 and is \(1\) or \(3\pmod8\). For the congruence, split \(4^\ell+1=L_-(\ell)L_+(\ell)\) with \(L_\sigma(n)=2^n+1+\sigma2^{(n+1)/2}\), and strip the one copy of 5. For \(\ell\equiv5,7\pmod8\), both ordinary factors are \(2\pmod3\) and force separate suppliers of 3. The possible smaller prime 3 would duplicate core prime 13. For 11 the seed has 2113 whose shift supplies core prime 7. For 17 it has 26317 which supplies 13159, whose shift again supplies 7. These divisibility checks are exact.

For each \(\ell^{h_\ell}\parallel m\), select both first-level Aurifeuillean packets after stripping 5, and one packet at every subsequent level \(2\le j\le h_\ell\). The latter is the positive normalized quotient of the two quotients described in the [Aurifeuillean split](q3-t1-aurifeuille.md). In detail, for \(n=\ell^{j-1}\), let \(s_\ell\) be 1 for \(\ell\equiv1,7\pmod8\) and \(-1\) for \(\ell\equiv3,5\pmod8\). Choose \(L_{-s_\ell}(n\ell)/L_-(n)\), whose ratio to \(2^{n(\ell-1)}\) is strictly greater than 1. All selected seeds are 5-free, divide the binary seed collectively, and have disjoint ordinary support by supplier uniqueness. The remaining factor 5 contributes one unit of charge by itself. The number of selected packets is

\[
 K=\sum_{\ell\mid m}(h_\ell+1)=\Omega(m)+\omega(m).
\]

Let \(\epsilon=1\) if one of these packets contains ordinary 3, and \(\epsilon=0\) if 3 is in the core or another packet. Every packet under consideration has a normalization factor \(G\) in \([1/T,T]\), where

\[
 \delta=2^{-9}+2^{-19},\qquad T=\frac{1+\delta}{1-\delta}.
\]

This follows from \(L_\sigma(n)/2^n=1+\sigma/Y+1/(2Y^2)\) with \(Y=2^{(n-1)/2}\ge2^9\). The stripped first seed is normalized by \(2^\ell/5\); all other reference seed sizes are powers of 2. Thus for a packet of charge \(v\), define its adjusted charge \(j=v+1\) if it is the stripped first factor, and \(j=v\) otherwise. Its gain is a dyadic scaling of \(5^j/G\).

## Required adjusted charges

Every selected packet has positive charge. For a stripped first factor, a neutral gain would be near \(5/4\). This exceeds the gain allowed for any packet without 3, as proved below, and is smaller than the gain \(4/3\) required if 3 is present. For an untouched first plus factor or a positive later quotient, neutrality would require gain near 2, exceeding the gain allowed in the presence of the disjoint core chain. An untouched first minus factor cannot be neutral if it contains 3 because its neutral gain is near 1. If it lacks 3, the same large-prime and ladder argument used for the untouched minus factor [in the Aurifeuillean split](q3-t1-aurifeuille.md) excludes neutrality. In that case \(\ell\equiv1\pmod8\), so \(A=(\ell-1)/2\) is even. Each prime would be at least \(2^{A+1}-1\), the seed would be a single prime without any branching, and its forced dyadic ladder contains a composite vertex. The proof uses absence of a charge and absence of 3, independently of whether the repeated prime is 3 or 5.

Every selected packet without 3 has gain at most

\[
 M_s=\frac{39s}{32(s+1)}.
\]

Indeed the combined gain of all such packets is at most \(M_s\), by deleting the disjoint core pair \(\{7,13\}\) and the pair \(\{3,s\}\) from the full required gain below 2. This applies also if 3 lies in the core, because \(s\ne7,13\).

For adjusted charges \(1\le j\le19\), the only dyadic scaling that can give gain in \([1,2)\) is

\[
 R_j=5^j/2^{\lfloor\log_2(5^j)\rfloor}.
\]

The adjacent lower and higher scalings are excluded even after the factor \(T\), as the replay verifies. Testing \(R_j/T\le M_s\) gives these two smallest possible adjusted charges for packets without 3.

| Supplier \(s\) | First \(J_s\) | Second \(J'_s\) |
| ---: | ---: | ---: |
| 11 | 16 | 19 |
| 23 | 10 | 13 |
| 29 | 10 | 13 |
| 47 | 7 | 10 |
| 59 | 7 | 10 |

For every listed supplier, \((R_{J_s}/T)^2>M_s\). Consequently at most one packet can attain the first adjusted charge, and every other selected packet without 3 needs adjusted charge at least \(J'_s\). The exceptional packet, when present, needs adjusted charge at least 2 because its gain is at least \(4/3\), whereas the gain at adjusted charge 1 is at most \((5/4)T\).

## Charge bound

The \(K-\epsilon\) selected packets without 3 consume adjusted charge at least \(J_s+(K-\epsilon-1)J'_s\). Add 2 for the exceptional packet if present, subtract the \(\omega(m)\) first-level adjustments, and add the copy of 5 in the seed. This yields

\[
 \boxed{\quad w_A\ge1-\omega(m)+2\epsilon+J_s+(K-\epsilon-1)J'_s.\quad}
\]

For example, if 3 is outside the selected packets, a single odd prime factor of \(m\) forces \(w_A\ge35\) for \(s=11\), \(w_A\ge23\) for \(s=23,29\), or \(w_A\ge17\) for \(s=47,59\). The bound gives additional restrictions at each fixed \(e\), where the core closure fixes the available \(w_A\). It does not bound the sizes of the odd prime divisors that survive it.

The residue, collision, and lane checks are replayed by `python3 q5-t1-charge-check.py`.
