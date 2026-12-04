# A nearly prime binary seed has a primitive giant factor

Write \(2^a+1=p^v S\) with \(p\) an odd prime, \(v\ge1\) and \(S\) a positive odd integer. Fix a constant \(C>0\) and assume \(\log S\le(\log(a+2))^C\). At all sufficiently large \(a\),
\[
 v\ll (1+\log S)\log(a+2),\qquad \operatorname{ord}_p(2)=2a.
\]
Write \(a=2^t m\) with \(m\) odd. Then either \(m=1\), or \(m=\ell\) is a single odd prime and \(2^t\le\log_2 S+O(1)\). Also \(t\ne1\) for large \(a\). In particular when \(a\) is even the giant prime lies in the cost-one high class \(1\bmod 2a\).

The real form
\[
 0<v\log p+\log S-a\log 2=\log(1+2^{-a})<2^{-a}
\]
is nonzero, and \(v\le a+1\). The rational instance of [Matveev's bound](https://www.mathnet.ru/eng/im314) gives
\[
 a\ll (1+\log S)\log p\log(a+2).
\]
If \(S=1\), omit its logarithm. Since \(v\log p\le\log(2^a+1)\), this proves the estimate for \(v\). In particular \(p>2a\) eventually.

The cyclotomic factorisation is
\[
 2^a+1=\prod_{d\mid m}\Phi_{2^{t+1}d}(2).
\]
A prime \(p>2a\) dividing this product is primitive in the layer it divides. Indeed for any divisor prime \(p\) whose order at 2 is smaller than the layer index \(h\), the index is that order times a positive power of \(p\), by the standard Möbius and LTE calculation. It follows that \(p\) lies in exactly one layer, at \(d=d_*\), and that \(p^v\) divides that layer. The uniform estimate \(\log_2\Phi_h(2)=\varphi(h)+O(1)\) follows by bounding the absolute contribution of all \(\log_2(1-2^{-j})\) in its Möbius product. Thus
\[
 a-\log_2 S \le v\log_2 p \le 2^t\varphi(d_*)+O(1).
\]
A proper divisor \(d_*\) of \(m\) is at most \(m/3\), impossible for large \(a\). Hence \(d_*=m\). Every prime \(\ell\mid m\) now satisfies
\[
 \frac a\ell\le a\left(1-\frac{\varphi(m)}m\right)\le\log_2 S+O(1).
\]
Two odd prime factors counted with multiplicity would have product greater than \(a\) for large \(a\). This proves the claimed alternatives for \(m\).

If \(t=1\), then \(m\) is odd and the coprime odd factors of
\[
 2^{2m}+1=(2^m-2^{(m+1)/2}+1)(2^m+2^{(m+1)/2}+1)
\]
differ by a power of two. Both have logarithm \(m+O(1)\). The factor without \(p\) divides \(S\), contradicting the hypothesis. For context on this factorisation, see [Brent's cyclotomic factorisation paper](https://maths-people.anu.edu.au/brent/pub/pub135.html).

When \(S=1\) and \(a>3\), one has \(v=1\). An odd \(v>1\) gives a nontrivial odd factor of \(p^v-1=2^a\). An even \(v\) would make both \(p^{v/2}-1\) and \(p^{v/2}+1\) powers of two, forcing \(p^{v/2}=3\) and \(a=3\). A prime \(2^a+1\) has \(a\) a power of two by the usual odd-factor test on the exponent.

## A repeated unary supplier to a large Fermat factor

Let \(a\ge4\) be a power of two and let \(p\mid 2^a+1\), with
\(p>\max(2^{a/2+1},8)\). A repeated odd row \(q^f\), \(f\ge2\),
cannot have \(q^f+1=2p^n\) for any \(n\ge1\).

If \(f\) is odd, then \((q+1)/2>1\) is a power of \(p\). The odd quotient \((q^f+1)/(q+1)\) would also be a power of \(p\), of exponent \(v_p(f)\) by LTE. But this quotient is greater than \(f\), whereas \(p^{v_p(f)}\le f\).

If \(f\) is even, set \(Y=q^{f/2}\). For \(n>2\), the lemma of [Cohn's *Perfect Pell Powers*](https://doi.org/10.1017/S0017089500031207) gives only the nontrivial case \(Y=239,p=13,n=4\). The order of 2 modulo 13 is 12, so 13 cannot divide a Fermat seed. For \(n=1\), \(Y\) is the odd square root of \(-1\) below \(p\). Writing \(R=2^{a/2}\), the two roots are \(R\) and \(p-R\), and hence \(Y=p-R>p/2>\sqrt{2p}\), a contradiction.

For \(n=2\), \(Y^2-2p^2=-1\), so \(p=P_j\) is a Pell number at odd index \(j\). To check the required dyadic valuation, use \((1+\sqrt2)^m=Q_m+P_m\sqrt2\), where \(Q_m\) is always odd. The doubling identity \(P_{2m}=2P_m Q_m\) and \(P_m\) odd for odd \(m\) give \(v_2(P_m)=v_2(m)\). For odd \(j>1\), putting \(h=(j-1)/2\) and \(k=(j+1)/2\) gives \(P_j-1=2P_{m_0}Q_{m_1}\), where \(m_0\) is the even member of \(\{h,k\}\) and \(m_1\) the odd member. Thus \(v_2(P_j-1)=\max(v_2(j-1),v_2(j+1))\). Since \(2a\mid p-1\), one has \(j\equiv\pm1\bmod 2a\), so \(j\ge2a-1\). This contradicts \(P_j\ge2^{j-1}>2^a+1\).

See the [fixed-support seed payment bound](erdos1052-seed-fixed-support.md) for phase restrictions on the simple successors of primitive seed primes.
