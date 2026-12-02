# Two growing simple rows at residual width five

Take the [width-five reduction](erdos1052-bounded-denominator-finiteness.md#an-obligatory-bounded-group-at-every-fixed-residual-width) with three growing physical rows $p^e,q,r$, where $e\ge2$ and $q,r$ are simple. The repeated base $p$ tends to infinity. The bounded pair is closed downstream. Both growing simple rows are therefore descendants of $p^e$ and form either a fork or a chain. All odd transfers sent to the bounded pair lie in a fixed finite set. Pass to subsequences so those exterior factors are fixed. No such family can have unbounded binary transfer.

## Logarithmic estimates for the group

Let $u+v$ count the copies returned by $q,r$ to $p$, let $d=e-u-v$, let $C$ be the sum of the three dyadic costs, and let $F$ be the product of their exterior odd factors. Cancelling internal transfers gives

$$A=(1+p^{-e})(1+1/q)(1+1/r)=2^CF/p^d.$$

We have $d\ge1$ because $1<A<2$, $C\ge3$ and $F\ge1$. Write $T=\log(2p^e)$; the largest growing row is $p^e$, and $e,C,d=O(T)$. The [ordered-row Matveev estimate](erdos1052-width5-three-growing-repeated.md#a-smooth-successor-and-three-large-row-values) gives

$$T\le(C_F\log p\,\log(2T))^4.$$

More explicitly, after each prefix of the three rows in increasing order, subtract its exact log abundance from $C\log2+\log F-d\log p$. The positive remainder is at most three divided by the next row. Matveev bounds that row's logarithm by $O_F(\log p\log(2T))$ times the product of $\log(2x)$ over the prefix rows $x$. Three applications yield the fourth power above. In particular $T$ and $e$ are at most a fixed power of $\log p$ as $p\to\infty$.

We will use the following comparison. Replace $p$ in the form for $\log A$ by $p+B$, where $p+B$ is a power of two times a fixed odd number and $B>0$ is at most a fixed power of $\log p$. The resulting form is $\log A-d\log(1+B/p)$. We may also subtract one exact term $\log(1+1/x)$ with $x$ at most a fixed power of $\log p$. If this form is strictly negative, its absolute value is at most $dB/p$. The logarithms of $2,F,p+B$ have fixed prime support and, after expansion, their coefficients are polynomial in $T$. The optional additional rational logarithm has height $O(\log(2T))$ because $T\ge\log p$. Thus [Matveev](https://www.mathnet.ru/eng/im314) gives $\log p\ll_F (\log(2T))^2$, contradicting the preceding bound on $T$ as $T\to\infty$. The implicit constants also depend on the fixed odd part of $p+B$ and on the fixed powers in the hypotheses.

## Odd exponent and a chain

Write $p^e+1=2^c F_1 q$, $q+1=2^s F_2 p^u r$ and $r+1=2^t F_3 p^v$, with $F_i$ fixed odd. Since $2^c\le p+1$ and $e\ge3$, $q\gg_F p^{e-1}>p+1$ eventually. Thus $p+1=2^cK$ with fixed odd $K\mid F_1$, and $(p^e+1)/(p+1)=Hq$, where $H=F_1/K$. Reducing modulo $p$ gives $Hq\equiv1$, so $u>0$ would force $p\mid H+1$. Hence $u=0$ eventually. Reducing the alternating quotient modulo $2^c$ gives $H(q+1)\equiv e+H\pmod{2^c}$. Since $2^c=(p+1)/K$ exceeds $e+H$ eventually, $2^s\le e+H$. It follows that $r\gg_F p^{e-1}/(e+H)$. All three physical rows exceed $p^{3/2}$ eventually. Consequently $\log A<3p^{-3/2}<d\log(1+1/p)$, so the comparison with $B=1$ excludes the chain.

## Odd exponent and a fork

Write $p^e+1=2^c F_1qr$, $q+1=2^s F_2p^u$, $r+1=2^t F_3p^v$. If either child returns, say $u>0$, the [mutual supply reciprocity lemma](erdos1052-k3-all-repeated-exclusion.md) gives $c=s=1$. Then $q\ge2p-1>p+1$ and the unbounded odd part of $p+1$ must contain $r$. Consequently $p+1=2K r$ with fixed $K\mid F_1$, and $(p^e+1)/(p+1)=Hq$ for fixed $H=F_1/K$. Reduction modulo $p$ gives $p\mid H+1$, impossible. Hence $u=v=0$, $d=e$, and $Q=q+1$, $R=r+1$ are powers of two times fixed odd numbers.

Both children cannot divide $p+1$: after removing that divisor, $(p^e+1)/(p+1)$ would divide the bounded odd product $F_1$. If exactly one child $q$ divides $p+1$, write $p+1=Uq$, $U=2^cK$, and $(p^e+1)/(p+1)=Hr$ with fixed odd $K,H$. Here $r\gg_F p^{e-1}$, so $R=2^t F_3$ is divisible by $2^c$ eventually. Reducing the alternating quotient modulo $2^c$ gives $2^c\mid e+H$. Thus $U\le K(e+H)$ and $p+(1+U)=UQ$ has fixed odd part. Moreover

$$\log A\le p^{-e}+U/(p+1)+1/r\le U/p+O_F(p^{-2}).$$

Since $U$ is polylogarithmic in $p$ and $e\ge3$, this is smaller than $e\log(1+(1+U)/p)$ eventually. Apply the comparison with $B=1+U$.

If neither child divides $p+1$, put $P=p+1=2^cK$. Then

$$((P-1)^e+1)/P=H(Q-1)(R-1)$$

with fixed odd $K,H$. Reducing modulo $2^{\min(c,s,t)}$ gives $e\equiv H$. When $e\ne H$, it follows that one of $Q,R$ is $O_F(e+H)$ since $2^c\gg_F p$. Relabel so $q=O_F(e+H)$. The product equation gives $r\gg_F p^{e-1}/(e+H)>p^{3/2}$ eventually. Subtract $\log(1+1/q)$ before applying the comparison with $B=1$: the two remaining log abundances sum to less than $e\log(1+1/p)$.

It remains to consider $e=H$, a fixed odd integer at least three. As $P,Q,R$ grow, the last displayed polynomial identity gives $HQR/P^{e-1}\to1$. This ratio is a fixed rational times an integral power of two, hence $HQR=P^{e-1}$ eventually. Consequently

$$H(Q+R-1)=eP^{e-2}-{e\choose2}P^{e-3}+\cdots.$$

For $e>3$, relabel so $Q<R$. Then $Q\le P^{(e-1)/2}/\sqrt H=o(P^{e-2})$, giving $HR/(eP^{e-2})\to1$. Again $HR=eP^{e-2}$ eventually, while the displayed right side is strictly less than $eP^{e-2}$ for large $P$. For $e=H=3$, $QR=P^2/3$ and the displayed identity gives $Q+R=P$ exactly. This contradicts $4QR\le(Q+R)^2$. This exhausts the odd fork.

## Even exponent

Every direct simple recipient of $p^e+1$ has prime base $1\bmod4$ when $e$ is even. This bounds all three costs in a fork. In a chain, it fixes the first two costs and leaves a fixed-coefficient equation $p^e+K=C_0 2^t$. The [even-exponent proof](erdos1052-width5-two-simple-even.md) gives finiteness by an $S$-unit equation. Together the two parity cases exclude unbounded transfer with two growing simple rows.

The [transfer bound through five residual rows](erdos1052-width5-transfer-bound.md) combines the cases.
