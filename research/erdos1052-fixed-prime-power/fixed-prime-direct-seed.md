# Direct binary seed valuation for one repeated odd prime

Write \(a=v_2(n)\) and suppose \(p\ne3\) is the only repeated odd prime of the unitary perfect number. Let \(K\) be an upper bound on the number of simple primes supplying \(p\), if a bound is specified.

If \(p\mid 2^a+1\), put \(N=\operatorname{ord}_p(2)\) and \(d=N/2\). Then \(a/d\) is an odd integer, \(p\nmid d\), and LTE gives
\[
 v_p(2^a+1)=v_p(2^d+1)+v_p(a).
\]
For \(1\le j\le v_p(a)\), the block \(B_j=\Phi_{Np^j}(2)\) divides the seed, with \(v_p(B_j)=1\). Indeed the quotient \((2^{dp^j}+1)/(2^{dp^{j-1}}+1)\) has valuation one by LTE. Its cyclotomic indices are \(Mp^j\) for \(M\mid N\) with \(v_2(M)=v_2(N)\), and a factor divisible by \(p\) must have index a multiple of \(N\), so only \(M=N\) can contribute. The product of the blocks divides the seed as well.

## When \(p\equiv2\bmod3\)

Here \(B_j\equiv1\bmod3\). If \(4\mid N\) then \(\Phi_{Np^j}\) is even and its value at \(-1\) equals its value at 1, which is 1 because \(Np^j\) has at least two distinct prime factors. If \(v_2(N)=1\), then \(d>1\) since \(p\ne3\), and \(\Phi_{2dp^j}(-1)=\Phi_{dp^j}(1)=1\).

Thus \(B_j/p\equiv2\bmod3\). It has a simple prime factor \(r_j\equiv2\bmod3\), and the \(r_j\) are different for different \(j\) because their product of blocks divides the seed and every simple prime receives at most one copy. Every \(r_j\) supplies 3. Since 3 is simple, there is at most one such \(j\). When \(a\) is odd, 3 is already supplied by the seed, so there are no such \(j\). In particular \(v_p(a)\le1\) in all cases and equals zero in the odd case when \(p\) divides the seed.

## When \(p\equiv1\bmod3\) and \(a\) is odd

The seed supplies simple 3, and \(3\nmid a\) by LTE. Every other simple prime is \(1\bmod3\), because a simple prime \(2\bmod3\) would supply a second copy of 3.

For any prime \(\ell\mid a\), we have \(\ell\ne3\), and \(\Phi_{2\ell}(2)\equiv3\bmod4\). It has a prime factor \(q\equiv3\bmod4\). Its order for base 2 is \(2\ell\), since a prime of order 2 would be 3 and \(3\nmid\Phi_{2\ell}(2)\). The order and \(q\equiv3\bmod4\) imply \((2/q)=-1\), and consequently \(q\equiv3\bmod8\).

If \(q\) were simple, it would be \(1\bmod3\) and the odd part \((q+1)/4\) would be \(2\bmod3\). This is impossible because all odd primes present other than 3 are \(1\bmod3\), and \(q+1\) is coprime to 3. Hence \(q=p\). Every prime divisor \(\ell\) of \(a\) is therefore the same fixed number \(\operatorname{ord}_p(2)/2 <p\). This implies \(p\nmid a\). If \(p\equiv1\bmod4\), there is no such \(\ell\), and \(a=1\).

## Consequence for one simple supplier

In all the preceding cases the direct seed valuation is bounded in terms of \(p\). If \(K\le1\) and \(e=v_p(n)\) escapes, the unique simple supplier \(q\) has \(q+1\ge2p^{e-O_p(1)}\) since \(p^e+1\) does not supply \(p\). The binary exponent \(a\) likewise escapes by fixed-\(a\) finiteness. Removing \(q\) and all its simple ancestors leaves a pure forest. The logarithmic abundance removed is at most \(2/(q-1)\) because every simple prime has at most one simple parent, and a parent minus one is at least twice its child minus one. The resulting pure forest abundances approach 2, which contradicts the certified uniform gap at 2. Thus \(e\) is bounded for every fixed \(p\ne3\) when there is at most one simple supplier, except for the unresolved branch \(a\) even and \(p\equiv1\bmod3\).

For that even branch, direct supply is nevertheless impossible if \(4\mid a\) and \(2^{2^{v_2(a)}}+1\) is prime. Put \(s=v_2(a)\ge2\) and \(F=2^{2^s}+1\), a prime divisor of the seed congruent to 2 mod 3 and hence simple. If \(s\) is even then \(9\mid F+1\), violating simplicity of 3. If \(s\) is odd, \(F\) supplies 3, so every other simple prime except 3 is \(1\bmod3\). Choose a prime \(\ell\mid 2^s-1\); it is not 3 because \(s\) is odd. The successor \(F+1=2(2^{2^s-1}+1)\) contains a prime \(q\equiv3\bmod8\) of order \(2\ell\), by the same \(\Phi_{2\ell}(2)\) argument. It cannot be simple, so \(q=p\). An order \(2\ell\) prevents \(p\) from being supplied by the seed at an even \(a\).

## Additional even-seed restrictions

For \(p\equiv1\bmod3\) and \(s=v_2(a)=1\), every odd divisor \(b\mid a/2\) must be \(1\) or \(3\bmod8\). The identity
\[
 2^{2b}+1=(2^b+2^{(b+1)/2}+1)(2^b-2^{(b+1)/2}+1)
\]
holds for odd \(b\). Its two factors are 1 and 2 mod 3 in some order. A residue calculation mod 5 shows that if \(b\equiv5,7\bmod8\), then 5 belongs to the factor that is 1 mod 3. The other factor has a prime \(q\equiv2\bmod3\) distinct from 5. Both \(q\) and 5 are simple seed primes, and both supply 3, a contradiction. Taking \(b=p\) gives \(p\nmid a\) in the \(p\equiv5\bmod8\) class.

For \(5\le s\le13\), the following verified paths from prime factors of \(F_s=2^{2^s}+1\) rule out direct seed supply to a sole repeated \(p\equiv1\bmod3\). Each arrow denotes divisibility of the successor of its source by its target. The two middle nodes in the \(s=7,8\) cases that are 1 mod 3 both have \(v_2(q-1)=1\), so cannot equal direct \(p\), which requires \(2^{s+1}\mid p-1\).

| \(s\) | Fermat source | Paths or multiplicity forcing a repeat |
| --- | --- | --- |
| 5 | 641 | \(641\to3,\;641\to107\to3\) |
| 6 | 67280421310721 | \(67280421310721+1\) divisible by \(3^2\) |
| 7 | 59649589127497217 | direct 3 and \(59649589127497217\to13562889751591\to37967\to3\) |
| 8 | 1238926361552897 | direct 3 and \(1238926361552897\to206487726925483\to11621\to3\) |
| 9 | 2424833 | \(2424833+1\) divisible by \(3^2\) |
| 10 | 45592577 | \(45592577+1\) divisible by \(3^2\) |
| 11 | 974849 | \(974849+1\) divisible by \(5^2\) |
| 12 | 114689 | \(114689\to3,\;114689\to5\to3\) |
| 13 | 2710954639361 | \(2710954639361\to3,\;2710954639361\to59\to3\) |

An independent closure in the parent work handles the remaining one-supplier branches. For \(s\ge3\), an exact uniform abundance cap for 3-free pure forests, combined with the distinct Fermat-source restriction, bounds \(e\) without valuation estimates. For \(s=1\), a pure-forest gap with mandatory seed 5 handles \(p>2000\), and deterministic divisibility-path certificates exclude \(p\mid a\) for the other 49 possible primes of order two-part 4. The finite grammar reproduced 30 states and no survivors using cutoff 1000 and the interval \([1999/1000,2]\). A witness search cutoff of 2100000 verifies all 49 cases, including \((2038577,3)\) for \(p=1237\). The ordinary pure-forest gap further bounds \(p\) itself, since if \(p\) escaped then removing its sole supplier and the latter's ancestors would delete a vanishing amount of abundance.
