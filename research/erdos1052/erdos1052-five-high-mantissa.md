# Forced supplier chains at high powers-of-five mantissas

Let \(a=v_2(n)\), \(s=v_2(a)\), and let \(D=5^e>1\) be the total transfer from the binary group to repeated odd primes. Put \(W=D/2^{\lfloor\log_2 D\rfloor}\). These results allow arbitrary branching, depth and numbers of simple terminals.

- If \(W\ge1999/1000\) and either \(a\ge16\) is odd or \(s\ge11\), the normalised forest through 300 consists of exactly \(7,13,19,31,37,61,73,79,103,127,157,199\). This forces six supplier edges and excludes 37 additional Fermat stages for every odd part of \(a\).
- If \(W\ge39999/20000\) and either \(a\ge16\) is odd or \(s\ge14\), the normalised forest also contains \(313,397,499\).
- For odd \(a\), no prime below 1,500 can divide \(a\). For \(r=\omega(a)\) and \(m=\tau(a)-2^r\), the charge budget at every mantissa is \(e\ge4\cdot2^r-3+4m\). If \(W\ge39999/20000\), then
  \[
  e\ge 5(2^r-1)+7m.
  \]
  Three distinct primes in \(a\) cost at least 35 powers of 5, and each nonsquarefree divisor costs at least seven. This constrains the number of divisors of \(a\) for fixed \(e\). The magnitudes of its prime factors remain open.

## The normalised forest

For odd \(a\), the seed \(2^a+1\) supplies simple 3, which is an isolated root. For \(s\ge11\), the Fermat factor \(F_s\equiv2\pmod3\) of the seed has a prime factor \(r_0\equiv2\pmod3\). This is a simple seed root and supplies simple 3. It is the only supplier of 3. Its order for 2 has exact dyadic part \(2^{s+1}\), so \(r_0\equiv1\pmod{2^{s+1}}\). The quadratic character of 2 gives \(2^{s+2}\mid r_0-1\).

Delete 3 and, in the even phase, its parent \(r_0\), while retaining the other child trees of \(r_0\). Every remaining simple prime is 1 modulo 3 since any other residue would supply an additional 3. The odd part of each successor splits into distinct simple children and a power of 5. The simple abundance after deletion is

\[
 A=\frac{3W/4}{1+2^{-a}}
 \quad\text{or}\quad
 A=\frac{3W/4}{(1+2^{-a})(1+1/r_0)},
\]

respectively, by cancelling simple vertices in the binary product identity. The exact bounds are \([3/2-2^{-10},3/2)\) in the first mantissa range and \([3/2-2^{-14},3/2)\) in the tighter range.

The [replay](erdos1052-five-high-mantissa.py) enumerates downward-closed forests through 300. For a prefix at cutoff \(H\), it bounds the rest by the sum of logarithmic abundance bounds along paths upwards from current roots and unseen terminals. Every simple vertex lies on at least one such path. The path beginning at \(p\) costs at most \(2/(p-1)\), since the next parent is at least \(2p-1\). For a visible root, the replay tightens this bound by enumerating each possible first parent through \(4H\), dividing its path cost among the roots it consumes. Such a parent cannot also use a child above \(H\), because its successor would then exceed \(2\cdot7H\). For larger parents the cost per visible root is at most \(2/(4H)\).

If the current product is \(A_0\) and the desired interval is \([L,U)\), a remaining logarithmic contribution less than \(1-A_0/L\) proves that the target is unreachable. The tail bounds supply a finite horizon for the next row. A row at most \(\lfloor A_0/(U-A_0)\rfloor\) would itself reach or exceed \(U\). The replay exhausts the three competing prefixes in 5, 5 and 7 states. For the tighter target it exhausts the searches omitting 313, 397 and 499 in 59, 255 and 36 states respectively.

The six occupied supplies are \(103\to13\to7\), \(73\to37\to19\), \(61\to31\) and \(157\to79\). Each certified Fermat conflict starts at a prime of \(F_s\) and follows prime divisors of successors to one of these children via a different supplier. Every prime on the path is outside the repeated transfer support, so two supplies are impossible. The 37 stages are additional to the earlier [Fermat transfer certificates](erdos1052-fermat-transfer-support.md) and the [37-stage replay](erdos1052-transfer243-pratt-sieve.gp). Seed factors come from the [Fermat Search catalogue](https://www.fermatsearch.org/factors/faclist.php), and the replay independently verifies their divisibility and primality.

## The odd exponent and its cyclotomic layers

The seed contains exactly one 3, so odd \(a\) is coprime to 3 by LTE. For any prime \(q\mid a\), the integer \((2^q+1)/3\) is \(q\pmod3\). If \(q\equiv2\pmod3\), it contains a prime \(2\pmod3\), which would supply 3 again. No factor of the odd seed is 5. Thus every prime dividing \(a\) is 1 modulo 6. The [earlier replay](erdos1052-low-three-five-binary-phases.md#odd-exponents-at-powers-of-five) excludes primes below 199. The new replay extends it to every prime below 1,500, using seed factors from the [Cunningham tables](https://homes.cerias.purdue.edu/~ssw/cun/pmain1126a.txt). It verifies primality and all successor divisibilities independently of the tables. Also \(a=1\) yields only 3 as a simple seed and cannot supply \(5^e\).

For index 1123 the verified seed factor is \(p=26664334916566271989490176818526188623612993733773073764132624439822811\). Its successor has \(v_2(p+1)=2\), \(v_5(p+1)=0\), and \((p+1)/4\equiv2\pmod3\). The quotient must contain a prime \(2\pmod3\), necessarily outside the transfer support. Its successor supplies 3 a second time. This test needs no factorisation of \((p+1)/4\).

The certified paths ending at a prime \(2\pmod3\) also give constraints for arbitrary odd transfers coprime to 3. If \(q\mid a\), at least one prime on its path must divide \(D\), since otherwise the entire path would be simple and supply 3 again. Disjoint paths force distinct transfer primes. For example, each of the exponent divisors 211, 223, 229 and 241 forces a particular seed prime into \(D\), respectively 4643, 219256122131, 18754643 and 2411. If all four divide \(a\), then all four seed primes divide \(D\).

There are at least two simple seed roots other than 3. Otherwise the only such root would be \(p=(2^a+1)/3\equiv3\pmod8\). Its dyadic cost is two. Because every child of \(p\) is 1 modulo 3, reducing \(p+1\) modulo 3 forces it to spend an odd number of charges at 5. But \(p+1=4(2^{a-2}+1)/3\), which is coprime to 5 when \(a\) is odd.

For each divisor \(d>1\) of \(a\), partition the roots and descendants by the [cyclotomic layer identity](erdos1052-compressed-suppliers.md#the-budget-of-a-layer). The layer abundance is \(A_d=2^j5^{h_d}e^{-g_d}\) for an integer \(j\), where \(h_d\) is the return exponent to 5 and

\[
 g_d=\sum_{c\mid d}\mu(d/c)\log(1+2^{-c}).
\]

The initial layer supplies isolated 3, so \(\sum_{d>1}h_d=e\). [Every noninitial layer spends return](erdos1052-pure-prime-square.md#every-noninitial-layer-at-k1-spends-transfer). For squarefree \(d\), the term at 1 is \((-1)^{\omega(d)}\log(3/2)\). The remaining sum has the opposite sign, by dominance of its first term. The absolute sum of the terms with \(c>1\) is less than \(\epsilon=2^{-102}\), even using the geometric series over odd indices from 103. This gives the following correction intervals.

| Layer | Correction interval |
| --- | --- |
| Squarefree, even number of primes | \([2/3,(2/3)/(1-\epsilon)]\) |
| Squarefree, odd number of primes | \([(3/2)(1-\epsilon),3/2)\) |
| Nonsquarefree | \([1-\epsilon,1/(1-\epsilon)]\) |

Each layer has abundance in \([1,3/2)\) at every mantissa. Among positive squarefree layers with at most two charges, the only permitted dyadic scale would put the abundance in \([25/24,25/24+2^{-60})\). The bounded-return search excludes that interval in 1,525 states. Among negative squarefree layers with at most four charges, the only options are two or three charges at abundances just below \(75/64\) or \(375/256\), respectively. Both lie in the [earlier exact gaps](erdos1052-low-three-five-binary-phases.md#complete-classification-at-transfers-25-and-125). A nonsquarefree layer with at most three charges would require exactly one, with abundance close to \(5/4\), also in a verified gap from that replay. These give minimum charges of three, five and four, respectively, and sum to \(4\cdot2^r-3+4m\).

In the tighter mantissa range, each of the seven mandatory blocks stays together in one layer because its vertices are joined by supplier edges.

| Block | Simple vertices | Charge at 5 |
| --- | --- | ---: |
| 1 | 7, 13, 103 | 0 |
| 2 | 19, 37, 73 | 1 |
| 3 | 31, 61 | 0 |
| 4 | 79, 157, 313 | 1 |
| 5 | 127 | 0 |
| 6 | 199, 397 | 2 |
| 7 | 499 | 3 |

For any subset of these blocks with abundance \(B\), its layer has abundance in \([B,BR)\), where \(R\) is \(3/2\) divided by the product of all seven block abundances. This follows by assigning abundance at least that of the other blocks to the other layers. Compare these bounds with all dyadic multiples of \(5^{h_d}\) times the correction interval. The only cases below the claimed budgets are a negative squarefree layer with \(h_d=3\) containing exactly blocks 1 through 4, and a nonsquarefree layer with \(h_d=1\) containing exactly block 1.

For the second case the visible root 103 requires a parent of at least 823. Without a fork, the pure cost is odd, and the single-charge cost is even, by the successor equation modulo 3. The only smaller pure candidate is \(2\cdot103-1=205\). The least charged candidate is \(4\cdot5\cdot103-1\). A fork would have a second child above 300. Elsewhere, pure unseen terminals have the form \(2^u-1\) with odd \(u\ge13\), and the only possible charged unseen terminal is at least \(5\cdot2^8-1=1279\). The logarithmic budget above block 1 is at most

\[
 \frac{2}{822}+\frac{8}{3(2^{13}-2)}+\frac{2}{1278}.
\]

This falls short of \(1-(128/103)/((5/4)(1-\epsilon))\). The remaining negative squarefree case has target interval \([(375/256)(1-\epsilon),375/256)\). Its four mandatory blocks already spend two charges. The same terminal bound with one remaining charge, updated at each cutoff, and the path bound on visible roots exhaust this interval in 12,316 states. Summing the resulting budgets of five and seven proves the stated inequality.

## How close an unrestricted forest can get

The replay also independently verifies a forest of 42 simple primes, seven roots, and total return \(5^{151}\) whose abundance is less than \(3/2\) by less than \(2^{-96}\). The rows satisfy the simple successor equations and capacity one at each simple child. A binary seed has not been assigned to its roots. The example makes the seed constraints important if the goal is a uniform abundance gap.

```sh
python3 research/erdos1052/erdos1052-five-high-mantissa.py
```
