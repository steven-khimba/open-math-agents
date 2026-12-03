# Small prime factors of the binary odd part in R1

In Hargrave's residual case R1 with \(q\in\{11,17,19,23,41,53\}\) and \(a=2m\), every prime factor of \(m\) other than 3 is at least 1979. In particular \(a\ge3958\) throughout R1. This also applies to the low-charge cases in which the [packet argument](r1-aurifeuillean-charge.md) forces prime \(m\): \(q=17\) with \(w=22,31\), and \(q=53\) with \(w=26,37,48\).

Hargrave's independent exponent sieve gives \(a\ge562\), \(9\nmid m\), and restricts all prime factors \(\ell\ne3\) of \(m\) to \(\ell\ge281\) with \(\ell\equiv1,3\pmod8\). Hence \(m\) has at least one such prime factor. For each of these \(\ell\), the quotient \(m/\ell\) is odd, so \(4^\ell+1\) divides \(4^m+1\) and its ordinary closure must be contained in the binary forest. Thus it suffices to find a supplier collision in the smaller seed. The [exact replay](r1-prime-m-check.py) excludes every one of the 116 permitted primes from 281 through 1978 and checks the prime census by trial division. [Hargrave, Theorem H and independent verification report](https://doi.org/10.5281/zenodo.24709184)

Since \(5\mid4^\ell+1\), ordinary prime 5 belongs to the binary side and already supplies 3. Every further ordinary prime is therefore 1 modulo 3 and is not 4 modulo 5. For prime \(\ell\), every seed prime \(p>5\) has \(\operatorname{ord}_p(2)=4\ell\): the order divides \(4\ell\), does not divide \(2\ell\), and cannot be 4 because that would give \(p=5\). In particular, \(p\equiv1\pmod{4\ell}\) and hence \(p\notin\{11,17,19,23,41,53\}\) in the range considered.

Every divisor of \((4^\ell+1)/5\) must therefore be 1 modulo 3. The replay verifies exact divisibility and the conflicting residue for 27 explicit divisors. Twenty-three come from the Cunningham data archived with Hargrave, three were found by Pollard \(p-1\), and one by ECM. This test makes no primality assumption on those divisors.

For 86 prime exponents, the [chain certificates](r1-prime-m-chains.txt) give a double supply. The order constraint restricted the discovery search to \(p\equiv1\pmod{4\ell}\). The replay independently trial-proves every chain prime, verifies \(p\mid4^\ell+1\) at every listed root, and verifies each ordinary shift divisibility. It checks that the terminal duplicate is supplied by two distinct expressions. These chains contain none of the six possible repeated primes. At \(\ell=601\), use the common initial chain \(7213\to3607\) and continue to \(11\to3\), or to \(41\to3\) if \(q=11\).

The remaining two exponents have explicit certificates. At \(\ell=443\), the trial-proven prime 773339215189 divides the seed and is 4 modulo 5. At \(\ell=283\), set \(t=2^{141}\) and let \(P=(2t^2-2t+1)/5\), the divided Aurifeuillean factor. The identity

\[
 P-1=\frac{2(t-2)(t+1)}5
\]

provides a full prime factorization from much smaller factors. The replay verifies that factorization by multiplication and trial division and checks Pocklington witnesses for \(P\). The prime \(P\) supplies ordinary 449, whose shift supplies a second copy of 5.

## Terminal restrictions for the 17 and 53 packets

For \(q\in\{17,53\}\), every ordinary vertex \(p\) is 1 modulo 3 after the removal of the fixed \(\{3,5\}\) cluster. Write its shift as \(p+1=2^b q^j D\), with \(D\) a product of ordinary children. Since \(q\equiv-1\pmod3\) and \(D\equiv1\pmod3\), one has \(b+j\) odd. A seed root is 1 modulo 4, so it has \(b=1\) and even \(j\). A charged root thus has \(q^2\mid p+1\). The divided Aurifeuillean factor is 5 modulo 8, and the untouched factor is 1 modulo 8. Therefore the divided packet has an odd number of roots that are 5 modulo 8. For each such root, its shift has an odd number of ordinary children that are 3 modulo 4, because \(D\equiv3\pmod4\) and both repeated primes are 1 modulo 4.

The same shift relation sharpens local path bounds. If \(p\) has an ordinary supplier \(r\), then \(r=2p-1\) or \(r\ge8p-1\). Indeed, with just \(p\) as the odd factor, the valuations 1 and at least 3 are the allowed odd valuations. With a distinct extra ordinary factor or with \(q\) present, the multiplier of \(p\) is larger than 8. One can thus bound any continuation of a path starting at \(p\) by

\[
 \frac{p+1}{p}\max\left\{\frac{8p}{8p-2},\ \text{cap on a path starting at }2p-1\right\},
\]

omitting the second term when \(2p-1\) is a certified composite or otherwise impossible. At the end of a chosen finite depth use the original geometric cap \((p+1)/(p-1)\). Testing six levels at the cutoff \(10^6\) reduces the number of surviving prefixes but leaves disjoint prefixes for all six low-charge pairs. That calculation alone does not close an unbounded branch.
