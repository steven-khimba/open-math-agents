# Finiteness of terminal components with bounded row denominator

Fix a positive integer $H$. There are finitely many sets of physical rows of terminal strongly connected components satisfying both of the following conditions.

1. Every physical row in the component is a repeated prime power.
2. For the least base $p$ in the component, the least positive integer $L_p$ clearing the denominators of row $p$ of the inverse valuation matrix is at most $H$.

The width may vary. In particular a bound on the determinant suffices, since the adjugate formula gives $L_p\mid\det M$. The conclusion concerns the component. The binary origin and other components can depend on additional data.

## A dyadic approximation at one base

Use the [valuation matrix identity](erdos1052-terminal-component-determinant.md) for a terminal component $S$. The group at each repeated base $q$ has dyadic cost $c_q$, abundance $A_q$, and at most $c_q$ physical rows. Write $a_q=(M^{-1})_{pq}$. These coefficients are positive by strong connectivity and the nonnegative inverse series. Let $X$ be the least value of a physical row in these groups. This part allows simple descendants. If $t=\sum_{q\in S}a_q c_q=m/h$ in lowest terms, the identity gives

$$
 0<t\log 2-\log p=\sum_{q\in S}a_q\log A_q<t/X,
 \qquad h\mid L_p.
$$

Here all logarithms are natural. Since $X\ge3$, we have $t<3\log p$. For every fixed $H$ and $\varepsilon>0$, whenever $h\le H$ and $p$ is sufficiently large in terms of $H,\varepsilon$, the inequality above implies $X<p^{1+\varepsilon}$.

Indeed, suppose along a sequence that $p\to\infty$ and $X\ge p^{1+\varepsilon}$. Write $m=hj+r$ with $0\le r<h$, and pass to a subsequence with $h,r$ fixed. Set $Q=2^j$ and $\alpha=2^{r/h}$. Then $\eta=\log(\alpha Q/p)$ satisfies $0<\eta<3\log(p)/p^{1+\varepsilon}$. In particular $Q$ is comparable to $p$, and

$$
 0<\alpha-p/Q=\alpha(1-e^{-\eta})<\alpha\eta<Q^{-1-\varepsilon/2}
$$

for sufficiently large $p$. The fraction $p/Q$ is reduced because $p$ is odd. If $r=0$, then $\alpha=1$ and the positive difference is at least $1/Q$. Otherwise $\alpha$ is an algebraic irrational by unique factorisation, since $m/h$ is reduced. Ridout's restricted-denominator approximation theorem gives only finitely many reduced fractions with denominator a power of two satisfying this last bound. This contradicts $Q\to\infty$. The threshold obtained this way is ineffective. [D. Ridout, *Rational approximations to algebraic numbers* (1957)](https://doi.org/10.1112/S0025579300001182)

When $p$ is the least repeated base and every physical row is repeated, $X\ge p^2$. Taking $\varepsilon=1/2$ bounds $p$ in terms of $H$. More generally, if $h$ stays bounded along components with growing least base $p$, a simple descendant of size below $p^{1+\varepsilon}$ is necessary for every fixed $0<\varepsilon<1$ and all sufficiently large $p$.

## From a bounded base to finitely many physical rows

This step also allows simple descendants. Suppose $p$ and $L_p$ are bounded. Set $u_q=L_pa_q$ and $b=\sum_q u_q c_q=L_pt$. The $u_q$ are positive integers and $1\le b<3L_p\log p$. Exponentiation gives

$$
 1<R=\frac{2^b}{p^{L_p}}=\prod_{q\in S} A_q^{u_q}.
$$

The possible targets $R$ form a finite set. Expand each $A_q$ into its physical factors $1+1/x$, each repeated $u_q$ times. The number of factors is at most $b$ because group $q$ has at most $c_q$ rows. Every physical row is represented, since $u_q\ge1$ throughout $S$.

For fixed $R>1$ and a fixed count $1\le N\le b$, sort the resulting integers $x_1\le\cdots\le x_N$. Then $R\le(1+1/x_1)^N$, so $x_1\le 1/(R^{1/N}-1)$. For each of its finitely many choices divide $R$ by $1+1/x_1$. With remaining factors this residual is strictly greater than one, and the same argument applies with $N-1$. Thus only finitely many lists occur. Combining this step with the bound on the least base proves the assertion. A bound on $h$ alone suffices for the approximation step. The factor count also uses control of $L_p$, which clears the whole inverse row.

## Allowing any fixed finite set of simple rows

Fix $H,T$ with $T\ge2$. Suppose $L=L_p\le H$ and let $X_T$ be the least physical row strictly above $T$, whenever such a row exists. For every $\varepsilon>0$ and all sufficiently large $p$ in terms of $H,T,\varepsilon$,

$$
 X_T<p^{1+\varepsilon}.
$$

Use the integral weights $u_q$ above. Form the rational number $W=2^b/\prod_{x\le T}(1+1/x)^{u_{q(x)}}$, where $q(x)$ is the origin of the physical row $x$. Its numerator and denominator have prime factors in the fixed set $S$ of primes at most $T+1$. The sum of the multiplicities of the frozen factors is at most $b$. Thus the logarithmic height of $W$ is $O_T(b)=O_{T,H}(\log p)$, by multiplying out the numerator and denominator. Removing the frozen factors from the exact identity gives

$$
 0<\eta=\log(W^{1/L}/p)<b/(L X_T).
$$

Suppose $X_T\ge p^{1+\varepsilon}$ on a sequence with $p\to\infty$. Pass to a subsequence with fixed $L$ and fixed residues of $v_s(W)$ modulo $L$ for every $s\in S$. Write $W^{1/L}=\alpha U/V$, where $U,V$ are coprime positive integers supported on $S$ and $\alpha$ is the fixed positive algebraic number obtained from the residue factors. Indeed, divide each signed valuation by $L$ with remainder in $[0,L-1]$. The height bound on $W$ gives $U,V\le p^{C}$ with fixed $C$. Also $U/V$ is comparable to $p$, and

$$
 0<\alpha-pV/U=\alpha(1-e^{-\eta})\ll_{T,H}\log p/p^{1+\varepsilon}.
$$

Apply the two-dimensional $S$-adic Subspace Theorem to the primitive integer pair $(pV,U)$, with $p>T+1$. At infinity take the independent forms $Y$ and $X-\alpha Y$. At each finite place $s\in S$ take $X,Y$. The finite-place product is exactly $1/(VU)$ because $p\notin S$. The product of all absolute values of the forms is consequently

$$
 \frac{U^2}{VU}\,|pV/U-\alpha|\ll_{T,H}\frac{\log p}{p^{\varepsilon}}.
$$

The height $\max(pV,U)$ is at most $p^{C+1}$ after increasing $C$ if necessary. Thus the product is less than the height to a fixed negative power for sufficiently large $p$. Schlickewei's theorem places the pairs on finitely many lines. Each line gives at most one ratio $pV/U$. Since each ratio has exactly the prime $p$ outside $S$ in its reduced numerator, the possible $p$ also form a finite set. This contradiction proves the assertion. The linear forms are independent for rational and irrational $\alpha$ alike. [H. P. Schlickewei, *On linear forms with algebraic coefficients and Diophantine equations* (1977)](https://www.sciencedirect.com/science/article/pii/0022314X77900737)

Take $p$ to be the least repeated base. For $p>T+1$ some physical row exceeds $T$ because $p^{e_p}\ge p^2$. With $0<\varepsilon<1$ every row in $(T,p^{1+\varepsilon})$ must be simple. Therefore if all eligible simple rows in these terminal components belong to any fixed finite set, choose $T$ above that set. A bound on $L_p$ now bounds $p$, and the rational enumeration above gives finitely many physical row sets, with unrestricted component width. The argument allows the weights of the frozen small rows to vary with the component.

## Fixed physical width and one fixed repeated base

Fix a repeated prime $p$ and a positive integer $k$. Take all groups at repeated origins reachable from $p$ by directed supply edges, including its own group. If these groups together contain at most $k$ physical rows, every physical row in them has an effective upper bound in terms of $p,k$. This allows simple descendants, changing repeated primes, and arbitrary supply from upstream origins. In particular it bounds the exponent at $p$ without a bound on any inverse-matrix denominator.

Write $Y$ for the greatest physical row in this downstream set and put $T=\log(2Y)$. Form the closed-set matrix $M$ as in the [downstream extension](erdos1052-terminal-component-determinant.md#extending-the-bound-across-several-components), and take $L=\det M$. Use the positive integers $u_q=L(M^{-1})_{pq}$ and $b=\sum_q u_q c_q$. The internal valuation at each recipient is bounded by that recipient's exponent, which is at most $T/\log 3$. The diagonal entries and absolute values of off-diagonal entries of $M$ have this same bound. Each row has dyadic cost at most $T/\log 2$, so every group cost is at most $kT/\log 2$. Expanding the determinant and cofactors of this matrix of order at most $k$ gives

$$
 \max(2,L,b,\max_q u_q)\le B=(2k(1+T))^{k+2}.
$$

Sort the $N\le k$ distinct physical rows as $x_1<\cdots<x_N=Y$, and let $v_i$ be the weight $u_q$ of the group containing $x_i$. For $0\le j<N$ the remaining logarithmic form satisfies

$$
 0<\Lambda_j=b\log 2-L\log p-\sum_{i\le j}v_i\log(1+1/x_i)
 =\sum_{i>j}v_i\log(1+1/x_i)<kB/x_{j+1}.
$$

Apply Matveev's rational linear-forms bound to the $j+2$ individual positive rational arguments. Use field degree one, coefficient parameter $B$ as permitted by (1.4), and height bounds $1,\log p,\log(2x_1),\ldots,\log(2x_j)$. The last bounds exceed both the logarithmic heights $\log(x_i+1)$ and the absolute logarithms of the respective arguments, and all height bounds exceed $0.16$. The strictly positive tail establishes nonvanishing, even with multiplicative dependencies among the arguments. Consequently $-\log\Lambda_j\le C_k\log p\,(1+\log B)\prod_{i\le j}\log(2x_i)$ with effective $C_k$. [Matveev, Corollary 2.3](https://www.mathnet.ru/eng/im314)

Write $y_i=\log(2x_i)>1$. Comparing with the upper bound on the tail gives $y_{j+1}\le D\prod_{i\le j}y_i$, where $D=C_{k,p}\log(2T)\ge1$ for an effective constant. Here $\log(2kB)$ is absorbed in $D$ since $\log B=O_k(\log(2T))$. Induction yields $y_i\le D^{2^{i-1}}$. In particular

$$
 T\le (C_{k,p}\log(2T))^{2^{k-1}}.
$$

This bounds $T$ effectively: for fixed $d=2^{k-1}$ the ratio $T^{1/d}/\log(2T)$ is increasing once $\log(2T)>d$ and tends to infinity. The [fixed-support estimate](erdos1052-fixed-support-transfer-saving.md) uses the logarithms of all primes in a fixed receiving support. Here only $\log p$ is fixed, because multiplying by one adjugate row eliminates all the other base logarithms. Keeping each physical row's logarithm separate costs at most $k$ additional arguments and places its potentially large integer weight in the coefficient parameter.

This gives a shorter derivation of the [previously established width-four transfer bound](erdos1052-width4-four-repeated-odd.md). The [width-four limit argument](erdos1052-width4-single-limit-base.md) gives, along any such hypothetical family, a subsequence on which a repeated base $p$ is fixed and all four residual row values tend to infinity. Its downstream groups lie entirely among these four residual rows. The theorem just proved bounds the row on $p$, contradicting that limit. The question of unbounded binary exponent at fixed transfer requires additional information about the binary forest.

## An obligatory bounded group at every fixed residual width

Fix a positive residual width bound $k$ and suppose there is a repeated odd base. If $a=v_2(n)\ge14$, the [least repeated prime estimate](erdos1052-terminal-prime-bounds.md#a-bound-for-the-least-repeated-prime-for-any-bounded-count) gives a repeated base $p\le\max(10^{13},200000000001k)$, since each repeated odd base occupies a residual row. Choose the least one. Its downstream set is contained in the residual rows. Taking the maximum of the one-base bound over this finite range of $p$ bounds every row downstream of $p$ in terms of $k$ alone. The bound also holds when $a<14$: the odd rows have abundance $2^{a+1}/(2^a+1)$ and number at most $a+1$, so the ordered rational-factor enumeration above gives finitely many possible lists.

This bounded part contains at least two distinct physical rows. Indeed, $p^e+1$ for an odd repeated prime power has an odd prime factor: if $e$ is even its dyadic valuation is one, while for odd $e\ge3$ the odd integer $(p^e+1)/(p+1)$ exceeds one. Any such prime differs from $p$. Its row lies in the same forest if simple and in a downstream group if repeated. In particular, when the least repeated base reaches every other repeated origin (for example in a strongly connected graph), all residual rows and the binary transfer are bounded in terms of $k$. The binary transfer divides the product of those rows by the residual valuation identities.

Along any sequence of unbounded transfers of fixed width five, pass to a subsequence on which the at least two bounded rows are fixed. The [three-growing-row theorem](erdos1052-residual-width-transfer.md#an-unbounded-transfer-needs-three-growing-rows) now forces exactly two fixed rows and exactly three growing rows. All growing repeated rows have bases tending to infinity after passing to a further subsequence, by the one-base bound. The two fixed rows constitute the full downstream set of the least repeated base. If the second row has a simple base $q$, then $p^e+1=2^c q$ and $q+1=2^d p^u$ with $u\ge0$; the lone simple row can receive only one copy. If the second row is repeated, its successor also has an odd prime factor, so the two repeated bases would have to supply each other directly. The fixed-width argument leaves both the three growing rows of this hypothetical family and the binary forests at bounded transfer to be controlled.

### Classifying the bounded two-row part

Two repeated rows cannot constitute the closed downstream pair. They would satisfy $p^e+1=2^c q^h$ and $q^f+1=2^d p^j$ with $1\le h\le f$ and $1\le j\le e$. The [mutual supply reciprocity lemma](erdos1052-k3-all-repeated-exclusion.md#three-two-or-zero-high-rows) gives $c=d=1$. If both receiving inequalities are strict, multiplication gives $p^{e-j}q^{f-h}<4$, impossible for odd primes. If $h=f$, substitution gives $p^e+3=4p^j$, so $p^j$ divides 3. Then $q^f=2p^j-1=5$, which is not a repeated prime power. The case $j=e$ is symmetric.

Hence one of the two closed rows is simple.

In the two-row equations above, a return from the simple row ($u>0$) forces exactly $(p^e,q)=(9,5)$. Indeed $p\mid 2^c+1$ by reducing both equations modulo $p$. If $c\ge2$, then $e$ is odd and $2^c\mid p+1$. Consequently $p\le2^c+1\le p+2$, and the multiple $2^c+1$ of $p$ must equal $p$. This would give $2^c\mid2$. Thus $c=1$ and $p=3$. The exponent $e$ is even. Now $3^e+3=2^{d+1}3^u$ gives $u=1$ and $3^{e-1}+1=2^{d+1}$. For odd $e-1>1$, the quotient by $3+1$ is odd and greater than one. Hence $e=2$, giving $q=5$.

Without a return ($u=0$), both bases must be Mersenne primes. In fact $q=2^d-1$. An even $e$ would give $c=1$ and $p^e+3=2^{d+1}$, whose left side is $4\bmod8$ and greater than four. For odd $e\ge3$, the odd integer $(p^e+1)/(p+1)>1$ divides $2^cq$, so it equals $q$ and $p+1=2^c$. Also $e$ must be prime: a proper odd divisor $t>1$ of $e$ would make $(p^t+1)/(p+1)$ a proper divisor greater than one of $q$. Reducing the alternating sum for $q$ modulo $2^c$ gives $e\equiv-1\pmod{2^c}$ since $q>p$ gives $d>c$. The [Mersenne anchor classification](erdos1052-two-row-mersenne-anchor.md) shows that the only pair in this branch is $(p^e,q)=(27,7)$.
