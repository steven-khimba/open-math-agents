# Ten square exponents excluded in the saturated odd indirect width-nine case

Consider the [saturated indirect branch](erdos1052-width9-odd-origin-saturation-2026-12-10.md) with repeated bases \(p<q\), odd exponent \(e=r^2\) at \(p\), and non-Mersenne \(p\). Here \(r\) is an odd prime. There is one simple baseline prime, which is Mersenne, and the two higher simple primes both supply \(q\).

The higher simple factors give \(q\mid\Phi_{2r}(p)+1\), \(p^r\equiv-p-2\bmod q\), and \(p^{r^2}\equiv p\bmod q\). As \(r\) is odd, this implies

$$
 \Phi_{2r}(p)+1\equiv (p+2)^r+p\equiv0\pmod q.
$$

For fixed \(r\) the integer resultant of the two left-hand polynomials is therefore a multiple of \(q\). If its full factorisation is known, each eligible \(q\) gives finitely many common roots over \(\mathbf F_q\). The representative of each root is the actual candidate \(p\), since \(p<q\). The replay verifies the resultant factorizations, finds the common roots, checks prime \(p\), and tests whether the odd part of \(p+1\) is a single Mersenne prime.

For \(r=3,5,7,11,13,17,19,23,29,31\), only \(r=7,23\) leave a pair, in both cases \((p,q)=(5,17)\). An odd exponent at \(q\) would require a Mersenne base because the sole odd recipient is \(p\). An even exponent has to be a power of two by the primitive-layer count. But the lowest layer \(17^2+1=2\cdot5\cdot29\) would then supply 29, contradicting the single recipient. This excludes all ten square exponents.

Replay from the repository root with SymPy and PARI/GP installed. PARI independently proves primality for the factors above the deterministic 64-bit SymPy range.

    python3 -B experiments/w9_indirect_odd_square_resultants.py

This uses full resultants for ten fixed primes \(r\). The branch with unbounded \(r\), and the other indirect exponent patterns, remain open.
