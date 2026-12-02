# The least moving base among repeated rows has even exponent

Fix a bound on the number of residual physical rows. Consider a family with fixed rows and growing rows along a subsequence, where every growing row is repeated and its base tends to infinity. Assume the three conditions below, as in the [bounded downstream reduction](erdos1052-bounded-denominator-finiteness.md#an-obligatory-bounded-group-at-every-fixed-residual-width).

- Fixed rows have constant prime powers.
- The odd outputs from growing rows go to residual bases. Copies delivered to any one fixed row cannot exceed its fixed exponent.
- Incoming copies from the binary forest may still enter growing repeated rows.

Pass to a further subsequence fixing the odd exterior factor $F_i$ sent by each growing row to the fixed rows. Every growing row must supply a growing base: a growing $p^e$ with $e\ge2$ satisfies $p^e+1> (p+1) F_i$ eventually, whereas $2^{v_2(p^e+1)}\le p+1$. Call a growing row high if its dyadic cost exceeds one. A high row has odd exponent and base $3\bmod4$.

## The least growing prime

Let $p$ be the least growing base. Its exponent must be even eventually. Otherwise pass to a subsequence on which the exponent $e$ is odd. Then $p+1\mid p^e+1$, and every odd prime factor of $p+1$ is at most $(p+1)/2<p$. Thus all of its odd part is delivered to fixed rows and divides $F_p$. In particular $p+1$ has prime support in the fixed set consisting of 2 and the prime factors of the exterior products.

Take the set of growing bases reachable by directed supply from $p$, including $p$. Each odd factor exported from this set goes to a fixed row, since a growing recipient would be reachable and hence included. This is precisely the bounded-exterior situation of the [smooth-successor argument](erdos1052-width5-three-growing-repeated.md#a-smooth-successor-and-three-large-row-values). For completeness, on any forward closure of at most $k$ repeated rows let $X$ and $Y$ be the least and greatest physical row values and $T=\log(2Y)$. With $M=\operatorname{diag}(e_i)-V$ on the closure, its determinant $\Delta$ and the positive weights $u_i=\operatorname{adj}(M)_{pi}$ satisfy

$$
 b\log2+\sum_i u_i\log F_i-\Delta\log p
 =\sum_i u_i\log(1+1/x_i),\qquad b=\sum_i u_i c_i<3\Delta\log p.
$$

Here the same backwards absorption proof works for a reducible closure, because each state can reach external demand backwards and $p$ reaches every state forwards. All coefficients are $O_k((1+T)^k)$ by the determinant and cofactor expansions. The [ordered-prefix estimate](erdos1052-bounded-denominator-finiteness.md#fixed-physical-width-and-one-fixed-repeated-base), retaining the fixed logarithms from $F_i$, gives $T\le (C_{k,F}\log p\log(2T))^{2^{k-1}}$. In this closure $X\ge p^2$ since $p$ was least and all exponents are at least two. Subtract $\Delta\log(1+1/p)$ from the right-hand side and replace $\log p$ by $\log(p+1)$ on the left. The result is negative for large $p$ because the original positive tail is below $b/X<3\Delta\log p/p^2$. Its absolute value is below $\Delta/p$. Expanding $p+1$ over its fixed prime support gives a nonzero fixed-base logarithmic form with coefficients $O_{k,F}((1+T)^{k+1})$. [Matveev's lower bound](https://www.mathnet.ru/eng/im314) implies $\log p\ll_{k,F}1+\log T$. This contradicts the preceding upper bound on $T$ for $T\to\infty$.

An odd prime dividing an even power plus one is $1\bmod4$. Thus the least growing row is low, and some other growing row is low as well: its base is a recipient of the least row and is $1\bmod4$. If all growing rows are low, the total residual dyadic cost is bounded and so is the binary transfer. In particular with four growing repeated rows and unbounded transfer there can be only one or two high rows.

## If only two growing rows are low

Write $p^e$ for the least growing row **by base**, and $q^f$ for the other low row. All high bases are $3\bmod4$, so the only growing recipient of the even power $p^e$ is $q$. In particular $q\equiv1\pmod4$ and $p^e+1=2F q^v$, $1\le v\le f$.

If $f$ is even, $q$ must likewise supply $p$ as its only growing recipient. Write $q^f+1=2G p^u$ with $1\le u\le e$. If $u<e$ and $v<f$, multiplying the equations gives $pq<4FG$. If $v=f$, substitution gives $p^u\mid2F+1$. If $u=e$, it gives $q^v\mid2G+1$. All three alternatives contradict the growth of the bases. Hence $f$ is odd.

The factor $q+1$ divides $q^f+1$ and has dyadic valuation one. Its odd part grows and must have a growing prime factor. This cannot be $p$, because reducing $p^e+1=2Fq^v$ modulo $p$ would then give $1\equiv 2F(-1)^v\pmod p$, contradicting $p\to\infty$. Therefore some high base $h$ divides $q+1$, and $p<h<q$. The row $q^f$ sends to $h$, so $h$ cannot send back to $q$ by [quadratic reciprocity](erdos1052-k3-all-repeated-exclusion.md). These are necessary graph restrictions even when many growing high rows are present. The width-six argument below uses the classification of the fixed pair to exclude the two-high case.

## The two fixed pairs exclude two high rows

Now suppose there are four growing repeated rows and the fixed pair is $(9,5)$ or $(27,7)$ as in the [two-row anchor classification](erdos1052-two-row-mersenne-anchor.md). The fixed simple row is already fully supplied by the fixed repeated row. Thus all exterior odd output from the four growing rows goes to 3, with total product at most $27$. We show that exactly one of the four rows can be high along a family of unbounded transfer.

Suppose two are high. By the two-low analysis above, $p^e$ has even exponent, its only growing recipient $q$ is a low base with odd exponent $f\ge3$, and $q>p$. Also $3\nmid p^e+1$ since $p\ne3$. Hence $p^e+1=2q^v$. Write $e=2^t m$ with $m$ odd. Then $p^{2^t}+1$ has dyadic valuation one and has $q$ as its only odd factor. Lifting the exponent at $q$ gives $p^e+1\le (p^{2^t}+1)m$, impossible for $m>1$. Thus $e=2^t$ with $t\ge1$.

In fact $v=1$. If an odd prime $l$ divides $v$, substituting $x=p^{e/2}$ and $y=q^{v/l}$ into Størmer's theorem on $x^2+1=2y^l$ excludes this case. [Abu Muriefah and Arif, Lemma 1](https://doi.org/10.1017/S0004972700031580)

If $v$ is even then $e=2$ is impossible since $q^v\ge q^2>p^2$. Otherwise $4\mid e$. With $a=p^{e/4}$ and $b=q^{v/2}$ we would have $a^4+1=2b^2$. This gives the rational point $(2a^2,4ab)$ on $Y^2=X^3+4X$. That curve has rank zero and rational torsion generated by $(2,4)$ of order four; its finite rational points have $X=0$ or $2$. This contradicts $a>1$. [LMFDB, curve 32.a4](https://www.lmfdb.org/EllipticCurve/Q/32/a/4)

Consequently $q=(p^e+1)/2$, so $q\equiv1\pmod3$. The odd factors of $q+1$ are all high bases: 3 does not divide it, $p\nmid q+1$ for $p>3$ since $2q\equiv1\pmod p$, and $q$ cannot supply itself. Their product with multiplicities is $(q+1)/2>1$. At least one of the two high bases is supplied by $q$ and does **not** divide $q+1$. Indeed, otherwise every growing recipient of $q^f+1$ outside $p$ would divide $q+1$. For each of those odd primes $r$, lifting the exponent gives $v_r(q^f+1)=v_r(q+1)+v_r(f)$. No exterior factor 3 is available since $q\equiv1\pmod3$. Allowing the entire capacity $p^e$ at $p$ yields $q^f+1\le(q+1)f p^e=(q+1)f(2q-1)$, impossible uniformly for $f\ge3$ as $q$ grows, since $q^{f-2}/f\ge q/3$. Thus $(q+1)/2=h^a$ for a single high base $h\equiv3\pmod4$, and $q$ also supplies the other high base $g$.

If $4\mid e$, then $h^a=(p^e+3)/4\equiv1\pmod4$. Thus $a$ is even and $p^e+3=(2h^{a/2})^2$, which lies strictly between the consecutive squares $(p^{e/2})^2$ and $(p^{e/2}+1)^2$. Hence $e=2$. Now $h^a=(p^2+3)/4<p^2<h^2$, forcing $a=1$. In particular $h=(p^2+3)/4\equiv1\pmod3$. Its odd-exponent successor cannot send to 3, and reciprocity prevents it from returning to $q$. If it had a sole moving recipient, the sole-recipient argument would give $h+1=2^c$. This would make $p^2+7=2^{c+2}$, impossible for a growing $p$ by the Ramanujan–Nagell theorem. [Nagell's proof](https://doi.org/10.1007/BF02592006) · [Lean formalisation](https://arxiv.org/abs/2604.09808)

Therefore $h$ supplies both $p$ and $g$. Both $h$ and $q$ supply the high base $g$, so reciprocity prevents $g$ from returning to either one. It must supply $p$, its sole possible growing recipient. At most one copy of $p$ is available there because $e=2$ and $h$ already supplies one. If $k\ge3$ is the high row's odd exponent then $g^k+1\le27(g+1)p$, contradicting $g>p\to\infty$. This eliminates two high rows for both fixed pairs.

The elliptic calculation has the following PARI/GP replay.

```gp
E=ellinit([0,0,0,4,0]);
if(ellrank(E)[2]!=0 || elltors(E)!=[4,[4],[[2,4]]],error("rank or torsion"));
if(ellmul(E,[2,4],2)!=[0,0],error("doubling"));
```

## One high row must supply both non-donors

Write the high row as $z^g$, with $g\ge3$ odd, and put $c=v_2(z+1)\to\infty$. The other three growing rows each have dyadic cost one. The fixed pair has abundance $4/3$ or $32/27$ and total dyadic cost two or five, respectively. The residual identity gives $D/2^c\to24$ or $216$, respectively. If $z\mid D$ on a subsequence, the odd integer $(D/z)((z+1)/2^c)$ has the same limit, which is even. Thus $z\nmid D$ eventually, and the low rows of odd exponent supply all $g$ copies of $z$. The least growing base has even exponent, so there are at most two donors.

Every low row reaches $z$. Otherwise its forward closure would consist of $m$ low rows. Multiplying their equations would give the integer net incoming product $2^m\prod_i F_i/\prod_i(1+1/x_i)$, strictly below its integral limit as all the row values grow. In particular, when there is just one donor, it lies in the forward closure of $z$, by following a path from any of its recipients back to $z$.

We use the forward closure of $z$. Write $x_i$ for its physical rows and $u_i$ for the adjugate weights at $z$ introduced above. They satisfy $0<u_i\le u_z$ by the [backwards-chain bound](erdos1052-terminal-component-determinant.md#the-valuation-matrix-and-its-inverse). The same proof applies to a forward closure, since visits to $z$ from any start can be counted conditionally on the first visit. The coefficients $u_i,\Delta$ are bounded by a fixed power of $\log z$, by the ordered-prefix bound at $z$ and the cofactor estimates. Throughout this proof, a power of $\log z$ always means a power with an absolute exponent and implicit constant for the given fixed pair.

Suppose first that $z$ has only one growing recipient. The sole-recipient argument shows $z+1=2^c H$ for a fixed power $H$ of 3 after passing to a subsequence. Let $L=b\log 2+\sum_i u_i\log F_i-\Delta\log(z+1)$ be the resulting form on fixed primes. Exactly
$$
L=\sum_i u_i\log(1+1/x_i)-\Delta\log(1+1/z).
$$
The recipient has row value $\gg z^{g-1}$ since the dyadic factor is at most $z+1$ and the exterior factor is bounded. If there are two donors, one row value is at least $2z^2-1$ and the other is at least $2z-1$. Moreover $u_z/\Delta\le1+o(1)$: the unshifted logarithmic identity gives $u_z(c\log2-\sum_i 1/x_i)\le\Delta\log z$, and $c\log2=\log z+O(1)$. The positive sum in $L$ is then at most $(1/2+o(1))\Delta/z$. Thus $L$ is nonzero and of size $O(\Delta/z)$, contradicting Matveev. Two donors would leave only one possible recipient by reciprocity, so there must be exactly one donor.

Hereafter assume one donor, of physical row value at least $2z^g-1$. For a sole recipient there is at most one other row $x$ in the closure. We also consider $z$ with **two** recipients when $z+1=2^c H$. In that case the product of the two receiving row values is $\gg z^{g-1}$. In either case all but at most one row are larger than any fixed power of $\log z$.

If $L\ne0$, its fixed-support bound forces one row $x$ to be at most a fixed power of $\log z$, since $|L|\le\sum_i u_i/x_i+\Delta/z$. The other rows are then at least a constant times $z^2$ divided by a fixed power of $\log z$. Subtract $u_x\log(1+1/x)$ from $L$. This new form is nonzero because the base of $x$ differs from 2 and 3 and divides the denominator of $1+1/x$. Its height as a rational argument is $O(\log\log z)$, and the absolute value of the form is $O(\Delta/z)$. Matveev again gives a contradiction.

For $L=0$, the following argument treats a sole recipient or $g\ge5$. In this case $b=c\Delta$, by multiplicative independence of 2 and 3. Therefore $u_z<\Delta$ because the closure contains a low row. All its weights divided by $\Delta$ are below one. Some row other than $z^g$ and its donor has value $x=O(z)$, since the total normalised positive sum equals $\log(1+1/z)$. The weight ratio $\lambda=u_x/\Delta$ is at least the reciprocal of a fixed power of $\log z$. Positivity of every term also gives $x\gg\lambda z$.

With two recipients and $g\ge5$, the other recipient has row value $\gg z^{g-2}$ by the product bound and $x=O(z)$. With a sole recipient and $g\ge5$, that recipient is $\gg z^{g-1}$. The case $g=3$ with a sole recipient of base $p$ has
$$
z^2-z+1=Jp^v
$$
for a fixed power $J$ of 3, since $z+1=2^cH$ divides $z^3+1$. If $p^v$ fills the recipient's capacity, its normalised abundance term is
$$
\frac{u_p}{\Delta}\log(1+J/(z^2-z+1))=Bz^{-2}+Bz^{-3}+O(z^{-4}),\qquad B=Ju_p/\Delta .
$$
If $p^v$ falls short of that capacity, the term is $O(1/(z^2p))$. Here $p$ exceeds every fixed power of $\log z$: apply Matveev to the nonzero form $v\log p+\log J-2\log(z+1)$, whose absolute value is $O(1/z)$. The logarithmic height of $p$ and the coefficient bound give $\log z\ll (1+\log\log z)\log p$.

Set $B=0$ except in the full-capacity case just described. The donor and high row contribute $O(z^{-3})$. At precision $z^{-2}$ all known terms other than the one at $x$ therefore contribute $Bz^{-2}$ with error $o(z^{-2}(\log z)^{-N})$ for each fixed $N$. The expansion at $x\gg\lambda z$ now gives
$$
x=\lambda z+\frac{\lambda-1}{2}+\lambda B+o((\log z)^{-N}).
$$
For example, solve for $1/x$ in $\lambda(1/x-1/(2x^2)+O(x^{-3}))=z^{-1}-(1/2+B)z^{-2}+o(z^{-2}(\log z)^{-N})$, increasing $N$ to absorb the reciprocal powers of $\lambda$. The rational expression has denominator bounded by a fixed power of $\log z$, so $x$ equals it exactly for large $z$.

With that equality,
$$
\lambda\log(1+1/x)
=z^{-1}-(1/2+B)z^{-2}
+\left((1/2+B)^2+\frac1{12\lambda^2}\right)z^{-3}
+O(z^{-4}(\log z)^{O(1)}).
$$
The cubic coefficient exceeds $1/3$ by at least the reciprocal of a fixed power of $\log z$, since $\lambda<1$ and $\lambda=u_x/\Delta$ has a denominator bounded by such a power. If $B>0$, the full recipient contributes $Bz^{-2}+Bz^{-3}+O(z^{-4})$. If $B=0$, all other terms contribute positively and can be dropped for this comparison. In either case the normalised sum exceeds $\log(1+1/z)$, contradicting $L=0$.

Consequently one donor supplies the full exponent at $z$, and $z$ sends to both non-donors. If $z+1$ has a growing prime factor, exactly one of the two non-donors divides it, since the other must supply a primitive prime at order $2g$. Each divisor $d>1$ of $g$ needs a primitive prime at order $2d$ by Bang–Zsigmondy. Neither 3 nor the baseline factor of $z+1$ can be such a prime. Thus $g$ is prime in this branch. If instead $z+1$ has fixed prime support, the remaining case has $g=3$ and $L=0$.

### Excluding the smooth cubic

In the two-recipient cubic with $L=0$, write $z+1=2^c3^a$. If $a>0$, then $z\equiv-1\pmod3$, and
$$
v_3(z^3+1)=a+1.
$$
Since $b=c\Delta$, the sum of the three low weights is $c(\Delta-u_z)$ and is at most $3u_z$. Hence $u_z/\Delta\to1$. The coefficient of $\log 3$ in $L$ is at least $(a+1)u_z-a\Delta>0$ for large $z$, contradicting $L=0$. Thus $z=2^c-1$ is a Mersenne prime, with $c$ odd eventually, and $z\equiv1\pmod3$. Vanishing of the coefficient of $\log 3$ now implies $F_i=1$ throughout the closure, which contains all four growing rows.

The two receiving bases divide $z^2-z+1\equiv3\pmod4$, so at least one is $3\bmod4$. If both are $3\bmod4$, their exponents are even because their costs are one. They cannot supply one another or $z$, and their only moving recipient is the donor base $q$. Their equations are therefore $x_1+1=2q^j$ and $x_2+1=2q^k$ for positive distinct $j,k$. The donor equation and the high row give the other two row values at least $2z^3-1$ and $z^3$. If $q\ge z$, one receiving row is at least $2z^2-1$ and the other is at least $2z-1$. All normalised weights are at most one, so the positive sum in the shifted form is at most $(1/2+o(1))/z$, contradicting $L=0$. Thus $q<z$. Neither receiving base can divide $q+1$, since reduction of its equation modulo that base would give $1\equiv 2(-1)^j$ or $1\equiv 2(-1)^k$ modulo a growing prime. The donor has odd exponent, so $q+1$ has an odd factor among the remaining bases or 3. The factor cannot be $z>q$ or 3, a contradiction.

The smooth cubic therefore requires two receiving bases of opposite residue classes modulo four, with the $3\bmod4$ recipient having even exponent.

The donor must also send to both receiving bases. Suppose it sends only to $z$ and one other base $s$, and call the other recipient of $z$ by $r$. The odd part of $q+1$ can contain at most one of $s,z$, since the top primitive prime needs a recipient outside that baseline. It must contain at least one, since $F_q=1$ and the cost is one. If $q+1=2s^j$, then $z$ is the only possible primitive prime at every order $2d$ for each divisor $d>1$ of the exponent $\ell$ at $q$. Thus $\ell$ is prime. Lifting the exponent gives
$$
\frac{q^\ell+1}{q+1}=s^{v_s(\ell)} z^3.
$$
Since $q\equiv1\pmod4$, the left side is $1\bmod4$, so $v_s(\ell)>0$. Thus $\ell=s$ and the primitive order at $z$ gives $s\mid z-1$. But $s\mid z^3+1$ as well, impossible.

Hence $q+1=2z^j$. The only recipient outside this baseline is $s$, so the same distinct-order argument again makes $\ell$ prime. The full incoming exponent at $z$ and odd lifting give $3=j+v_z(\ell)$, so $j\ge2$ and $q\gg z^2$. If $q$ sends $a$ copies to $s$, then
$$
s^a=\frac{q^\ell+1}{(q+1)z^{v_z(\ell)}}\gg q^2,
$$
using $z^{v_z(\ell)}\le\ell$ and $q^{\ell-3}/\ell\ge1/3$. Thus the high row, the donor row and the row at $s$ all have size $\gg z^3$. The identity $L=0$ forces $r^f=O(z)$, where $f$ is the exponent at $r$. This row is too small to supply $q$, and the binary transfer $D=O(z)$ is too small as well. Reciprocity forbids the high row from supplying $q$, so the row at $s$ supplies all of $q^\ell$. Its equation is $s^e+1=2q^\ell r^b$ with $0\le b\le f$. Reducing modulo $s^a$, and using $q^\ell\equiv-1\pmod{s^a}$, gives $s^a\mid 2r^b+1$. The divisor is $\gg z^4$, while the divisible positive integer is $O(z)$, a contradiction.


It remains to consider a donor sending to both non-donors. Write their physical row values as $x\le y$. The zero form gives $x=O(z)$, as the high row and donor have values $\gg z^3$. For some fixed $C$, one also has $y\le z^2(\log z)^C$ eventually. To see this, if $y>z^2(\log z)^C$, the normalised abundance term for $y$ is at most $z^{-2}(\log z)^{-C}$. The other two larger terms are $O(z^{-3})$. With $\lambda=u_x/\Delta$, the second-order expansion used above then gives
$$
x=\lambda z+(\lambda-1)/2+O((\log z)^{K-C}),
$$
where $K$ is fixed independently of $C$, since both the reciprocal of $\lambda$ and the coefficient denominator are bounded by fixed powers of $\log z$. Choosing $C$ sufficiently large forces exact equality. Its cubic coefficient then gives $\lambda\log(1+1/x)>\log(1+1/z)$, contradicting $L=0$.

Write $q^\ell+1=2z^3 P Q$, where $P,Q$ are the powers the donor supplies to the two non-donors, both nontrivial. Their capacity gives $xy\ge (z^2-z+1) P Q$, hence $q^\ell=O(z^4(\log z)^C)$. If $\ell=3$, then $z^3$ divides one of $q+1,q^2-q+1$, since their greatest common divisor divides 3. This gives $q\gg z^{3/2}$ and contradicts the preceding bound. Thus $\ell\ge5$ and $q\ll z^{4/5}(\log z)^C$, using an enlarged $C$ if needed.

Name the two non-donors $p\equiv3\pmod4$ and $r\equiv1\pmod4$. If $p\mid q+1$, the quotient $(q^\ell+1)/(q+1)$ has valuation $v_p(\ell)$ at $p$ and valuation three at $z$ because $q<z$. The quotient is $1\bmod4$, since $q\equiv1\pmod4$ and $\ell$ is odd. It follows that $v_p(\ell)$ is odd, as $r\equiv1\pmod4$. The only possible primitive primes for divisors $d>1$ of $\ell$ are $z,r$, since $p$ is in the baseline. Thus $\ell$ is prime or a prime square, and $v_p(\ell)$ odd forces $\ell=p$. The order of $q$ modulo $z$ is then $2$ or $2p$. The first would imply $z\mid q+1$, impossible, so the order is $2p$. Consequently $p\mid z-1$, contrary to $p\mid z^3+1$.

It follows that $q+1=2r^j$ with $j>0$, so $r<q$. The row at $r$ cannot have even exponent. If it did, its only possible moving recipient would be $q$, as $p,z$ are $3\bmod4$. Its equation $r^f+1=2q^k$ would then give $1\equiv2(-1)^k\pmod r$ since $r\mid q+1$. The row at $r$ is therefore odd and low and must send to both $p,q$. Since $r<q$, its baseline is $r+1=2p^i$ with $i>0$. In particular $p$ is the least growing base.

Write the remaining two equations as $p^E+1=2q^m r^n$ and $z^2-z+1=p^u r^v$. Let
$$
\Lambda_1=(E-i(jm+n))\log p-(1+(j+1)m+n)\log2 .
$$
Substituting $r=2p^i-1$ and $q=2r^j-1$ gives
$$
\Lambda_1=(jm+n)\log(1-1/(r+1))+m\log(1-1/(q+1))-\log(1+p^{-E})<0 .
$$
Each parameter here is bounded by a fixed power of $\log z$ by the ordered-prefix estimate at $z$. The estimate at $p$ gives $\log z\ll(\log p\log\log z)^8$, since the closure contains all four rows. Thus $p$ grows faster than any power of $\log z$, and $\Lambda_1$ tends to zero faster than the reciprocal of any such power. In particular $A=E-i(jm+n)>0$: otherwise $\Lambda_1\le-\log2$.

The second equation gives
$$
\Lambda_2=(u+iv)\log p+(v-2c)\log2
=\log\frac{z^2-z+1}{(z+1)^2}-v\log(1-1/(r+1)).
$$
The first term on the right is $-O(1/z)$, and the second is at least $1/(r+1)$. Since $r<q\ll z^{4/5}(\log z)^C$, we have $\Lambda_2>0$ eventually. Its magnitude also tends to zero faster than the reciprocal of any fixed power of $\log z$. Thus $A\Lambda_2-(u+iv)\Lambda_1$ is a positive integer multiple of $\log2$ tending to zero, a contradiction. This excludes every smooth cubic, so the unique high base $z$ in a remaining unbounded family has a growing prime factor in $z+1$.

### Both non-donors need a low supplier

This applies with smooth or nonsmooth $z+1$. Suppose one non-donor receives from no other growing row besides $z$, and call the other non-donor $r$. The sole donor is $q$. The row at $r$ cannot send to the first non-donor or to $z$, so its only moving recipient is $q$. The sole-recipient argument makes its exponent even, since an odd low row needs two moving recipients. It follows that its equation is
$$
r^f+1=2q^k.
$$
Here even exponent rules out an exterior factor 3. Cohn's classification of $X^2+1=2Y^k$ for $k>2$ gives $k\le2$ eventually. [Cohn, Theorem 2](https://doi.org/10.1017/S0017089500031207) The row at $q$ needs a second moving recipient in addition to $z$, so it also sends to $r$. Write its equation as $q^\ell+1=2Fz^g r^b$ with $F$ a bounded power of 3.

The odd part of $q+1$ can contain no factor of the first non-donor, and if $r\mid q+1$ then $r^f+1=2q^k$ gives $1\equiv2(-1)^k\pmod r$, impossible. Thus $q+1=2H z^j$ with $H$ a bounded power of 3 and $j>0$ for large $q$. Lifting the exponent gives $z^{g-j}=z^{v_z(\ell)}\le\ell$. If the high row sends $v>0$ copies to $r$, then $b+v\le f$. Consequently
$$
\tfrac12 q^{\ell-1}
\le\frac{q^\ell+1}{q+1}
=\frac{F}{H}z^{g-j}r^b
\le \frac{F}{H}\ell\, r^{f-v}
<\frac{2F}{H}\,\ell\, q^2/r^v.
$$
This would bound $r^v q^{\ell-3}/\ell$. But $q^{\ell-3}/\ell\ge1/3$ for all $q\ge3$ and $\ell\ge3$, while $r^v$ grows. Thus both recipients need a low supplier, even if they also receive binary supply. In particular both recipients have positive deficits relative to the output of $z$ alone.


In the remaining nonsmooth case, name the baseline recipient $p$ and the primitive recipient $r$. The high equations have the precise form
$$
z+1=2^c H p^w,\qquad
z^g+1=(z+1)J p^{[g=p]}r^v,\qquad \operatorname{ord}_r(z)=2g.
$$
Here $g$ is an odd prime, $w,v>0$, $H$ is a fixed power of 3, and $J=3$ if $g=3$ and $3\mid z+1$, while $J=1$ otherwise. Indeed $v_p((z^g+1)/(z+1))=v_p(g)$ by odd lifting, and the same formula at 3 gives its asserted contribution. Both recipients' exponents strictly exceed the amounts $w+[g=p]$ and $v$ supplied to them by $z$ alone.


The case $g=p$ is also impossible. The primitive order would give $r\equiv1\pmod p$, so $r$ could supply neither $p$ nor $z$. Its sole growing recipient would be $q$, giving $r^f+1=2q^k$ with $k\le2$ as above. The low supplier of $p$ must then be $q$. Moreover $r^v=(z^p+1)/((z+1)Jp)\gg z^{p-2}$, so $q/z\to\infty$ and $q>D=O(z)$. If $\ell\ge3$ is the exponent at $q$, its remaining $\ell-k$ copies must come from $p$. Thus the equation at $p$ is
$$
p^e+1=2F_p q^{\ell-k}r^m.
$$
Since $q^\ell\equiv-1\pmod p$ and $r\equiv1\pmod p$, this gives $q^k\equiv-2F_p\pmod p$.

But $r$ cannot divide $q+1$ by its sole-recipient equation, so $q+1=2G p^i z^j$ with $G$ a bounded power of 3. Since $z\equiv-1\pmod p$, the residue of $q$ modulo $p$ is represented by $-1$ if $i>0$ and by $2G(-1)^j-1$ if $i=0$. These belong to a fixed finite set of odd integers. Since $k\le2$ and $F_p$ is bounded, $q^k\equiv-2F_p\pmod p$ makes $p$ divide a bounded nonzero odd integer, a contradiction. Thus the remaining nonsmooth exponent satisfies $g\ne p$.
