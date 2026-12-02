# Both signed factors need two terminals at a twice-prime exponent

Fix binary transfer $D>1$ whose prime divisors are all non-Wieferich for base two. For every sufficiently large prime $\ell$, a unitary perfect number with $a=2\ell$ must have at least two binary simple terminals below each signed factor of the noninitial seed layer. Thus it has at least four binary simple terminals, or at least five when $5\nmid D$. This result allows arbitrary width and uses no bound on terminals in either signed factor.

Write $b=(\ell-1)/2$, $x=2^b$, and $S_\pm=2x^2\pm2x+1$. The coprime factors $S_+S_-=2^{2\ell}+1$ have exactly one factor five in total for $\ell\ne5$. Call the undivided factor raw and the other factor after dividing by five scaled. All their prime factors have order $4\ell$ for base two, since the only possible smaller order is four, at five. For large $\ell$ they exceed $D$ and are distinct simple seed roots. Each composite signed factor therefore already has two terminals. It suffices to treat a signed factor which is a single simple prime.

## An early fork from a fractional residual

Consider an unbranched prefix of simple vertices, so every odd successor consists of repeated output $u_i$ and at most one simple child. While this child exists write $p_i+1=2^{c_i}u_i p_{i+1}$, and write $C_i,U_i$ for the cumulative dyadic cost and product of repeated output strictly above $p_i$. Suppose the root has the form
\[
 p_0=\frac{2^A Y}{E}+e_0,\qquad 0<e_0\le1,
\]
where $Y,E$ are positive odd integers. Then
\[
 p_i=\frac{2^{A-C_i}Y}{EU_i}+e_i,
 \qquad e_{i+1}=\frac{e_i+1}{2^{c_i}u_i}.
 \tag{1}
\]
Whenever $C_i\le A$, the reduced denominator $d_i$ of $e_i$ divides $EU_i$. Here $E$ is always one, five, or a divisor of $D$ already spent before the starting row. Thus $EU_i\le K=5D$, its prime divisors are non-Wieferich, and none can be a simple vertex on the path: they are repeated bases or the initial seed root five, already supplied in the separate initial layer.

Once $e_i<1$, it stays strictly between zero and one. During a pure block its denominator $d>1$ is fixed, and the odd numerators run backwards through the multiplication-by-two cycle modulo $d$. A full cycle takes $L=\operatorname{ord}_d(2)$ dyadic bits. If $q$ is the largest prime divisor of $d$, lifting gives $v_q(2^L-1)=v_q(d)$: the orders at the powers of smaller primes have order coprime to $q$, and the non-Wieferich condition makes the lifting equality exact at the $q$-part. The whole cycle satisfies $2^L p'=p+(2^L-1)e_i$, a nontrivial translation modulo $q$. Within $q$ cycles a simple vertex would be divisible by $q$, which is impossible. Each pure block therefore spends fewer than $d^2\le K^2$ bits.

For safety, take $L_0=\lceil\log_2(2K)\rceil$ and consider rows with $A-C_i\ge L_0+\lceil\log_2(KD)\rceil+1$. Writing (1) with denominator $EU_i$, the numerator of $p_i+1$ is $2^{A-C_i}Y+EU_i(e_i+1)$, where the second term is a positive integer at most $2K$. Thus $c_i\le L_0$. The odd part exceeds $D$, so a row in this range cannot be terminal. If there is no fork, its simple child exists and $u_i$ spends only repeated transfer. In particular at most $\Omega(D)$ edges are charged. Starting with $e_i<1$ at cost $C_i$ bounded independently of $A$, the pure blocks and charged edges together can spend at most
\[
 (\Omega(D)+1)K^2+\Omega(D)L_0
\]
bits before a fork or exit from the safe range. At a first exit, the last edge costs at most $L_0$, so the residual denominator calculation is still valid at the child. For large $A$ this budget cannot reach an exit. A finite unbranched chain cannot terminate inside the safe range either. Therefore it must fork, at bounded total cost.

## The scaled and raw signs

For the scaled prime use $A=b+1$, $Y=x\pm1$, $E=5$ and $e_0=1/5$. The preceding argument forces a fork at bounded dyadic depth. The plus or minus sign here is whichever has $5\mid S_\pm$.

For the raw prime use $A=b+1$, $Y=x\pm1$, $E=1$ and $e_0=1$. The pure unit skeleton is $p_j=1+2^jY$ with $j$ descending from $b+1$ to $1$. For $j\ge2$ its odd successor is $1+2^{j-1}Y$. Before a fork a repeated factor $q\mid D$ occurs exactly when this expression is zero modulo $q$. If $q\mid Y$ this is impossible, and otherwise its solutions, if any, repeat with period $\operatorname{ord}_q(2)$. Thus if the unit skeleton is interrupted by repeated output at any $j\ge2$, its first such interruption occurs within $\max_{q\mid D}\operatorname{ord}_q(2)$ rows from the top. An odd successor in that portion exceeds $D$, so under the no-fork assumption there is a simple child. At that child $e_i<1$ at bounded cost, and the preceding argument forces a fork.

It remains to consider the unit skeleton with no repeated interruption at $j\ge2$. For the minus sign, if $b$ is not a power of two, put $b_0=2^{v_2(b)}$ and take a prime $q\mid2^{b_0}+1$. Then $x\equiv-1\pmod q$, so $p_{2b_0-1}=1+2^{2b_0-1}(x-1)$ is a larger multiple of $q$. If $b$ is a power of two, the raw minus sign at large $b$ requires $b\equiv0\pmod4$. Write $b=2^t$. Primality of $\ell=2^{t+1}+1$ gives $t+1$ a power of two, so $t$ is odd and $b+1$ is divisible by three. Then the final $p_1=2^{b+1}-1$ is composite. These contradictions force a fork in the minus sign.

For the plus sign, the odd successor of $p_1=2x+3$ is $2^{b-1}+1$. If there is no fork here, it has the form $Hq$ for a repeated factor $H\mid D$ and one simple prime $q$, since for large $b$ the odd successor exceeds $D$. If $H>1$, restart at $q$ with $A=b-1$, $Y=1$, $E=H$ and $e_0=1/H$, again forcing a fork. If $H=1$, $q$ is prime Fermat. Its odd successor is $2^{b-2}+1$. At this odd index, a composite index gives two large simple primitive factors from distinct divisor layers. A prime index gives two large simple factors if its top quotient by three is composite. If the quotient is instead prime, its odd successor is the same quotient at index two smaller. After at most two such steps the index is composite, since among three consecutive odd indices one is divisible by three and all exceed three. This is the [local initial-layer descent](erdos1052-prime-index-pure-stem.md#the-number-of-incomparable-primes-at-a-large-dyadic-phase), and its large simple primes belong to two branches in the original forest. Thus the raw plus sign also has two terminals.

The initial factor five, when simple, supplies an additional terminal in a component disjoint from both signed factors. If three is repeated then five itself is terminal, and otherwise its simple child three is terminal. This proves the claimed total.

## The Wieferich budget

For a general fixed $D$, the argument applies separately to either signed half whenever that half's repeated output is supported on non-Wieferich primes. The only other denominator prime in the proof is five, which is non-Wieferich. More precisely, a half with just one terminal must have a pure block at which the largest denominator prime $q$ has $v_q(d)<v_q(2^{\operatorname{ord}_q(2)}-1)$: otherwise the same translation obstruction bounds every pure block. Such a $q$ is a Wieferich prime in the repeated output of that half. If $w(D)$ counts Wieferich factors of the binary transfer with multiplicity, at most $\min(2,w(D))$ signed halves can have just one terminal. The transfers of the two halves spend disjoint valuation units. Thus the binary terminal count is at least
\[
 4-\min(2,w(D))+\mathbf1_{5\nmid D}
\]
at sufficiently large prime $\ell$.

## Many incomparable children from the raw successor

There is a separate size bound which does not require the non-Wieferich hypothesis. Suppose the raw signed factor is prime and $\ell$ tends to infinity at fixed $D$. Its odd successor is $\Phi_3(2^b)$ in the plus sign and $\Phi_6(2^b)$ in the minus sign. In the plus case write $b=b_0 n$ with $b_0=3^{v_3(b)}$. In the minus case take $b_0=2^{v_2(b)}3^{v_3(b)}$. The cyclotomic factorisations of $(2^{3b}-1)/(2^b-1)$ and $(2^{3b}+1)/(2^b+1)$ give orders $3b_0d$ and $6b_0d$ respectively, for each divisor $d\mid n$.

At least $\lceil\tau(n)/2\rceil$ of these divisors satisfy $d\ge\sqrt n$. The [primitive-prime argument](erdos1052-one-terminal-chain.md#a-uniform-bound-from-the-divisor-layers) gives a distinct prime of the corresponding order for each of those divisors, because the orders all exceed six for sufficiently large $b$. Each prime is at least $3\sqrt b+1$, hence exceeds $D$ and is a simple child of the raw signed root. Together with a root of the scaled signed half there are at least $1+\lceil\tau(n)/2\rceil$ pairwise incomparable simple primes at this scale. When the raw half is composite instead, the two halves supply at least three incomparable seed roots of size at least $4\ell+1$.
