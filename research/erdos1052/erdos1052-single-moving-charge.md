# A single moving charged seed root forces a prime odd index

Fix the binary transfer \(D>1\). Consider a sequence of putative unitary perfect numbers with binary exponent \(a\to\infty\), on which exactly one charged simple seed root tends to infinity and all other charged simple seed roots are fixed. Here a seed root is charged when its full simple descendant tree supplies some repeated prime, even if the root's own successor has no repeated factor. After passing to a subsequence, either \(a\) is a power of two or \(a=k\ell\) for one fixed power of two \(k\) and a growing odd prime \(\ell\). The statement places no bound on terminals or on branching.

## Localization outside the fixed layers

Write \(a=km\) and use the [charged-layer determination theorem](erdos1052-charged-layer-determination.md). Every direct repeated valuation can be held fixed on a subsequence. If \(k\to\infty\), no fixed prime can remain in the seed, which forces the initial layer to be charged: its pure abundance would be at least \(2^{k+1}/(2^k+1)\), contrary to the [uniform pure-forest gap below two](erdos1052-terminal-prime-bounds.md#a-strict-abundance-gap-for-pure-forests). Thus the sole charged root is in the initial layer, and the least common multiple of the charged layer indices is \(1\), giving \(m=1\).

Otherwise hold \(k\) fixed. Since \(\Omega(m)\le\Omega(D)\), there is a subsequence on which the bounded prime powers in \(m\) have a fixed product \(s\) and all other prime divisors grow, with fixed multiplicities. Only the single moving charged root can charge a layer whose index grows, since each fixed charged root and each direct repeated factor have bounded layer indices. Every prime-power layer at a growing prime is charged, by the [pure negative-layer exclusions](erdos1052-charged-layer-determination.md#a-uniform-multiplicity-budget-in-the-odd-binary-exponent). Thus there is exactly one growing prime \(\ell\), it has exponent one, and \(m=s\ell\); the moving charged root occurs in its layer \(d=\ell\).

For each prime \(r\mid s\), layer \(d=r\ell\) would be positive and pure. At \(k=1\) every noninitial layer is charged; at \(k\ge4\) [every positive layer is charged](erdos1052-pure-prime-square.md#positive-layers-must-spend-transfer-at-even-reduced-exponent). If \(k=2\), the same positive-layer result excludes \(r^2\ell\) whenever \(r^2\mid s\). Each remaining positive pure \(r\ell\) layer must contain simple \(3\): its abundance is at least \(8/5\), whereas the [pure cap omitting simple \(3\)](erdos1052-pure-prime-square.md#every-noninitial-layer-at-k1-spends-transfer) is \(1.319\). Distinct layers cannot both contain simple \(3\). Consequently the only case with \(s>1\) is \(k=2,\ s=r\) a fixed odd prime, with \(r\ell\) a pure positive layer. Also \(5\) is repeated: otherwise its initial simple seed row would supply \(3\), preventing simple \(3\) in the \(r\ell\) layer.

## Split seed factors for the positive mixed layer

For odd \(c\), write \(S_c^\pm=2^c\pm2^{(c+1)/2}+1\), and put \(T_c^\pm=S_c^\pm/2^c\). Write \(\chi(c)=1\) at \(c\equiv1,7\bmod8\) and \(-1\) at \(c\equiv3,5\bmod8\). The [coprime signed Sophie Germain factors](erdos1052-pure-prime-square.md#the-split-seed-excludes-all-other-pure-negative-layers-at-k2), each divided by \(2^{\varphi(r\ell)}\), are
\[
H_\sigma=\frac{T_{r\ell}^{\sigma}\,T_1^{\sigma\chi(r\ell)}}
               {T_r^{\sigma\chi(\ell)}\,T_\ell^{\sigma\chi(r)}} .
\]
Each gives a disjoint pure subforest, whose abundance is an integer power of two divided by its \(H_\sigma\). Name the sign with \(T_1^-=1/2\) the small factor and the sign with \(T_1^+=5/2\) the large factor. Their limits are \(1/(2T_r^{-\chi(r)})\) and \(5/(2T_r^{\chi(r)})\), respectively. The total pure mixed-layer abundance is
\[
2\exp(-g_{r\ell})\longrightarrow (8/5)(1+4^{-r}).
\]

If \(\chi(r)=1\), then \(r\ge7\), and the small normalized factor has limit strictly between \(1/2\) and \(1\), while the large factor has limit strictly between \(2\) and \(4\). Their minimal dyadic numerators are \(1\) and \(4\). Their combined abundance therefore eventually exceeds two, since its lower bound tends to \((16/5)T_r^-T_r^+=(16/5)(1+4^{-r})\).

If \(\chi(r)=-1\), the small factor has limit strictly between \(1/4\) and \(1/2\). Its only possible dyadic numerator is \(1/2\), as numerator \(1\) would give abundance exceeding two. So its subforest abundance tends to
\[
T_r^+=1+\frac1x+\frac1{2x^2},\qquad x=2^B,\quad B=(r-1)/2.
\tag{1}
\]
For \(r\ge5\), this limit is strictly below \(1+1/(x-1)\) and its normalized logarithm \(x\log T_r^+\) is strictly between \(1-1/x\) and \(1\). These strict bounds also hold for the actual subforest abundance for all sufficiently large \(\ell\). Thus every vertex in this subforest exceeds \(x\).

If \(r\equiv3\bmod8\) and \(r>3\), \(B\) is odd and \(x\ge32\). A Mersenne terminal exceeding \(x\) has exponent at least \(B+2\), and the terminal-path log bounds give total normalized log abundance at most \(2x/(3(x-1))<1-1/x\). For \(r\equiv5\bmod8\), \(B\equiv2\bmod4\). At \(r=5,13\), the [exact replay](erdos1052-single-moving-charge.py) gives uncapped pure gaps about \(41/32,8321/8192\), respectively, after omitting 3 and 5. The subforest omits 3 because all rows exceed \(x\ge4\), and omits 5 since that prime is repeated. For \(r\ge29\) the [first-scale profile bounds](erdos1052-pure-prime-square.md#what-the-first-dyadic-scales-must-contain) apply to the normalized log window above, because \(B\ge14\). The same replay tests \(B\equiv2\bmod4\) through horizon 12 using all auxiliary primes below 8000 of order dividing 1260. It leaves \(B\equiv430,1150,1258\bmod1260\), which all make \(2B+1=r\) a multiple of \(3\). This rules out every \(r>3\).

## The last mixed layer and a terminal collision

Now \(r=3\). The large normalized factor of the pure mixed layer is exactly
\[
H_+=4\, T_{3\ell}^{-\chi(\ell)}/T_\ell^{\chi(\ell)}.
\]
If \(\chi(\ell)=-1\) then \(H_+>4\) for large \(\ell\). Its subforest would have a dyadic numerator at least \(8\), making its abundance tend to at least two, while the entire mixed layer tends to \(13/8\). Thus \(\chi(\ell)=1\). The large-factor subforest then has dyadic numerator \(4\) and abundance \(T_\ell^+/T_{3\ell}^-\). With \(B=(\ell-1)/2\) and \(x=2^B\), it has normalized log abundance \(1+O(x^{-2})\); this follows by expanding \(\log(1+t+t^2/2)=t+O(t^3)\) at \(t=1/x\) and using \(T_{3\ell}^-=1-1/(2x^3)+1/(8x^6)\).

Any pure forest with this normalization has every vertex \(>x\) for large \(x\): a row \(p\le x-1\) would itself have normalized log abundance at least \(1+1/(2x)\). If \(B\) were odd, the sum of the terminal-path bounds again gives \(2x/(3(x-1))\), impossible. Thus \(B\) is even. If the terminal \(2x-1\) were absent, all remaining terminal exponents would be at least \(B+3\), giving total normalized log abundance at most \(x/(3(x-1))\). Therefore this signed mixed subforest contains the terminal \(2x-1\).

In the distinct layer \(d=\ell\) at \(k=2\), the two normalized Sophie Germain factors are \((2/5)T_\ell^+\) and \(2T_\ell^-\), since \(\chi(\ell)=1\). Only one side can carry transfer, because there is exactly one growing charged root and both sign factors have only primitive roots at order \(4\ell\) for large prime \(\ell\). Indeed, a prime factor of \(F_\ell=(4^\ell+1)/5\) that is not primitive would have to be \(5\), which occurs only when \(\ell=5\) by LTE.

If the minus side were pure, its dyadic numerator would be \(2\) and its abundance \(1/T_\ell^-\). Its normalized log is also \(1+O(x^{-2})\), so the same argument forces terminal \(2x-1\) again, in a disjoint layer. If the plus side were pure, its dyadic numerator would be \(1/2\), so its abundance tends to \(5/4\). Together with the pure mixed-layer abundance tending to \(13/8\), this makes the total binary abundance eventually exceed two, since \((5/4)(13/8)=65/32>2\). Both alternatives are impossible. Thus \(s=1\) in the fixed-\(k\) case.
