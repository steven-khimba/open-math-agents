# Erdős 1052 · Restricting the exponent when the quotient has three primes

19 December 2026. A paper argument for one subcase of the residual branch of [PR 302390](https://github.com/lefttosolve2/open-math-agents/pull/302390). No claim of priority or Lean verification.

**Claim.** Let \(n=2^a(2^a+1)u\) be unitary perfect, with \(a=v_2(n)>0\) and \(\omega(u)\le3\). Write \(a=tm\) with \(t\) a power of two and \(m\) odd. If \(16\mid a\), then \(m\) has at least two distinct prime divisors and
\[
  \log a > 0.432t-1.
\]
All logarithms are natural. This excludes every multiple of 16 whose odd part is 1 or a prime power in the exact-three branch, even for arbitrarily large exponents.

## Where the large prime is forced

Write \(S\) for the primes dividing \(2^a+1\), and \(T\) for the other odd primes of \(n\). Thus \(|T|\le3\), including when the seed and quotient overlap. For \(p\in S\), the order of 2 modulo \(p\) divides \(2a\) and does not divide \(a\), so it equals \(2td\) for some \(d\mid m\). Hence \(p\equiv1\bmod 2t\), and \(p\ge33\). In particular \(s=|S|<(a+1)/5\), by bounding the product of the distinct primes by \(2^a+1\).

Write \(e_p=v_p(n)\). Unitary perfection gives
\[
 (2^a+1)\prod_{p\in S\cup T}(p^{e_p}+1)=2n.
\]
Every prime in \(S\) contributes exactly one to the 2-adic valuation on the left. The primes in \(T\) must supply \(a+1-s>4(a+1)/5\). Thus at least one of them satisfies \(v_2(p^{e_p}+1)>4(a+1)/15\). This gives \(p^{e_p}\ge31\) for \(a\ge16\), and at least 1023 for \(a\ge48\). Denote the respective lower bound by \(B\).

The at most two other primes of \(T\) contribute at most \((4/3)(6/5)=8/5\) to the ratio of the unitary divisor sum to \(n\). Taking logarithms of that ratio and using \(\log(1+x)\le x\) gives
\[
 \sum_{p\in S}1/p \ge \log(5/4)-2^{-a}-1/B.
\]
Using \(\log(5/4)\ge 1/4-1/32=7/32\), this exceeds 0.186 for \(a\ge16\) and 0.216 for \(a\ge48\).

## Upper bounds from multiplicative orders

For each \(d\mid m\), the primes of order \(2td\) divide \(2^{td}+1\), so there are at most \(td\) of them. They have distinct positive indices in \(1+2td\,j\). Their reciprocal sum is at most \(H_{td}/(2td)\le(1+\log(td))/(2td)\).

If \(m=1\), this is at most \((1+\log16)/32<0.119\). If \(m\) is a positive power of an odd prime, then \(a\ge48\). Sum over the powers of that prime. As \((1+\log x)/x\) decreases for \(x>1\), replacing the prime by 3, replacing \(t\) by 16 and extending the geometric series gives a total at most
\[
 \frac{(3/2)(1+\log16)+(3/4)\log3}{32}<0.204.
\]
Both cases contradict the respective lower bounds. The numerical estimates use \(\log 2<0.7\) and \(\log3<1.1\), certified by the positive exponential series in the adjacent script.

For the surviving case, order all seed primes together by their distinct indices in \(1+2tj\). Then \(0.216<\sum_{p\in S}1/p\le H_s/(2t)\le (1+\log a)/(2t)\). This proves the claimed growth restriction.

The argument leaves exponents with smaller 2-part, the surviving odd parts, and the branch with four or more distinct quotient primes open.
