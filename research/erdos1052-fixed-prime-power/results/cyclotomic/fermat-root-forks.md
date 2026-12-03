# Large forks below charged Fermat roots

Fix a core \(3^e\) and a pure binary Fermat branch \(a=2^t\), with \(t\ge2\). The ordinary forest rooted at \(F_t=2^{2^t}+1\) has unique ordinary suppliers. Each Fermat root \(r\) has \(\operatorname{ord}_r(2)=2^{t+1}\). Since \(r\equiv1\pmod8\), the square-residue criterion for 2 then forces \(r\equiv1\pmod{2^{t+2}}\). In particular \(v_2(r+1)=1\). A root is called charged if \(3\mid r+1\). At least one root is charged since \(F_t\equiv2\pmod3\).

## Squared congruence for the stripped terminal product

Put \(L=2^{t+1}\), write the distinct roots as \(r_i=1+2L h_i\), and set \(U=\prod_i(r_i+1)/2\). Thus \(U=3^J B\), where \(J\) is the total root charge and \(B\) is the product of their distinct ordinary child primes. If \(E_j\) is the \(j\)-th elementary symmetric function of the integers \(h_i\), the exact relation \(\prod_i r_i=2^{2^t}+1\) gives
\[
 U-1=2^{2^t-1}-\sum_{j\ge2}(2^{j-1}-1)L^j E_j .
\]
This follows by expanding \(\prod_i(1+Lh_i)\) and eliminating \(L E_1\) using half the expansion of \(\prod_i(1+2Lh_i)-1\). In particular \(3^J B\equiv1\pmod{2^{2t+2}}\) for \(t\ge4\), strengthening the congruence modulo \(2^{t+1}\) obtained separately at each root. The number \(\nu\) of odd \(h_i\) is even since \(E_1\) is even. For \(t\ge4\), \(v_2(U-1)=2t+2\) exactly when \(\nu\equiv2\pmod4\), since \(E_2\equiv\binom\nu2\pmod2\).

## A stationary segment forces a condition on its odd denominator

Fix a cutoff \(Y\ge3\) and a sequence of putative witnesses with \(t\to\infty\). Suppose there is a charged Fermat root in each witness whose component has no vertex with two ordinary children greater than \(Y\). Follow the unique child above \(Y\) as long as it exists, beginning at that root. Other ordinary children along the path are called side children. They are at most \(Y\), and no ordinary side prime can occur twice anywhere along the path.

At the root, let \(j_0>0\) be its charge and let \(D_0\) be the product of its side children. A high child \(p_1\) exists for large \(t\), since otherwise \(r+1=2\cdot3^{j_0}D_0\) would be bounded. The root congruence gives
\[
 p_1\equiv \frac1{3^{j_0}D_0}\pmod{2^{t+1}}.
\]
At a subsequent high vertex \(p\) with congruence \(p\equiv N/M\pmod{2^h}\) in reduced form, the initial inequalities \(0<N<M\) persist. If \(h>v_2(N+M)\), its 2-adic shift valuation is exactly \(k=v_2(N+M)\). Writing \(j=v_3(p+1)\) and \(D\) for the product of its side children, its high child satisfies
\[
 p_{\mathrm{child}}\equiv
 \frac{(N+M)/2^k}{M3^jD}\pmod{2^{h-k}}.
\]
The numerator before reduction is positive and less than \(M\), and coprime to \(M\). Thus reduction cannot remove a prime already in the denominator. The factor 3 remains, and the other prime factors of the denominator are distinct side primes at most \(Y\).

At any fixed depth, a diagonal subsequence fixes the earlier values of \(j\) and \(D\). The congruence then fixes \(k\), since the remaining bit precision tends to infinity. The next high child must exist and tend to infinity, because the current vertex tends to infinity while all the recorded divisors are bounded. This proves that arbitrarily deep high vertices stabilize in their side-factor data, even if the actual finite path lengths vary. There are at most \(e\) positive charges and at most \(\pi(Y)\) side primes in the entire stabilized data. After the last such attachment, the reduced odd denominator \(M\) is fixed and is divisible by 3. No assumption on the location of non-root charges is needed.

On this stationary segment the numerator moves by
\[
 N\longmapsto \operatorname{oddpart}(N+M).
\]
On the least positive unit representatives modulo \(M\), multiplication by \(2^{-1}\) sends an even integer \(u\) to \(u/2\), and an odd integer \(u\) to \((u+M)/2\). The displayed move is its first return to an odd representative. Hence one full cycle has total binary span \(d=\operatorname{ord}_M(2)\), since the representative is a unit. Over one cycle the exact upward recurrence on the actual primes is
\[
 p_{\mathrm{top}}=2^d p_{\mathrm{bottom}}-C,
 \qquad C=\frac{N(2^d-1)}M.
\]
To see the coefficient identity, compose the exact steps \(p_{\mathrm{parent}}=2^k p_{\mathrm{child}}-1\). Their affine map fixes the rational state \(N/M\), which occurs at both ends of a full cycle.

If \(\lambda\mid M\) is prime and \(\lambda\nmid C\), each completed cycle moves the descending prime by the same nonzero translation modulo \(\lambda\), since \(2^d\equiv1\pmod\lambda\). Among \(\lambda\) consecutive cycle endpoints one is divisible by \(\lambda\). The primes at these finitely many depths tend to infinity, so that endpoint is composite. Since \(\gcd(N,M)=1\), any stationary denominator of the putative unary continuation must therefore satisfy
\[
 M\operatorname{rad}(M)\mid 2^{\operatorname{ord}_M(2)}-1.
\]

## Orders force a Wieferich side prime

Let \(\lambda^b\parallel M\). If \(\lambda\) is non-Wieferich to base 2, the order modulo \(\lambda^b\) is \(\operatorname{ord}_\lambda(2)\lambda^{b-1}\), by lifting the exponent. The preceding divisibility requires \(v_\lambda(d)\ge b\). Since \(d\) is the least common multiple of the prime-power orders, some other prime \(p\mid M\) must have \(\lambda\mid\operatorname{ord}_p(2)\). In particular \(p>\lambda\). Iterating from any non-Wieferich divisor therefore produces an increasing chain of primes in \(M\) which ends at a Wieferich divisor. This applies starting at 3. In particular the largest divisor of \(M\) is a Wieferich side prime.

For comparison, if there are no side attachments or subsequent charges, \(M=3^{j_0}\). The return map visits every odd unit because 2 has full order modulo \(3^{j_0}\). For odd \(j_0\), \(N=1\) has even shift valuation. For \(j_0=2\), the state \(N=7\) has valuation 4, and for even \(j_0\ge4\), the state \(N=11\) has valuation 2. Thus a stationary chain of uncharged vertices also contradicts parity of the pure binary shifts. For \(j_0=1,2,3,4\), the forced shift lists up to the first even shift are \((2)\), \((1,1,4)\), \((2)\), and \((1,1,1,3,2)\), respectively. The case \(j_0=1\) is the previously used unary cut.

## Consequence for the three pure Fermat branches

Dorais and Klyve's published census below \(6.7\cdot10^{15}\) leaves only 1093 and 3511 as possible Wieferich side primes. Take \(Y=6\cdot10^{15}\). In the three cores \(3^{11},3^{13},3^{19}\), ordinary 7 is in the fixed core, so ordinary 13 is also unavailable in the Fermat packet because its shift would supply that 7 again. Exponent \(3^{11}\) has mandatory binary-side 19 for sufficiently large \(t\), supplying 5, by the [filtered gap checks](q3-charge-bounds.md). For \(3^{13}\) and \(3^{19}\) ordinary 5 is already in the fixed core. In every case 3511 is unavailable, since \(3511+1=8\cdot439\) and \(439+1=8\cdot5\cdot11\) would supply 5 again.

The only possible Wieferich endpoint of the increasing dependency chain from 3 is therefore 1093. But \(\operatorname{ord}_{1093}(2)=364=2^2\cdot7\cdot13\). An odd last predecessor of 1093 in that chain would be 7 or 13, both unavailable. The order follows by testing the exponent 364 and the quotients by its prime factors 2, 7 and 13, which give residues \(1\), \(1092\), \(27\) and \(121\), respectively. Thus for all sufficiently large \(t\), **every charged Fermat root in any witness in these three pure branches has a descendant, possibly the root itself, with two distinct ordinary children above \(6\cdot10^{15}\)**. The same compactness argument bounds the depth of a first such fork uniformly in \(t\) for each fixed core and cutoff. Indeed unbounded fork depth with \(t\to\infty\) would give the same diagonal unary continuation. The numeric cutoff uses the published Wieferich census, while the order obstruction is algebraic. [Dorais and Klyve, *A Wieferich Prime Search up to \(6.7\times10^{15}\)*](https://cs.uwaterloo.ca/journals/JIS/VOL14/Klyve/klyve3.html)

If the stabilized forest has finitely many leaves, there is a further dichotomy. Follow a charged root that tends to infinity, then follow a unique escaping child whenever its other children stabilize. If this process never reaches a vertex with at least two escaping children, every fixed child along the resulting descending path is a terminal in the stabilized forest. Its ordinary supplier on the path tends to infinity, and a fixed supplier cannot coexist with that supply. Distinct fixed children are distinct terminals. A forest with finitely many leaves has finitely many terminals, by selecting a different leaf below each terminal. Thus only finitely many side primes can occur and the stationary argument applies again. In these three cores, the denominator must then include a further Wieferich prime beyond the two in the published census. This dichotomy allows a fork at finite depth with both children escaping, and does not assume that those two branches stabilize to infinite tails.

## A branch count from stable residues

In the stabilized pure tails, all sufficiently high uncharged pure vertices are 1 modulo 3, so their gaps are odd. Modulo 5 they eventually stay at 1 with gaps \(1\pmod4\), or at 3 with gaps \(3\pmod4\), by the [two-class transition table](parallel-ray-obstructions.md). Mark one fixed prime on each of finitely many distinct tails of the latter type. Each marked prime is 7 modulo 8, since a gap \(3\pmod4\) is at least 3. In every sufficiently late finite witness, follow the path of a mark upward until a vertex with at least two ordinary children or a charged nonterminal vertex. Before that stop, all vertices stay 3 modulo 5 and 7 modulo 8. A sole-child Fermat root cannot be the endpoint of such a path, even if charged, since its shift would require \(3^j\cdot7\equiv1\pmod8\).

Distinct marked paths enter a given first mixed stop through distinct ordinary children. An intersection earlier would have a mixed stop at the intersection. A marked start cannot lie on another marked path before either stops, as both fixed endpoints and all intermediate vertices would then stabilize and the two tails would coincide. A charged nonterminal with only one ordinary child accounts for at most one mark. At a mixed Fermat root whose charge is odd, at least one child is not the incoming branch of a mark, since a product of marked children is \(\pm1\pmod8\) and cannot cancel the odd power of 3 in the root shift.

Consequently, if there are \(m_3\) marked tails, and \(H\) denotes the number of charged nonterminal vertices of the finite witness above all irrelevant small vertices, then
\[
m_3\le H+\sum_{r\text{ mixed}}d(r)-B
\le H+2(L_0-R_0)-B .
\]
Here \(d(r)\) counts ordinary children, \(B\) counts mixed Fermat roots with odd charge, and \(L_0,R_0\) count ordinary leaves and Fermat roots in the whole binary packet. One may simply count all charged nonterminal vertices in \(H\), or the ones above a threshold below every mark. The last inequality uses \(d\le2(d-1)\) for mixed vertices and the forest identity \(\sum_{r\text{ mixed}}(d(r)-1)=L_0-R_0\).

There is a complementary restriction on a pure uncharged suffix ending at a Fermat root. A unit gap raises \(v_2(p-1)\) by one, and any larger pure gap resets it to one. Thus if a pure suffix contains such a reset, its last \(t+1\) gaps are units. In a unit-gap run of length \(h\) from \(p_0\), the primes are \(1+2^j(p_0-1)\). The order modulo \(p_0\) forces \(p_0\ge h+2\) to prevent a later composite. For every odd prime \(\lambda\le h+1\) with 2 primitive modulo \(\lambda\), the run traverses every power of 2 modulo \(\lambda\); primality then forces \(p_0\equiv1\pmod\lambda\). In particular \(r-1\) is divisible by \(2^{t+2}\) times the product of such primes up to \(t+2\) for a final run of length at least \(t+1\). These constraints leave general pure Fermat witnesses open.

[An explicit threshold](../scouting/fermat-fork-effective.md) avoids
diagonalization by bounding dyadic precision spent on each stationary
segment and on all intervening side attachments.

[Terminal residue bounds](fermat-terminal-star.md) also force a
large nonleaf child directly at each charged root, with explicit
cutoffs and heights, independently of the root's degree.
