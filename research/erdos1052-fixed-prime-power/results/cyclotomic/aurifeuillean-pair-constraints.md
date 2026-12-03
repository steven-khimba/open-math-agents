# Joint constraints on the R1 Aurifeuillean packets

Work in Hargrave's R1 branch with \(a=2\ell\) for prime \(\ell\ge281\), \(\ell\equiv1,3\pmod8\), and \(q\in\{11,17,19,23,41,53\}\). Ordinary 5 is a fixed binary seed and supplies ordinary 3. Consequently, every ordinary prime outside those two has residue 1 modulo 3 and does not have residue 4 modulo 5. All ordinary primes have unique suppliers. We use these conditions from [the R1 reduction](../../references/hargrave-v6.txt) and the [charge decomposition](r1-aurifeuillean-charge.md).

Put \(h=(\ell-1)/2\), \(Y=2^h\), and \(\sigma=(2/\ell)\), the Legendre symbol. The split seeds after removing ordinary 5 are
\[
 S_D=(2Y^2+2\sigma Y+1)/5,\qquad S_U=2Y^2-2\sigma Y+1 .
\]
Here \(D\) labels the divided packet and \(U\) the untouched one. A prime divisor of \(4^\ell+1\) other than 5 has order \(4\ell\) for base 2, which also excludes \(q\) as a seed prime. For every root \(r\mid S_D S_U\), write
\[
 r+1=2q^{j_r}B_r,\qquad q^{j_r}B_r\equiv1\pmod{2\ell}.
\]
The congruence follows from \(r\equiv1\pmod{4\ell}\). Here \(B_r\) is the squarefree product of the ordinary children of \(r\), and \(q\nmid B_r\). Distinct roots have disjoint ordinary child sets, including across the two packets.

## A child product grows at least linearly in the seed exponent

For every witness in this branch, some root in the two packets satisfies \(B_r\ge 2\ell+1\). If any root is uncharged, its \(B_r\) equals \((r+1)/2\ge2\ell+1\). Suppose all roots are charged. The identities
\[
 5S_D+S_U=4Y^2+2,\qquad 5S_D-S_U=4\sigma Y
\]
give \(4(5S_D+S_U-2)=(5S_D-S_U)^2\). Both seeds are \(\pm1\pmod q\), with signs given by the parity of their root counts. The sign pairs \((+,-),(-,+),(-,-)\) make the difference between the two sides \(-28,-60,-48\) respectively. No R1 prime divides one of these differences. Both counts are even, both seeds are \(1\pmod q\), and the difference identity then gives \(Y\equiv\sigma\pmod q\).

Factoring the two differences from 1 gives
\[
 5(S_D-1)=2(Y-\sigma)(Y+2\sigma),\qquad S_U-1=2Y(Y-\sigma).
\]
Since \(q\ne2,3,5\), both differences have valuation \(v_q(Y-\sigma)\). If a packet has a unique least root charge \(j\), expand its factors \(r=-1+2q^{j_r}B_r\). The root count is even, so the first nonzero term after the constant 1 is \(-2q^jB_r\) modulo \(q^{j+1}\). Its valuation is exactly \(j\). If the least charge in either packet repeats, two roots have equal charge. If each least charge is unique, equality of the packet valuations again gives two roots with equal charge, one from each packet. At two such roots \(r,r'\), the child products \(B_r,B_{r'}\) differ, since otherwise the roots coincide. They are congruent modulo \(2\ell\), by their root congruences and \(\gcd(q,2\ell)=1\). One is at least \(2\ell+1\).

In the all-charged case the least charge in each packet is at most \(H_q=v_q(Y-\sigma)\). Also \(\operatorname{ord}_q(2)\mid\ell-1\), and lifting the exponent gives
\[
 H_q=v_q(2^{\operatorname{ord}_q(2)}-1)+v_q(\ell-1),
\]
since \(Y+\sigma\) is a \(q\)-adic unit. When the least charge is unique in both packets, the corresponding child products additionally satisfy \(5B_{r_D}\equiv3B_{r_U}\pmod q\). This follows by expanding both seed products at their common least charge and using
\[
 5(S_D-1)-3(S_U-1)=-4(Y-\sigma)^2.
\]

In fact if \(Y\not\equiv\sigma\pmod q\), the untouched packet always has an uncharged root, so its own child product gives the linear bound. Indeed \(S_U\equiv1\pmod q\) is equivalent to \(Y\equiv\sigma\pmod q\). If \(S_U\equiv-1\pmod q\), then \(Y^2-\sigma Y+1\equiv0\pmod q\). This would give \(Y\) order 6 for \(\sigma=1\) or order 3 for \(\sigma=-1\). Of the six R1 primes, only \(q=19\) has \(\operatorname{ord}_q(2)\) divisible by 3. Its order is 18, so order 6 for \(Y\) requires \(h\) odd, contrary to \(\ell\equiv1\pmod8\). Order 3 requires \(h\) even, contrary to \(\ell\equiv3\pmod8\). Thus the untouched seed is neither 1 nor \(-1\) modulo \(q\) when \(Y\not\equiv\sigma\pmod q\), so its roots cannot all be charged. In particular this applies for every \(\ell\equiv3\pmod8\) at \(q=17,23,41,53\), whose respective orders \(8,11,20,52\) do not permit \(2^h\equiv-1\pmod q\) at odd \(h\).

An independent joint congruence holds modulo \(\ell^2\). Put \(F=(2^{\ell-1}-1)/\ell\) and \(V_i=\prod_{r\mid S_i}(r+1)/2\). Euler's criterion and squaring give \(Y\equiv\sigma(1+\ell F/2)\pmod{\ell^2}\), so \(S_U\equiv1+\ell F\) and \(S_D\equiv1+3\ell F/5\). Expanding the root products modulo \(\ell^2\) gives \(V_i-1\equiv(S_i-1)/2\), hence \(5(V_D-1)\equiv3(V_U-1)\pmod{\ell^2}\).

## Childless roots and separate packet growth

For \(q=11,23\), every root in both packets has at least one ordinary child. A childless root would be \(r=2q^j-1\) with \(j>0\). Since \(q\equiv2\pmod3\) and \(r\equiv1\pmod3\), \(j\) is even. For all \(q\equiv3\pmod4\) and even \(j\), quadratic reciprocity gives
\[
 (q/r)=(r/q)=(-1/q)=-1.
\]
Thus \(\operatorname{ord}_r(q)\) has 2-part equal to the full 2-part of \(r-1\). Lifting the exponent gives \(v_2(r-1)=v_2(q^2-1)+v_2(j)\). Since \(2\equiv q^{-j}\pmod r\), we obtain \(v_2(\operatorname{ord}_r(2))=v_2(q^2-1)\ge3\), whereas the seed order \(4\ell\) has valuation 2. This also shows that a childless root for \(q=19\) requires odd \(j\). Its congruence \(19^j\equiv1\pmod\ell\) then forces \((19/\ell)=1\).

For any fixed \(q\), one packet cannot have both uniformly bounded root count and uniformly bounded individual child products along an unbounded sequence of \(\ell\). Otherwise pass to a subsequence with the number of roots and their ordered child products fixed. The seed factorization is
\[
 c\prod_i(2B_iq^{j_i}-1)=2^\ell+1\pm2^{(\ell+1)/2},
\]
with \(c=5\) or \(1\). Expanding gives a fixed number of terms with fixed coefficients, each variable term a power of \(q\) or 2. Select a minimal zero subsum containing \(2^\ell\), and pass to a subsequence with its term labels fixed. Divide by \(2^\ell\). The nondegenerate S-unit theorem makes the tuple of ratios in this subsum take only finitely many values. Yet a companion term divided by \(2^\ell\) cannot repeat for distinct \(\ell\). For a power of \(q\) this uses multiplicative independence of 2 and \(q\). For a fixed term or the remaining power of 2 it follows from the explicit exponents. For \(q=11,23\) and for \(q=19\) when \((19/\ell)=-1\), bounded child products already imply bounded root count by disjointness and the absence of childless roots. In those lanes each packet separately has unbounded maximum child product as \(\ell\) grows. [Evertse, Schlickewei and Schmidt, *Linear equations in variables which lie in a multiplicative group*](https://annals.math.princeton.edu/2002/155-3/p04)

## A prime seed requires branching at bounded charge

Fix \(q\) and a bound on the total charge in a packet. In the untouched case assume the packet has positive charge, as in the [untouched neutrality exclusion](t1-aurifeuillean-limits.md). If either seed is prime for an unbounded sequence of witnesses, then for all sufficiently large \(\ell\) in the sequence its component contains a vertex with two distinct ordinary children exceeding \(6\cdot10^{15}\).

Suppose a subsequence has no such fork. Each high vertex has at most one high child. Its other children are among a fixed finite set and each occurs only once, so their product, together with the \(q\)-power removed from a shift, is an odd bounded multiplier. At most finitely many steps in any diagonal limit have a nontrivial multiplier. If the high child ever has a reduced nonintegral rational 2-adic limit, its denominator remains nontrivial along further high children. At a state \(N/M\) the exact limiting update is \(\operatorname{oddpart}(N+M)/(ME)\), where \(E\) is the step's odd multiplier and the fraction is reduced. The numerator is coprime to \(M\), so reduction preserves each previous denominator prime. At each fixed depth the shift valuation stabilizes, since \(N/M\ne-1\). The next high child still tends to infinity since the removed factors are bounded. After the last nontrivial multiplier the denominator \(M>1\) is stationary. If the numerator is negative or exceeds \(M\), the map \(N\mapsto\operatorname{oddpart}(N+M)\) enters \(0<N<M\) in finitely many steps. While \(N<-M\) or \(N>M\) its absolute value strictly decreases, and \(-M<N<0\) maps to \(0<N<M\).

The stationary argument for [Fermat-root forks](fermat-root-forks.md) now applies. Primality requires \(M\operatorname{rad}(M)\mid2^{\operatorname{ord}_M(2)}-1\), and the largest prime divisor of \(M\) must be Wieferich to base 2. Every denominator prime is at most the cutoff, since the initial denominators below arise from 5 or the bounded odd multipliers. Of the two Wieferich primes below this cutoff, 3511 supplies 439, which supplies the fixed ordinary 5. The other, 1093, supplies 547, which supplies 137, and \(137+1=2\cdot3\cdot23\) supplies the fixed ordinary 3 for every R1 \(q\). Both collisions violate uniqueness of suppliers. [Dorais and Klyve, *A Wieferich Prime Search up to \(6.7\times10^{15}\)*](https://cs.uwaterloo.ca/journals/JIS/VOL14/Klyve/klyve3.html)

It remains to obtain a nontrivial initial denominator in each prime-seed case.

- The divided prime seed has 2-adic limit \(1/5\). It already gives the required nonintegral state.
- For the untouched prime seed with \(\ell\equiv3\pmod8\), the seed has 2-adic limit 1 and residue 3 modulo 5. If the first two steps have no odd multiplier, their shift valuations are both 1 for large \(\ell\), and the successive residues modulo 5 are \(3,2,4\). The last vertex would supply 5 again. Thus a nontrivial multiplier \(E\) occurs within two steps, and the next high child has 2-adic limit \(1/E\) after fixing that multiplier.
- For the untouched prime seed with \(\ell\equiv1\pmod8\), successive steps without odd multipliers follow \(p_k=1+2^k(Y-1)\), beginning at \(k=h+1\) and descending through \(k=1\). The last term, \(2Y-1\), has a shift that is a power of 2, so the positive packet charge forces the first nontrivial multiplier \(E\) at some \(k\ge2\). That step has valuation 1 and yields the high child \((2^{k-1}Y+1-2^{k-1})/E\). If \(k\) tends to infinity its 2-adic limit is \(1/E\). If \(k\) stabilizes, the limit is \((1-2^{k-1})/E\), in reduced form since a prime dividing both \(E\) and \(1-2^{k-1}\) would also divide the power of 2 \(2^{k-1}Y\). Either way the required denominator appears.

The linear child-product bound is uniform in charge. The branching result concerns prime seeds and bounded packet charge. The general R1 branch with unrestricted charges and factorizations remains open.
