# A bound on the strongest simple suppliers across a size cut

Fix a cutoff \(X\ge3\) and a nonempty set \(Q\) of odd receiving bases above the cut, where the size of a receiving row is its full prime power \(q^{e_q}\). For a simple supplier \(p<X\), write \(d(p)=\prod_{q\in Q}q^{v_q(p+1)}\). Set \(Y=X+1\). We bound the product of the strongest \(s\) suppliers, including when their prime-to-\(Q\) cofactors are small enough that the modulus in a usual prime-counting bound is close to \(X\).

## The ranked transfer bound

Restrict to suppliers with dyadic cost at least \(c\ge1\), and set \(Y_c=Y/2^{c-1}\). Define \(k=|Q|\), \(B_k=48(3/2)^k\), and

\[
 M_c=\min_{q_0\in Q}\prod_{q\in Q\setminus\{q_0\}}
   \left(1+\left\lfloor\frac{\log(Y_c/2)}{\log q}\right\rfloor\right).
\]

Use the formula when \(Y_c/2\ge3\), since otherwise no nontrivial transfer is possible. Among distinct odd prime suppliers with \(d(p)>1\), arrange their transfer products in decreasing order, \(d_1\ge\cdots\ge d_s\). Then

\[
 d_j\le\frac{B_k M_c Y_c}{j\log(2+j/(B_kM_c))},\qquad
 \prod_{j=1}^s d_j\le
 \left(\frac{e^2 B_k M_c Y_c}{s\log(2+s/(B_k M_c))}\right)^s.       \tag{1}
\]

To prove the rank bound, take \(T>1\) and group admissible values \(d\ge T\) by the half-open intervals \([2^iT,2^{i+1}T)\), with \(d\le Y_c/2\). In one interval there are at most \(M_c\) products supported on \(Q\). After fixing every other exponent, the one at \(q_0\) has at most one possible value, since successive powers differ by a factor at least three.

For any one value of \(d\), the supplier lies in the reduced class \(-1\bmod 2^c d\). With \(z=Y_c/d\ge2\), the trivial count is at most \(z/2\), since \(p+1\le Y\). For \(z\ge4\), the [Montgomery–Vaughan Brun–Titchmarsh bound](https://www.cambridge.org/core/journals/mathematika/article/abs/large-sieve/2B0269C6D6662EED351C6C06AA8D62ED) bounds the count by \(2(3/2)^k z/\log(z/2)\), using \(\varphi(2^c d)\ge 2^{c-1}d(2/3)^k\). Together these imply at most \(8(3/2)^k f(z)\) suppliers, for \(f(z)=z/\log(2+z)\). The function is increasing for \(z\ge2\), and \(f(z/2)/f(z)<5/6\) for \(z\ge2\). Summing the intervals shows that at most \(B_k M_c f(Y_c/T)\) primes have \(d(p)\ge T\).

Use \(T=d_j\) and put \(u=j/(B_k M_c)\). Then \(z=Y_c/d_j\ge u\log(2+z)\) and \(z\ge u\), giving the first bound of (1). For the second, concavity gives \(\log(2+j/(B_kM_c))\ge (j/s)\log(2+s/(B_kM_c))\). Multiply and use \(s!\ge(s/e)^s\).

For a single receiving prime \(q\) the shell count is unnecessary. The entire upper tail above \(d_j=q^h\) lies in one residue class modulo \(2^cq^h\). The count for that class gives \(j\le12 f(Y_c/d_j)\), and the trivial count gives \(Y_c/d_j\ge2j\), so

\[
 d_j\le\frac{12Y_c}{j\log(2+j)},\qquad
 \left(\prod_{j=1}^s d_j\right)^{1/s}
    \le\frac{90Y_c}{s\log(2+s)}.                             \tag{2}
\]

In particular, if those \(s\) prime rows supply \(H\) copies of \(q\), then \(X+1\ge 2^{c-1}s\log(2+s)q^{H/s}/90\). This holds uniformly in \(q\) and retains the actual supplier count. It separates the case of one very high valuation from the case of many suppliers with individually large valuations.

## Combining with the size-cut constraint

In the [cut identity](erdos1052-ascending-supply-cut.md), let \(Q\) consist of repeated bases in \(V_X\), and let \(U_{\rm rep}\) count the crossing transfers from repeated physical rows. Split the remaining \(s_c\) simple suppliers at each exact cost \(c\). For each nonempty class take \(Z_c\) to be the upper bound on the product from (1), or (2) for singleton support. Then the required supply satisfies both

\[
 \frac{X}{2|V_X|}<I_X U_{\rm rep}\prod_c Z_c,
 \qquad 2^{c_X-1}<I_X U_{\rm rep}\prod_c Z_c.
\]

The first condition is the size cut, and the second follows from \(1<A_X<2\) and divisibility of the numerator by \(2^{c_X}\). Each class uses its own reduced size parameter \(Y_c\). The product estimate can always be intersected with the trivial estimate \(Z_c\le(Y/2^c)^{s_c}\). The new bound is strongest when one receiving prime carries the cut, or when the other receiving primes are large enough that \(M_c\) is small. It leaves open cuts with growing receiving support or insufficiently constrained repeated suppliers.

## Exact high-transfer checks in the fixed-167772161 branch

If \(p+1\le Y\) and \(d(p)\ge Y/100\), the cofactor \((p+1)/d(p)\) is at most 100. In the [six-candidate branch](erdos1052-six-candidate-three-cuts.md), take \(Q=\{3967,167772161,w\}\). The only possible odd cofactor primes through 100 are 3, 5, 7, 19, and 31. Each has a prescribed supplier with base at most 3967, so a simple supplier \(p>3967\) in this range of transfer factors has \(p+1=2^cd(p)\). It must also have \(p\equiv1\pmod3\).

The [exact replay](erdos1052-high-transfer-suppliers.py) enumerates the products on this support in \([Y/100,Y/2]\), tests the permissible dyadic multipliers and certifies the surviving primes with PARI/GP. At \(Y=10^{300}\) there are three to nine such primes per case.

The same small-cofactor argument applies at every size to \(d(p)\ge(p+1)/100\), provided the simple supplier sends to \(w>3967\). The replay also exhausts that condition for \(p+1\le 10^{100}\). Even if every eligible prime occurs, their total supply of \(w\) is bounded as follows.

| \(w\) | Eligible primes | Total copies supplied | Copies required |
| ---: | ---: | ---: | ---: |
| 15391 | 79 | 404 | 512 |
| 15619 | 85 | 482 | 512 |
| 16651 | 83 | 489 | 2048 |
| 17029 | 82 | 475 | 16384 |
| 17839 | 90 | 511 | 2048 |
| 18121 | 101 | 664 | 16384 |

Every copy of \(w\) must come from a simple row. The binary row has exponent of phase 23, while \(w-1<2^{24}\), so \(w\nmid 2^a+1\). There is no direct self-supply. For \(3967\), every even order modulo a candidate \(w\) has half-order divisible by 2 or by 3. Neither may divide the exponent at 3967. For \(z=167772161\), the even orders modulo \(w\) have half-order of phase 0 or 2. Phase 0 contradicts the even exponent at \(z\). Phase 2 would force \(41\mid z^{v_z(n)}+1\), because \(z^4\equiv-1\pmod{41}\), and 41 is forbidden by the branch's small-prime condition. The replay checks these orders and the congruence.

Hence each of the six cases requires a simple supplier of \(w\) with \(p+1>10^{100}\) or with more than 100 in its cofactor \((p+1)/d(p)\). This conclusion follows from the individual supply rows alone and does not assume any upper bound on the number of simple rows in the full solution.

## Allowing cofactors up to 4447

If the even cofactor is at most 4447, every odd cofactor prime is below 2224. For a supplier to \(w\) we have \(p+1\ge2w>19424\), so the row cannot supply 607, whose simple supplier is 19423. All the other small cofactor primes have prescribed suppliers as above, apart from 223. The cofactor is therefore \(2^c\) or \(223\cdot2^c\). At most one row can use the second form, because 223 is simple. The replay sums the valuation from every prime of the first form and adds the largest valuation from one prime of the second form.

| \(w\) | Cutoff on \(p+1\) | Upper bound on copies of \(w\) | Required |
| ---: | ---: | ---: | ---: |
| 15391 | \(10^{80}\) | \(437+15=452\) | 512 |
| 15619 | \(10^{80}\) | \(488+11=499\) | 512 |
| 16651 | \(10^{100}\) | \(977+18=995\) | 2048 |
| 17029 | \(10^{100}\) | \(1002+17=1019\) | 16384 |
| 17839 | \(10^{100}\) | \(958+15=973\) | 2048 |
| 18121 | \(10^{100}\) | \(1011+19=1030\) | 16384 |

Each case therefore requires either a larger supplier than its displayed cutoff or a cofactor above 4447. For the last four cases this strengthens the cofactor threshold at the same cutoff of \(10^{100}\).

```sh
python3 research/erdos1052/erdos1052-high-transfer-suppliers.py
```
