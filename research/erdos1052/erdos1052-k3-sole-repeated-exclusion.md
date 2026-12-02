# Three residual rows: one repeated base is impossible

Assume the compressed-supplier decomposition of a unitary perfect number with exactly three odd residual rows and exactly one repeated base. Write the rows as \(p^e,w,q\), with \(e\ge2\) and \(p,w,q\) distinct odd primes. This configuration is impossible. The proof uses the existing [repeated-supplier exclusion](erdos1052-k3-repeated-supplier-exclusion.md) and exact search certificates for two further residual ledgers.

Each simple residual row receives its unique copy from another residual row. Along an edge between simple rows the supplier is strictly larger than the recipient. Consequently both simple rows lie below \(p^e\), in a fork or a chain.

## Fork

If \(p^e\) supplies both \(w\) and \(q\), the repeated-supplier exclusion forces \(v_2(w+1)=v_2(q+1)=1\). Each simple row already has its unique incoming copy, so

\[
 p^e+1=2^d wq,\qquad w=2p^u-1,\qquad q=2p^v-1,
 \qquad u,v\ge1.
\]

Modulo \(p\) the first equation gives \(2^d\equiv1\pmod p\). If \(e\) is even then \(d=1\), which is impossible. If \(e\) is odd then \(d=v_2(p+1)\), and \(2\le2^d\le p+1\) forces \(2^d=p+1\). Let \(k\) count how many of \(u,v\) equal one. Modulo \(p^2\),

\[
 1\equiv(p+1)(2p^u-1)(2p^v-1)\equiv1+(1-2k)p.
\]

Since \(k\in\{0,1,2\}\), the only possibility is \(p=3,k=2\), which would give \(w=q=5\).

## Chain

If the suppliers are \(p^e\to w\to q\), the equations are

\[
 p^e+1=2^d w,\qquad w+1=2^s p^u q,\qquad
 q+1=2^c p^v,\qquad D=p^{e-u-v}>1.                 \tag{1}
\]

The transfer formula follows because \(p\) is the only repeated base, the simple rows return \(u+v\) copies, and the binary group supplies the rest.

When \(e\) is odd, both \(p+1\) and \((p^e+1)/(p+1)\) divide \(p^e+1\), and the quotient is odd and greater than one. Thus \(p+1=2^d\), \(w=(p^e+1)/(p+1)\) is prime, and the plus factorisation forces \(e\) prime. Since \(w\equiv1\pmod p\), \(u=0\). These are the simple-third-row equations already [excluded for all binary exponents](erdos1052-k3-repeated-supplier-exclusion.md#the-final-simple-third-row). That proof uses only \(s,c\ge1\), permitting either simple row to have the larger dyadic cost.

When \(e\) is even, \(p^e\equiv1\pmod8\), and (1) gives \(d=s=1\) and \(4p^u q=p^e+3\). Also \(e\) must be a power of two. If it had a nontrivial odd divisor, the corresponding plus factorisation would give two odd factors greater than one in \(p^e+1\), whose odd part is the prime \(w\).

For \(p=3\) the exact valuation gives \(u=1\), \(4q=3^{e-1}+1\), and \(q+1=(3^{e-1}+5)/4\). Then \(v=0\) and \(3^{e-1}+5=2^{c+2}\). At \(e=2\), \(q=1\). At \(e\ge8\), \(e\) is a power of two so \(e-1\equiv7\pmod8\). The left side is 16 modulo 32 and exceeds 16, so it cannot be a power of two. This leaves \(e=4\) and \(D=27\), already [excluded at every phase](erdos1052-low-three-five-binary-phases.md#the-complete-exclusion-at-transfer-27).

For \(p\ne3\), equation (1) gives \(u=0\) and \(p^e+7=2^{c+2}p^v\). If \(v>0\), then \(p=7\) and \(v=1\). This requires \(7^{e-1}+1=2^{c+2}\). Since \(e-1\) is odd, the odd quotient after dividing by 8 forces \(e=2\), but then \(w=25\), which is composite.

For \(v=0\), apply the [Ramanujan–Nagell theorem](https://projecteuclid.org/journals/arkiv-for-matematik/volume-4/issue-2-3/The-Diophantine-equation-x272n/10.1007/BF02592006.pdf#page=1) to \((p^{e/2})^2+7=2^{c+2}\). Its positive values of \(p^{e/2}\) are among \(1,3,5,11,181\). Since \(p\ne3\), this leaves \(e=2\) with \(p=5,11,181\). At \(p=181\), \(D=32761>2^{13}+1\), so a binary exponent \(a\le13\) is impossible. For \(a\ge14\), the existing [sole repeated base bound](erdos1052-sole-core-terminal-exclusions.md) restricts \(p\) to \(3,5,11,17,19,23,41,53,257\). This leaves two ledgers.

| Residual chain | Transfer \(D\) | Primes excluded from the binary simple forest |
| --- | ---: | --- |
| \(5^2\to13\to7\) | 25 | 5, 7, 13 |
| \(11^2\to61\to31\) | 121 | 11, 31, 61 |

## Exact checks of the remaining transfers

The binary forest target is \(T/(1+2^{-a})\) with \(T=D/2^{\lfloor\log_2D\rfloor}\). The new gap verifier applies the [uncapped terminal tail proof](erdos1052-uncapped-243-gap.md) with repeated support \(\{5\}\) or \(\{11\}\), and with the specified simple primes excluded by saturation in the residual chain. It searches both with and without simple row 3. Each enumerated row spends a power of the repeated base dividing the remaining transfer. Any remainder may be spent directly by the seed. The tail allows all smooth terminal powers irrespective of that remaining budget. These relaxations include all genuine forests.

| Transfer | Excluded interval below \(T\) | States | Bound on \(a\) |
| ---: | ---: | ---: | ---: |
| 25 | \([T-10^{-18},T)\) | 64,971 | 60 |
| 121 | \([T-10^{-12},T)\) | 2,010 | 40 |

In each case \(T-T/(1+2^{-a})=T/(2^a+1)\) and the excluded interval implies the displayed exponent bound. The finite PARI replay tests \(W_2(2^a+1)=a-\lfloor\log_2D\rfloor+W_2(D)\), \(W_p(2^a+1)=2\), and zero weight at the two simple residual primes. At transfer 25 there is no candidate. At transfer 121 only \(a=12\) survives these tests, but \(17\mid2^{12}+1\) forces the simple binary row 17 and \(17+1=2\cdot3^2\) would force a second repeated base.

```sh
python3 erdos1052-k3-simple-supplier-gap.py
python3 erdos1052-k3-simple-supplier-pratt-replay.py
```

This also closes the simple-supplier case of a high-cost simple row among three residual rows. A simple supplier forces a chain of three rows whose first row is repeated. Together with the repeated-supplier exclusion, every high-cost residual row in a three-row configuration is therefore repeated. Configurations with two or three repeated residual bases and wider residual groups require separate arguments. The proof uses cited mathematical results and exact computational certificates.
