# Weighted dyadic separation at supplier cuts

A rational packet gain gives an exact congruence for a terminal cut. Keeping terms by their **total** 2-valuation gives stronger separation than treating the entire tail as an arbitrary real error. The same calculation works for independently chosen cuts in several pure rays.

## A finite cut in an arbitrary packet

Suppose an ordinary supplier forest has total gain \(R=a2^\kappa/b\), where \(a,b\) are coprime odd positive integers and \(\kappa\in\mathbb Z\). Let \(F\) be a finite downward-closed set with gain strictly below \(R\). Write \(P=\prod_i p_i\) for the product of its terminal primes, meaning the vertices without a supplier in \(F\). Let \(B_F\) be the sum of shift 2-valuations and \(w_F\) the total \(q\)-charge in \(F\). Exact cancellation gives \(\rho(F)=2^{B_F}q^{w_F}/P\). When \(\beta=B_F-\kappa\ge0\), the defect
\[
 D=aP-bq^{w_F}2^\beta
\]
is a positive integer. Put \(v_i=p_i+1\) and \(m_i=v_2(v_i)\). For any integer \(1\le H\le\beta\), expand \(P=\prod_i(-1+v_i)\) and retain only terms of total 2-valuation less than \(H\). Thus
\[
 D\equiv a\sum_{\substack{U\subseteq\{1,\ldots,k\}\\
                          \sum_{i\in U}m_i<H}}
             (-1)^{k-|U|}\prod_{i\in U}v_i
 \pmod{2^H}. \tag{1}
\]
The least positive residue of the right side is a lower bound for \(D\). If the residue is zero, the least positive representative is \(2^H\).

The real upper bound is
\[
 D=aP\bigl(1-\rho(F)/R\bigr)\le aP\log(R/\rho(F)).
\]
For example, if all omitted vertices exceed \(Y=2^x\) and the packet has at most \(e\) total charge, the [uniform path-cover bound](limit-abundance.txt) gives \(\log(R/\rho(F))\le2(x+e+1)/(2^x-1)\). This estimate includes all omitted leaves, without an upper bound on how many new Mersenne leaves appear. Combining it with (1) gives a finite cut test for arbitrary terminal widths.

## Asynchronous cuts in pure rays

For ray \(i\), let \(p_i\) be its prime endpoint at mark \(s_i\) and \(s_i'\) its next mark. Its normalized endpoint \(p_i2^{-s_i}\) decreases strictly to the mantissa \(\lambda_i\). If \(\prod_i\lambda_i=A2^{-\kappa}/B\) for coprime positive integers \(A,B\), \(B\) odd, then the positive defect is
\[
 D=B\prod_i p_i-A2^{\sum_i s_i-\kappa}.
\]
It satisfies (1) with \(a=B\) and \(\beta=\sum_i s_i-\kappa\). The error bound on each ray is \(0<p_i2^{-s_i}-\lambda_i\le2^{1-s_i'}\). The difference of the two products is at most the sum of the coordinate errors times the corresponding old cofactors. In particular
\[
 D\le B\sum_i\left(\prod_{j\ne i}p_j\right)2^{1-(s_i'-s_i)}. \tag{2}
\]

Consider a family of independently chosen cuts on a scale \(T\to\infty\) such that
\[
 \frac{\log_2p_i}{T}\to c_i>0,\qquad
 \frac{m_i}{T}\to d_i,\qquad
 \frac{s_i'-s_i}{T}\to g_i .
\]
Choose a real \(h\) below \(\sum_i c_i\), and different from all subset sums of the \(d_i\). The retained subsets in (1), with \(H=\lfloor hT\rfloor\), are eventually those with \(\sum_{i\in U}d_i<h\). Let \(C\) be the largest \(\sum_{i\in U}c_i\) among those subsets. Suppose \(C<h\) and all maximizing subsets have the same sign \(\varepsilon=(-1)^{k-|U|}\). Then their terms dominate with no cancellation, so the truncated integer has sign \(\varepsilon\) and size \(2^{CT+o(T)}\). Its residue is of that size for \(\varepsilon=1\), and is \(2^{hT+o(T)}\) for \(\varepsilon=-1\). Comparing with (2) gives the necessary bound
\[
 \sum_i c_i-\min_i(c_i+g_i)\ \ge\
 \begin{cases}
 C,&\varepsilon=1,\\
 h,&\varepsilon=-1.
 \end{cases} \tag{3}
\]
This test does not require the cuts to advance the same number of shifts on each ray.

For example, consider two rays whose mark scales have \(c_1=1,c_2=2\), with a common successive mark ratio \(\tau\). Their incoming valuation scales are \(d_i=(1-1/\tau)c_i\), and their outgoing gap scales are \(g_i=(\tau-1)c_i\). If \(\tau>2\), choose \(1<h<2(1-1/\tau)\). The only retained sets are the empty set and \(\{1\}\), whose dominant term has negative sign. Letting \(h\) approach \(2(1-1/\tau)\) gives \(3-\tau\ge2(1-1/\tau)\), which forces \(\tau\le2\). The ordinary integer lower bound \(D\ge1\) by itself would give only \(\tau\le3\).

## Synchronized scales

Suppose \(k\) rays have cuts \(s_{i,n}/s_n\to1\), where \(s_{n+1}/s_n\to\tau>1\), and the previous and next cut on each ray are its immediately adjacent marks. Then \(c_i=1\), \(d_i=1-1/\tau\), \(g_i=\tau-1\). For an integer \(2\le j\le k\) with \(j<\tau\), retain the terms of cardinality \(0,\ldots,j-1\) by taking \(h\) to \(j(1-1/\tau)\) from below. Their dominant sign is \((-1)^{k-j+1}\) and their dominant size exponent is \(j-1\). Thus
\[
 \begin{cases}
 \tau\le k-j+1,&k-j+1\text{ even},\\
 \tau^2-(k-j)\tau-j\le0,&k-j+1\text{ odd}.
 \end{cases}
\]
For odd \(k\ge3\), taking \(j=(k+1)/2\) if \(\tau\) exceeds this value yields \(\tau\le(k+1)/2\). For even \(k=2n\ge4\), taking \(j=n+1\) gives \(\tau\le n+1\). If \(n\) is even, taking \(j=n\) sharpens this to \(\tau\le(n+\sqrt{n^2+4n})/2\).

For two rays the stronger bound is \(\tau\le(1+\sqrt5)/2\). To see it, put \(m=\min(m_1,m_2)\). The defect is \(B\bmod2^m\) because both endpoints are \(-1\bmod2^m\). If \(\tau>(1+\sqrt5)/2\), then (2) makes \(D<2^m\) for all sufficiently late cuts. Thus \(D=B\). If \(B>1\), this is impossible because it would require \(B\mid A2^{\sum s_i-\kappa}\). If \(B=1\), the ordinary lower bound \(D\ge1\) first gives \(\tau\le2\). An independent advance of ray \(i\) gives a new positive defect \(2^{s_i'-s_i}D-P/p_i\). With \(D=1\) this excludes \(\tau<2\), since \(P/p_i=2^{s_n+o(s_n)}\). At \(\tau=2\) we would have \(D=1\) at all sufficiently late aligned cuts. For two consecutive such cuts with gaps \(g_1,g_2\), the exact expansion gives \(2^{g_1+g_2}=2^{g_1}p_1+2^{g_2}p_2\). Parity forces equal gaps \(g\), then \(p_1+p_2=2^g\). At the next cut the new endpoints sum to \(2^{2g}-2\), which is not a power of 2 for \(g\ge2\). This contradicts having three consecutive late cuts with \(D=1\).

The bound restricts sparse simultaneous or asynchronous windows. It does not exclude long rays with closely spaced marks, nor does it force a finite terminal width in a forest with infinitely many leaves.

## Long recent repetitions and bounded outgoing gaps

The approximation \(-1\) for an endpoint can be replaced by a rational fixed point of a repeated block. Let a fixed nonempty upward gap block act as \(p\mapsto2^G p-C\), and put \(\alpha=C/(2^G-1)\). This number is in \((0,1]\) and its denominator is odd. After \(j\) consecutive repeats of this block, the prime \(p\) at the cut satisfies
\[
 p-\alpha=2^{jG}(p_{\mathrm{start}}-\alpha).
\]
In particular \(v_2(p-\alpha)\ge jG\). For the unit gap block, \(\alpha=1\).

At a sequence of cuts with a fixed number \(k\) of terminals, fix such rational values \(\alpha_i\) for the corresponding terminals. It suffices to assume \(v_2(p_i-\alpha_i)\ge m_i\); the repeated-block construction is one way to ensure this. Let \(M\) be the product of the fixed odd denominators of the \(\alpha_i\). The odd-denominator congruence now gives
\[
 MD\equiv M a\left(P-\prod_i(p_i-\alpha_i)\right)\pmod{2^H},
 \qquad H\le\min(\beta,\textstyle\sum_i m_i).
\]
With all \(p_i\to\infty\), the quantity in parentheses is positive and is
\[
 \left(\sum_i\alpha_i P/p_i\right)(1+o(1)).
\]
If \(2^H/\sum_i P/p_i\to\infty\), the representative on the right is strictly between zero and \(2^H\). Thus it is a lower bound for \(MD\), giving
\[
 D\ge a\left(\sum_i \alpha_i P/p_i\right)(1+o(1)). \tag{4}
\]

For pure rays there is an exact version of the upper comparison. Put \(\theta_i=p_i-2^{s_i}\lambda_i\), the unread local binary tail. Then
\[
 D=B\left(P-\prod_i(p_i-\theta_i)\right).
\]
If \(\theta_i\le\alpha_i\) for every \(i\) and at least one inequality is strict, this is strictly less than the positive residue that gave (4). It is therefore impossible under the same high-precision hypothesis. An easy sufficient condition is \(2^{1-g_i}\le\alpha_i\) for all outgoing gaps with a strict inequality at one endpoint.

For unit blocks \(\alpha_i=1\), every pure prime ray has \(\theta_i<1\). Equality would require every future gap to be a unit. Starting at a prime \(p\), a permanent unit run has terms \(1+2^j(p-1)\) and the term with \(j=\operatorname{ord}_p(2)\) is a larger multiple of \(p\). Hence for \(k\ge2\) rays of comparable cut logarithms \(\log_2p_i=(1+o(1))s\), it suffices that each has just completed at least \((1-1/k+\epsilon)s\) consecutive unit gaps. In that case \(\beta=ks+o(s)\) and \(H\) can be taken above \((k-1+\epsilon')s\) for some \(\epsilon'>0\). There is no condition on the immediate outgoing gaps.

The same test applies to a packet cut with arbitrary new leaves under an explicit tail assumption. If \(r_i\) is the first omitted supplier of \(p_i\), require \(r_i\ge2^{g_i}p_i-1\), or omit that term when \(p_i\) has no future supplier. Every missing vertex is on an upward chain from one of these suppliers or from a new ordinary leaf. The first class contributes at most \(2/(r_i-1)\) per path to the reciprocal sum. If all new leaves are at least \(Y_{\mathrm{leaf}}\), the second class contributes \(O_e(1/Y_{\mathrm{leaf}})\), since charged leaves number at most \(e\) and the other leaves have distinct Mersenne exponents. Thus \(Y_{\mathrm{leaf}}/\max_i p_i\to\infty\) makes the new-leaf term \(o(\sum_i P/p_i)\) after multiplying by \(P\), regardless of the number of new leaves. With \(2^{1-g_i}\le(1-\epsilon)\alpha_i\) for every terminal having a future supplier, the resulting upper bound for \(D\) contradicts (4).

## Which fixed blocks can repeat for arbitrarily long intervals?

The affine description also puts a restriction on the blocks themselves. Let \(W\) be a primitive fixed gap block, meaning it is not the repetition of a shorter gap block. Suppose it is not the single unit gap. If the total span is \(G\), its fixed point is \(\alpha=N/M=C/(2^G-1)\) in lowest terms, with \(0<\alpha<1\). Its binary expansion is obtained by repeating the \(G\)-bit word of \(C\). The 1 positions in that word are the distinct proper trailing sums of the gaps, including zero. A shorter binary period would repeat those marked positions and hence repeat the gap block itself in shorter blocks. It follows that \(\operatorname{ord}_M(2)=G\).

If an odd prime \(\lambda\mid M\) has \(v_\lambda(2^G-1)=v_\lambda(M)\), then \(\lambda\nmid C\). Over \(\mathbb F_\lambda\), the entire block acts as the nonzero translation \(p\mapsto p-C\), because \(2^G\equiv1\pmod\lambda\). Among any \(\lambda\) successive block endpoints one is divisible by \(\lambda\). Thus at most \(\lambda-2\) consecutive repeats above \(\lambda\) can occur. In particular every single fixed gap \(g>1\) has a uniform bound on the number of consecutive repetitions, since its block constant is 1.

Consequently any primitive non-unit block that occurs in arbitrarily long repetitions in an actual prime ray must satisfy
\[
 M\operatorname{rad}(M)\mid2^{\operatorname{ord}_M(2)}-1.
\]
The largest prime dividing \(M\) must then be Wieferich to base 2, by the [order-dependency argument](fermat-root-forks.md). For example this excludes arbitrarily long repetitions of all primitive non-unit blocks of total span at most 52. The denominator is then less than \(2^{52}\), below the published census threshold, and the only possible Wieferich primes \(1093,3511\) have orders 364 and 1755 for base 2, so neither can divide \(2^G-1\) for \(G\le52\). [Dorais and Klyve, *A Wieferich Prime Search up to \(6.7\times10^{15}\)*](https://cs.uwaterloo.ca/journals/JIS/VOL14/Klyve/klyve3.html)


## Common intervals of repeated words

Suppose a fixed finite library of gap blocks has the following property: after taking primitive roots of all its blocks, each non-unit block has fixed point denominator with no Wieferich prime. The bounded-span library through span 52 is one example. Then a finite family of \(k\ge2\) pure prime rays with rational product cannot have arbitrarily large common bit intervals \([a,b]\), with \(b-a>(1-1/k+\epsilon)b\), on each of which every ray is inside a consecutive run of one library word. The block may differ between rays. Every non-unit run from this library has bounded length, so in these growing common intervals all rays would have unit gaps. At the final common mark, the preceding unit-run lengths satisfy the preceding impossibility criterion.

A version also applies to a library whose non-unit primitive denominators do have Wieferich divisors. Assume the first departure on each ray from the periodic word in its interval is a **delayed** mark. In the binary word this means the first differing bit deletes a mark prescribed by the periodic word. At a cut still following that word, the unread local tail of the ray is then strictly below the unread periodic tail. Indeed deleting a mark of weight \(2^{-j}\) cannot be made up by all the bits of larger index, whose total weight is \(2^{-j}\), and the periodic reference has further marks as well. Choose cuts at the last marks of the common interval, or at the last preceding marks within the fixed maximum block span. Rotate the repeated blocks cyclically to align these cuts with their phases. There are finitely many possible rotations, and each cut still has \((1-1/k+\epsilon)b-O(1)\) bits of preceding repetitions. Its periodic unread tail is exactly the rational fixed point of the rotated block. The comparison \(\theta_i<\alpha_i\) on every ray contradicts (4) and its exact upper comparison. No lower bound is needed on how soon the delayed departures occur.
