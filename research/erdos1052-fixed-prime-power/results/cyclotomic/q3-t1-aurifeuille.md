# Aurifeuillean charge bounds for the core \(3^e\) when \(v_2(a)=1\)

Write \(a=2m\), \(m\) odd. The Fermat seed 5 belongs to the ordinary forest and supplies one copy of 3. Every non-3 prime \(\ell\mid m\) is at least 19, and \(v_3(m)\le1\). Indeed, 5 cannot divide \(m\) by lifting at 5. For \(\ell=7,11,13,17\), the respective seed factors and ordinary shift paths are

\[
 29\to5,\qquad397\to199\to5,\qquad157\to79\to5,\qquad26317\to13159\to5.
\]

Each duplicates the existing supply of 5. For \(9\mid m\), the seed \(4^9+1\) contains 109, whose shift likewise supplies 5. These assertions are exact divisibility and primality checks in the replay.

For odd \(n\), define

\[
 L_\sigma(n)=2^n+1+\sigma 2^{(n+1)/2},\qquad \sigma\in\{-1,1\}.
\]

Then \(L_-(n)L_+(n)=4^n+1\) and the two factors are coprime because their difference is a power of 2. For each distinct odd prime \(\ell\ge19\) dividing \(m\), the two factors at \(n=\ell\) yield disjoint subpackets after stripping the one factor of 5. Distinct primes \(\ell\) have no overlapping seed factors after this stripping since \(\gcd(4^\ell+1,4^{\ell'}+1)=5\). Ordinary supplier uniqueness makes their forests disjoint as well.

We use the abundance caps \(B=6679429120/5013362101\) and the single-source bound \(28/25\) from [q3-charge-bounds.md](q3-charge-bounds.md). In a packet with one charge outside the Fermat packet, 5 is unavailable. The charge source \(p\equiv2\pmod3\) is at least 11, and its individual upward path has cap at most \(28/25\), as the cases \(p=11,23\), or \(p\ge29\) show. The path cap proof does not depend on whether the source is internal or a seed prime. A source at a seed has no upward continuation. The other paths have Mersenne starts and aggregate cap \(B\), truncating any path when it reaches the charge source already counted separately. Thus any one-charge packet outside the Fermat packet has gain at most \(28B/25\).

## Each first packet spends at least four units across the two factors

Put \(Y=2^{(\ell-1)/2}\), \(x=1/Y\), and \(c_\sigma(Y)=1+\sigma x+x^2/2\). The normalized factor is \(L_\sigma(\ell)/2^\ell=c_\sigma(Y)\). For \(\ell\ge19\), put \(\delta=2^{-9}+2^{-19}\), so the normalization lies in \([1-\delta,1+\delta]\). For the factor divided by 5 use the same normalized error after first multiplying by 5.

If one charge were spent, the unique dyadic scaling in the allowed abundance range would be \(3/2\) for the untouched factor, or \(15/8\) for the divided factor. Both require gain at least \((3/2)/(1+\delta)>28B/25\). Thus a nonneutral subpacket spends at least two units.

A neutral divided factor would have gain in

\[
 \left[\frac{5/4}{1+\delta_+},\frac{5/4}{1-\delta}\right],
 \qquad \delta_+=2^{-11}+2^{-23}.
\]

The lower endpoint uses the fact that the divided plus factor occurs only when \(\ell\equiv1,7\pmod8\), so its prime exponent is at least 23 in the range considered. The divided minus factor has abundance above \(5/4\).

That interval is excluded by a 3-free Mersenne path argument. Without 7 the cap is \(45/41\). If 7 is present but 13 is absent, its next parent is at least 97 since 55 is composite and a mixed multiplier is at least 14. Even allowing every other Mersenne start the cap is \((8/7)(98/96)(256/243)(512/507)(12285/12281)\). If 13 is present, 31 is excluded by \((16/13)(32/31)\) exceeding the upper endpoint. Without 103, the next parent after 13 is at least 493 because 415 is composite and an extra ordinary factor is at least 19. This gives cap \((16/13)(494/492)(512/507)(12285/12281)\). If 103 is present, 127 is excluded by \((16/13)(104/103)(128/127)\) exceeding the upper endpoint. The next parent above 103 is at least 823 since 205 is composite, giving cap \((16/13)(104/103)(824/822)(12285/12281)\). All the stated caps are below the lower endpoint. This is the same resource exclusion used for the normalized \(A=2\) packet.

A neutral untouched plus factor would have gain \(2/c_+(Y)\ge 2/(1+\delta)>B\). The untouched minus factor occurs when \(\ell\equiv1,7\pmod8\). For class 7 its seed is \(2\pmod3\), already forcing a charge. For class 1, set \(A=(\ell-1)/2\), an even integer. A neutral gain would be \(2Y^2/L_-(\ell)\), so each ordinary prime has \(p\ge1/(\rho-1)=Y-(Y-1)/(2Y-1)>Y-1\). Each is above a Mersenne start, and as \(A\) is even the smallest possible Mersenne start is \(2Y-1\). The seed \(L_-(\ell)=2Y^2-2Y+1<(2Y-1)^2\) has only one potential ordinary prime factor. A branching ordinary vertex is also impossible because its two children have product at least \((2Y-1)^2\), larger than any vertex in the packet. It follows that the seed itself must be prime and the forest is one chain. Starting from the seed \(1+2Y(Y-1)\) and taking the odd part of each shift forces every vertex \(p_i=1+2^i(Y-1)\) for \(1\le i\le A+1\).

That ladder always has a composite vertex for even \(A\ge4\). If \(A=u m'\) with \(u\) a power of 2 and odd \(m'\ge3\), then \(2^u+1\mid p_{2u-1}\), by substituting \(Y\equiv-1\). If \(A=2^s\) and odd \(s\ge3\), then \(7\mid p_1\). If even \(s\ge4\), then \(A\equiv4\pmod{12}\) and \(13\mid p_5\). For \(A=4\), \(p_3=121\). None of these divisors equals the vertex. This excludes the last possibility for neutrality. Both first subpackets therefore spend at least two units each.

## Each additional prime power costs at least two units

Fix \(j\ge2\) and \(n=\ell^{j-1}\). Modulo \(L_\sigma(n)\), put \(z=2^n\), so \(z^2=-1\) and \(2^{(n+1)/2}=-\sigma(z+1)\). Let \(s_\ell=1\) if \(\ell\equiv1,7\pmod8\) and \(s_\ell=-1\) if \(\ell\equiv3,5\pmod8\). In the ring with \(z^2=-1\),

\[
 z^\ell+1=s_\ell(z+1)z^{(\ell-1)/2}.
\]

It follows that \(L_\sigma(n)\mid L_{\sigma s_\ell}(n\ell)\). The two quotients thus split the full packet \((4^{n\ell}+1)/(4^n+1)\), and neither has a factor 5 by lifting at 5. Together with the first factors, all these quotients divide the original seed. Their mutual coprimality within a solution also follows from the required squarefreeness outside 3. Across different primes \(\ell\), the same gcd argument applies to the complete powers.

The normalization relative to \(2^{n(\ell-1)}\) is \(c_{\sigma s_\ell}(Y')/c_\sigma(Y)\), where \(Y=2^{(n-1)/2}\) and \(Y'=2^{(n\ell-1)/2}>Y^\ell\). A one-charge gain would have lane \(3/2\) and be at least \((3/2)(1-\delta)/(1+\delta)>28B/25\). The quotient with \(\sigma=-1\) is normalized strictly above 1: the denominator \(c_-(Y)<1\), and even if the numerator has sign minus, \(c_-(Y')>c_-(Y)\). A neutral gain therefore has lane 2 and exceeds \(B\). This positive quotient spends at least two units. No neutrality exclusion for the negative quotient is required.

If \(w_A\) denotes the total charge of the \(2^a+1\) side and \(h_\ell=v_\ell(m)\), we conclude

\[
 w_A\ge 1+\sum_{\ell\mid m,\ell\ne3}(2h_\ell+2),\qquad v_3(m)\le1.
\]

## Consequence for \(e=11\)

Here \(w_A=8\) and the core contains ordinary 7. Thus \(3\nmid m\), since 13 would be a seed prime and also supply 7. The charge bound gives \(m=1\) or \(m=\ell^h\) with \(\ell\ge19\) and \(h\le2\). The Fermat packet has gain \(6/5\), and the A-side gain is \((6561/4096)/(1+2^{-a})\). For the divided-by-5 first factor, charge 2 would have lane \(45/32\), which when multiplied by \(6/5\) and divided by \(1+\delta\) already exceeds the entire A-side gain. Its charge is therefore at least 3.

If \(h=2\), the budget forces charges \(1,3,2,2\): one in the Fermat packet, three in the divided-by-5 first factor, and two each in the untouched first factor and the positive second-level quotient. When \(\ell\ge129\) is prime, \(Y\ge2^{65}\). Writing \(x=1/Y\), the normalization and its reciprocal for each of the two charge-2 packets are at most \(1+2x\le1+2^{-64}\), since \(|c_\sigma(Y)-1|\le x+x^2/2\) and \(|c_\tau(Y')-1|\le x^2\). Thus the [charge-2 checker](q3-e11-charge2-check.py) forces both packets to use 47, a contradiction. Hence \(h=1\) for all \(\ell\ge129\).

For \(h=1\), the divided and untouched factors share the seven charge units left after 5. Their combined gain is below \(10935/8192\). The possible pairs of charges, with the divided factor first, are \((3,4)\) and \((5,2)\); the other pairs force the divided factor or the untouched factor to exceed the entire remaining gain. For \(\ell\ge129\), the untouched gain is within \(2^{-60}\) of its lane (respectively \(81/64\) or \(9/8\)). The independently replayed `e11` packet-gap searches exclude these one-sided intervals for both signs of the normalization correction, with 5 forbidden and respective charge caps 4 and 2. This bounds the remaining primes by 127. The finite replay excludes all 24 primes between 19 and 127 by supplier collisions. It extracts the chains from Hargrave's archived `proofs/tables/status_2_z3.json` and uses fresh Pocklington witnesses for every large prime in those chains. The replay verifies the seed divisibility, each shift divisibility, and a duplicate supply of the ordinary prime 5. The remaining \(m=1\) would give A-side seed 5 and closure \(\{5\}\), which spends one unit instead of the required eight. Thus the entire \(t=1,e=11\) branch is impossible.

The number-theoretic and rational checks in this note are replayed by `python3 q3-t1-aurifeuille-check.py`. The large-\(\ell\) final step also uses the [separately packaged packet-gap checker](../scouting/e11-fermat/README.md).
