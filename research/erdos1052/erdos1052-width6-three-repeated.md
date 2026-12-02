# Width six with three growing repeated rows and one growing simple row

Suppose binary transfer tends to infinity at residual width six. The [width-five transfer bound](erdos1052-width5-transfer-bound.md) gives a subsequence with exactly two fixed rows and four growing rows. If three growing rows are repeated and one is simple, the least growing repeated base has even exponent, and at most one growing repeated row has dyadic cost at least two.

The assertions concern a sequence of unbounded transfer. After each finite choice of a supply graph or of fixed exterior factors, we work on a subsequence on which the choice is constant. The arguments also apply to any remaining infinite subsequence with the indicated topology.

## The closed growing groups

The fixed rows are the [closed pair $(9,5)$ or $(27,7)$](erdos1052-bounded-denominator-finiteness.md#classifying-the-bounded-two-row-part). The fixed simple row has its full supply from its fixed origin. Accordingly each factor delivered from a growing row to the fixed rows is a power of 3, bounded by the fixed demand at 3. The four physical rows have growing bases by the width-five reduction. They receive no factors from the fixed rows once their bases are large.

The growing simple row $s$ has a unique supplier among the repeated origins, denoted $A$. Contract $s$ into its supplier's group to obtain the graph on the three growing repeated origins. This graph is strongly connected. Indeed, any proper terminal strongly connected component of this graph would have one or two repeated origins and at most one simple row. The total odd input into such a component from outside is an integer $D_U$, the product of the growing repeated bases to their residual deficits inside the component. Multiplication and cancellation of all internal supplies give

$$ D_U\prod_{x\in U}(1+1/x)=2^{C_U}F_U, $$

where $C_U$ sums the physical costs in the component, and $F_U$ is its bounded exterior factor. In particular $D_U<2^{C_U}F_U$. A component with one repeated row and no simple row is impossible, since $p^e+1\le (p+1)F_U$. With one repeated and one simple row, the [single-chain exclusions](erdos1052-terminal-cost-simple-chain.md) apply for both parities. With two repeated rows and no simple row, both arrows must occur. [Reciprocity](erdos1052-k3-all-repeated-exclusion.md) forces both costs to equal one. This bounds the positive odd integer $D_U$ whereas the left-hand abundance tends to one, so after fixing $D_U$ the identity equates it in the limit to the even integer $2^{C_U}F_U$. With two repeated rows and one simple row, the [one-simple-row argument at width five](erdos1052-width5-one-simple.md) applies using $D_U$ in place of its total binary transfer. In its low-repeated case the input exponents are still the internal deficits and their product is bounded by $2^{C_U}F_U$. If all costs stay bounded the same limit parity argument applies. Thus no proper terminal component exists.

Write $T=\log(2\max_x x)$, with the maximum over the four growing physical rows. The [valuation-matrix identity and ordered logarithm estimate](erdos1052-width5-one-simple.md#a-high-repeated-row-is-impossible), applied to all three growing groups, give for every growing repeated base $p$

$$ b_p\log 2+h_p\log 3-\Delta\log p
   =\sum_x u_{p,x}\log(1+1/x),\qquad
 T\le (C\log p\log(2T))^8. \tag{1} $$

Here $\Delta>0$ is the determinant of the three-group valuation matrix, the $u_{p,x}$ are positive adjugate entries with the same weight for both rows of the group of $A$, and $b_p=\sum_x u_{p,x}c_x$, with $c_x=v_2(x+1)$. The coefficient $h_p$ sums the similarly weighted exterior valuations at 3. All coefficients are $O(T^3)$. For the estimate on $T$, add the fixed logarithm $\log3$ to the [ordered-prefix proof](erdos1052-bounded-denominator-finiteness.md#fixed-physical-width-and-one-fixed-repeated-base). At each step the remainder is positive and at most $4\max_x u_{p,x}/x$ for the least remaining physical row $x$. Applying Matveev successively to the four rows gives the eighth power. In particular there is a fixed $\epsilon>0$ such that every growing repeated base exceeds $\exp(T^\epsilon)$ eventually.

We use [Matveev's logarithm bound](https://www.mathnet.ru/eng/im314) in two forms. A nonzero form in $\log2,\log3$ with coefficients of size $T^{O(1)}$ has absolute value at least $T^{-C_1}$ for some fixed $C_1$. With an additional logarithm of a positive rational of height $O(\log(2T))$, the lower bound is $\exp(-C_2(\log(2T))^2)$. When $p+1$ is supported on $2,3$ and the least physical row $X$ satisfies $X/(p\log p)\to\infty$, (1) gives a contradiction. Indeed $b_p<3\Delta\log p$ by (1) and $\sum_x u_{p,x}\log(1+1/x)<b_p/X$. Replacing $p$ by $p+1$ in the form makes it strictly negative with absolute value at most $\Delta/p$. Its arguments now have fixed prime support and its expanded coefficients are polynomial in $T$, whereas $p>\exp(T^\epsilon)$.

## Two odd singleton rows cannot supply one another

Here a singleton repeated row has exactly one growing recipient. An odd singleton $p^e$ with $e\ge3$ has $p+1$ supported on $2,3$. In fact a primitive divisor of $p^{2e}-1$ has order $2e$, divides $p^e+1$, and is neither 2 nor 3. It must be the one growing recipient $q$, so $q\nmid p+1$. The argument uses [Bang–Zsigmondy](https://zenodo.org/records/2131326), with no exceptional case for odd $p$ and $2e\ge6$. For each divisor $m>1$ of $e$, the same argument gives a primitive divisor of order $2m$ dividing $p^e+1$, again necessarily $q$. Distinct $m$ would give different orders at $q$, so $e$ is prime. In particular a singleton with odd exponent has cost at least two eventually since the odd part of $p+1$ is bounded.

Suppose both $p^e$ and $q^f$ are odd singleton repeated rows and $p^e$ supplies $q$. For a fixed power $K$ of 3 and $j\ge1$,

$$ Kq^j=\frac{p^e+1}{p+1}. $$

Both $p+1$ and $q+1$ are supported on $2,3$ with bounded odd parts. Write $c_p=v_2(p+1)$ and $c_q=v_2(q+1)$. Reducing the alternating quotient modulo $2^{\min(c_p,c_q)}$ gives $e\equiv K(-1)^j$. The modulus exceeds $e+K$ eventually by (1), so $e=K$ and $j$ is even. Since $e$ is prime, $K=e=3$. The form

$$ \log\frac{K(q+1)^j}{(p+1)^2}
  =j\log(1+1/q)+\log\frac{p^3+1}{(p+1)^3} $$

is supported on $2,3$ and is $O(T/\min(p,q))$. By (1) and Matveev it vanishes eventually. Taking the valuation at 3 now gives $jv_3(q+1)=2v_3(p+1)-1$, impossible for even $j$.

## At most one repeated row has high cost

Call a row high when its cost is at least two. A high repeated row has odd exponent and base $3\bmod4$. An even exponent cannot supply a high base, and a high row and any other row cannot supply each other by reciprocity. Every growing repeated row has some growing recipient because $2^{v_2(p^e+1)}\le p+1$ and its exterior factor is bounded. An odd repeated row of cost one has at least two growing recipients by the singleton result. The two repeated origins other than $A$ cannot supply $s$.

If all three repeated origins are high, write $B,C$ for the other two. If $B,C$ are both singleton and either supplies the other, there is a forbidden edge between odd singletons. Otherwise both supply $A$, which can then only supply $s$, giving the same contradiction. If $B$ has two growing recipients, they are $A,C$. Then $C$ only supplies $A$, and $A$ can only supply $s$. This is again a forbidden edge between odd singletons. The case where $C$ has two recipients is symmetric.

Suppose exactly two repeated origins are high. If $A$ is one of them, the low repeated origin cannot have an even exponent because it would have no growing recipient. The low origin then supplies both high bases. Accordingly the high origin other than $A$ only supplies $A$, and $A$ only supplies $s$. If $A$ has low cost and odd exponent, it must supply at least one of the two high bases besides $s$. It cannot supply both, because neither high row could then supply $A$ or $s$ and they cannot supply each other reciprocally. Thus $A$ supplies one high row $B$, which only supplies the other high row $C$, which only supplies $A$. Both cases contain a forbidden edge between odd singleton repeated rows.

Finally let $A=a^{e_A}$ have even exponent, with both $B,C$ high. The only possible growing recipient of $A$ is $s$, and its even exponent precludes an exterior factor of 3. Thus $s=(a^{e_A}+1)/2$. If both high rows are singleton, the forbidden edge forces both to supply $A$. Take $p$ to be their smaller base. The row at $p$ supplies a power of $a$ of size at least $(p^e+1)/((p+1)F_p)\gg p^2$, where $F_p$ is the exterior factor of that physical row. Accordingly $a^{e_A}\gg p^2$, $s\gg p^2$, and the other high row is at least $p^2$. Apply the comparison for smooth $p+1$ after (1). If one high row branches, it supplies $a$ and the other high base $p$, which can only supply $a$. The same lower bounds hold for $a^{e_A}$ and $s$, while the branching row has size at least $2ap-1$. By (1) at $a$ we have $a/\log p\to\infty$. This still gives $X/(p\log p)\to\infty$ at the singleton $p$, so the comparison excludes the final case.

## The least growing repeated base when its exponent is odd

Let $p$ be the least growing repeated base, and suppose its exponent $e$ is odd. Since $p+1\mid p^e+1$, any growing odd prime factor of $p+1$ must be $s$. If $s$ divides $p+1$, it occurs only once, and $p+1=Us$ with $U=2^{c_p^{\rm row}}3^k$, where $c_p^{\rm row}$ is the cost of the physical row $p^e$. The inequality $s<p$ means $s$ cannot supply any growing repeated base. Thus $s+1=2^d3^l$, and $p+U+1=U(s+1)$ has fixed prime support. In this case $p=A$ and the weight $u_s$ of $s$ in (1) equals the weight $u_A$ of its origin. Below write $b=b_p$, $h=h_p$ and $u_x=u_{p,x}$.

Choose a sufficiently large fixed $L$ so a nonzero form in $\log2,\log3$ of the sizes below cannot be $O(T^3/T^L)$. If $s\le T^L$, subtract the exact term $u_s\log(1+1/s)$ from (1) and replace $p$ by $p+1$ in the form. What remains equals the sum over repeated physical rows minus $\Delta\log(1+1/p)$. It is strictly negative since those rows are at least $p^2$ and the weights are $O(T^3)$, while $p>\exp(T^\epsilon)$. Its absolute value is at most $\Delta/p$. The logarithms on the left are supported on $2,3,s$, whose additional argument has height $O(\log(2T))$. This contradicts Matveev.

If $s>T^L$, replace $p$ by $p+U+1$ in the full form instead. Since $(U+1)/p=O(1/s)$, this gives a form supported on $2,3$ of size $O(T^3/s)$, so it vanishes. The valuation at 2 then gives $b=\Delta(c_p^{\rm row}+d)$. Since $b$ includes the cost $(c_p^{\rm row}+d)u_s$ of the group of $p$, and the other two groups have positive weights and costs, $u_s<\Delta$. On the other hand

$$ \log\frac{p+U+1}{p}=\log(1+1/s)+\log(1+1/p). $$

The exact vanishing identity in (1) therefore requires the two terms on the right, with weight $\Delta$, to be the sum of the simple term of weight $u_s<\Delta$ and the repeated terms. The repeated terms are $O(T^3/p^2)$, whereas the unmatched term $\Delta\log(1+1/p)$ is at least $1/(p+1)$. This is impossible.

Consequently $p+1$ is supported on $2,3$, with bounded odd part. The growing row $p^e$ is high eventually. For $s\le T^L$, the same subtraction of the exact simple logarithm and shift to $p+1$ give a strictly negative form, now on $2,3,(s+1)/s$. The additional rational still has height $O(\log(2T))$. For $s>T^L$, replacing $p$ with $p+1$ gives a form on $2,3$ of size $O(T^3(1/p+1/s))$, so it vanishes. In particular

$$ \Delta\log(1+1/p)=u_s\log(1+1/s)+R,\qquad
 0<R=O(T^3/p^2). \tag{2} $$

Let $U=p+1$, $V=s+1$, and $\phi(t)=-\log(1-t)$. The identity in (2) and the polynomial coefficient bounds give $U/T^{O(1)}\le V\le U T^{O(1)}$. Indeed $R=o(\Delta/U)$ and $\phi(1/V)$ lies between $1/V$ and $2/V$. Suppose $s$ supplied no growing base, so $V=2^d3^l$. The ratio $V/U$ would be a power of 2 times a fixed power of 3, so its numerator and denominator in lowest terms would be $T^{O(1)}$. Expanding both logarithms in (2) to first order and multiplying by $U$ gives

$$ |\Delta-u_sU/V|=O(T^{O(1)}/U). $$

The expression inside absolute values is rational with denominator at most $T^{O(1)}$ and $U>\exp(T^\epsilon)$. It is zero eventually. Since $\phi(t)/t$ is strictly increasing on $(0,1)$, the positivity in (2) and $\Delta/U=u_s/V$ force $V>U$. The set of possible ratios $V/U$ is contained in $\{2^i3^j:i\in\mathbf Z, |j|\le3\}$. Ratios above one are bounded below by $1+\eta$ for a fixed $\eta>0$. Also $d\ge c_p^{\rm row}-O(1)$ as $V>U$ and both odd parts are bounded. Hence $u_sd=\Delta(V/U)d>\Delta c_p^{\rm row}$ eventually. This contradicts $b_p=\Delta c_p^{\rm row}$ from the vanishing form, because $b_p$ includes the cost $u_sd$. This proves that $s$ supplies another growing base whenever the least repeated exponent is odd.

In fact $s$ supplies exactly one copy of a growing base $q$. Each growing base is at least $p$, and $V\le U T^{O(1)}<p^2$. Thus $s+1=2^d3^l q$ and $2^d\le T^{O(1)}$. For the set $G$ of all growing rows, $C_G=c_p^{\rm row}+d+2$ since only $p^e$ is high among the repeated rows. The local balance yields $D_G<2^{C_G}F_G\ll p T^{O(1)}<p^2$ since $F_G$ is bounded. The input from outside the four growing rows is binary supply, because the fixed pair sends none. Every prime divisor of $D_G$ is at least $p$. Also $D_G>1$ eventually by the balance since $P=\prod_x(1+1/x)$ tends to one and $2^{C_G}F_G\ge2$. Hence $D_G=r$ for a single growing repeated base $r$.

If $r=p$, the column sums of the three-group matrix $M$ are one at $p$ and zero elsewhere. Therefore the row of $M^{-1}$ at $p$ consists entirely of ones, so $b_p=\Delta C_G>\Delta c_p^{\rm row}$. This contradicts the vanishing form. If $r=q$, the positive integer $2^{C_G}F_G-r=r(P-1)$ would be $r/s+O(r/p^2)$ as all three repeated values are at least $p^2$. Now $r/s\le (s+1)/(2s)$, while $r/p^2=O(T^{O(1)}/p)$ tends to zero. This also gives a contradiction. Thus $r\ne p,q$.

## The least growing repeated exponent is even

Continue under the assumption that the least growing repeated base $p$ has odd exponent. Write $p+1=2^c3^k$ and $s+1=2^d3^lq$. Set $F=F_G$, $H=4F/3^k$ and $K=2^{C_G}F-r$. Here $H$ is a fixed positive integer because the odd part $3^k$ of $p+1$ divides the exterior factor of $p^e+1$. The balance and $C_G=c+d+2$ give

$$ r=2^dH(p+1)-K,\qquad
K=r(P-1)=\frac rs+O(r/p^2)>0. $$

The error tends to zero since $r=O(pT^{O(1)})$ and $p>\exp(T^\epsilon)$. Thus $K$ is a positive integer with $s/r\le1+o(1)$. Also $r\ll 2^dp$ by the first identity and $s\ge2^dp-1$ since $q\ge p$. In particular $K$ is bounded, and $s\ll 2^dp$ as well.

Let $P_{\rm rep}$ be the product of the three repeated-row abundances, so $P=(1+1/s)P_{\rm rep}$. Substituting $s=2^d3^lq-1$ and the expression for $r$ yields a positive integer

$$ m=K3^lq-H(p+1)=\frac{Ks-r}{2^d}
   =\frac{r(s+1)}{2^d}(P_{\rm rep}-1). \tag{3} $$

Since $P_{\rm rep}-1=O(p^{-2})$, this gives $m=O(2^d)=o(p)$. If $q=p$, (3) would give $m=(K3^l-H)p-H$. A nonzero integer coefficient of $p$ gives absolute value at least $p-H$, and a zero coefficient gives $m=-H$. Thus $q\ne p$. We already know $q\ne r$, so the three repeated bases are $p,q,r$. Also $s+1\ge2q$, with $s/r\le1+o(1)$, hence $q<r$ eventually.

The row at $q$ cannot have exponent two. Its successor $q^2+1$ can contain neither the high base $p\equiv3\pmod4$ nor the fixed base 3. It would take the form $2s^j r^v$, where $j\in\{0,1\}$ and $v\ge0$. If $j+v\le1$, this is $O(pT^{O(1)})=o(q^2)$. If $v\ge2$, it is at least $2r^2>q^2+1$. If $j=v=1$, it is $2sr>q^2+1$ since $s\ge2q-1$ and $r>q$. These are all possibilities.

The repeated rows at $p$ and $q$ now have exponents at least three, and the one at $r$ has exponent at least two. Hence $P_{\rm rep}-1\le r^{-2}+O(p^{-3})$. Using (3) and $r,s\ll 2^dp$ gives

$$ 0<m\le \frac{s+1}{2^d r}+O(2^d/p)\le \frac12+o(1), $$

where $2^d\le T^{O(1)}$ and $d\ge1$. This contradicts integrality and excludes the odd least growing repeated exponent.

## The high repeated row cannot supply only the simple row

Suppose the unique high repeated row $h^e$ supplies $s$ as its only growing recipient. The least-base result gives at least one even exponent among the other repeated rows. Both other exponents cannot be even, because neither would supply the high base $h\equiv3\pmod4$ and the contracted graph is strongly connected. Thus write $a^g$ for the even row and $q^f$ for the odd low row. The odd low row supplies both $a$ and $h$, because it needs two growing recipients and cannot supply $s$. The even row cannot supply $h$ or $s$, so it only supplies $q$. Its successor also cannot contain 3. Thus

$$ a^g+1=2q^j,\qquad q^f+1=2F_q a^v h^w,\qquad j,v,w\ge1. $$

The odd singleton result gives $h+1$ supported on $2,3$, and $s=(h^e+1)/(2^{v_2(h^e+1)}F_h)\gg h^2$. Replace $h$ by $h+1$ in the form in (1). All four physical rows exceed $\exp(T^\epsilon)$ eventually by (1) at each repeated base and the bound on $s$. Consequently the form on $2,3$ is exponentially small in $T^\epsilon$, up to a polynomial factor in $T$, and must vanish by Matveev. Therefore

$$ \Delta\log(1+1/h)=\sum_x u_{h,x}\log(1+1/x). $$

The repeated rows $h^e$ and $q^f$ have sizes at least $h^3$ and $2ah-1$ respectively, and $s\gg h^2$. Their total weighted contribution is $o(1/h)$ because $a,h>\exp(T^\epsilon)$ and the coefficients grow polynomially in $T$. The remaining term gives $h/T^{O(1)}\le a^g\le hT^{O(1)}$.

The base $a$ cannot divide $q+1$, since reducing $a^g+1=2q^j$ modulo $a$ would give $1\equiv 2(-1)^j\pmod a$, impossible for growing $a$. Because $f$ is odd, $q+1$ divides $q^f+1$. Its odd part grows since $q$ is low, so $q+1=2\cdot3^k h^u$ for a fixed $k$ and $u\ge1$. In particular $q>h$ eventually. If $j\ge2$, then $q^2\le(a^g+1)/2\ll hT^{O(1)}$, which implies $q<h$ eventually. It follows that $j=1$. The upper bound on $a^g$ now gives $q\ll hT^{O(1)}$, so $u=1$.

The resulting equation is $a^g+B=4\cdot3^k(h+1)$ with $B=3+4\cdot3^k>0$ fixed. Set $y=a^{g/2}$ and work in $\mathbf Q(\sqrt{-B})$. The algebraic integers $y+\sqrt{-B}$ and $-y+\sqrt{-B}$ have product $-(y^2+B)$, supported over 2 and 3. Dividing both by $2\sqrt{-B}$ gives two units outside a fixed set of places whose sum is one. The [Evertse–Schlickewei–Schmidt unit equation theorem](https://annals.math.princeton.edu/2002/155-3/p04) gives finitely many pairs, hence finitely many $y$, contradicting the growth of $a$.

## A terminal simple row dividing the successor of its supplier's base

Suppose all three repeated rows are low. Then $s$ has unbounded cost, and its supplier $a^e$ has odd exponent. Assume $s$ supplies no growing base, $s\mid a+1$, and $a^e$ has exactly one other growing recipient $q$. Write $b^g$ for the third repeated row. Under these assumptions the exponents at $q,b$ are both even, and the only repeated supply edges are $a\to q$, $q\to a$, $q\to b$, and $b\to q$.

A primitive divisor of $a^{2e}-1$ must be $q$, since $s\mid a+1$ and the only fixed odd prime is 3. Thus $q\nmid a+1$ and $a+1=2\cdot3^k s$. The same primitive-divisor argument for the divisors of $e$ makes $e$ prime. The quotient $(a^e+1)/(a+1)$ has growing prime support $q$ alone. Hence the physical row at $q$ is $\gg a^{e-1}$, since it receives the entire power of $q$ in that quotient.

Write $s+1=2^d3^l$ and $B=1+2\cdot3^k$. Then $a+B=2\cdot3^k(s+1)$ is supported on $2,3$. In (1) at $a$, shift from $a$ to $a+B$. All four physical rows exceed $\exp(T^\epsilon)$ eventually by the repeated-base bounds and $s\asymp a$, so the resulting form on $2,3$ vanishes by Matveev. The valuation at 2 gives $b_a=\Delta(d+1)$, where $b_a$ is the coefficient in (1). The group at $a$ alone contributes $u_s(d+1)$ to $b_a$ and the two other groups have positive contributions, so $u_s<\Delta$. Using

$$ \log((a+B)/a)=\log(1+1/s)+\log(1+1/a) $$

in the exact shifted identity shows that the three repeated-row logarithms in (1) supply at least $\Delta\log(1+1/a)$. The terms at $a^e$ and at the row on $q$ are $O(T^3/a^2)$. It follows that $b^g\ll aT^3$.

If $b$ supplies both $a$ and $q$, then $b^g\ge2aq-1$, contrary to this bound. If it only supplies $a$, it has even exponent since an odd low row needs two recipients. Its equation would be $b^g+1=2a^j$ with $j\ge1$, so $j=1$ by the bound. Then $b^g+3+4\cdot3^k=4\cdot3^k(s+1)$ is a square plus a fixed constant supported on $2,3$, excluded by the preceding unit equation argument. Thus $b$ only supplies $q$, is even, and obeys $b^g+1=2q^j$. Strong connectivity then forces $q$ to supply both $a$ and $b$.

If $q$ had odd exponent, its low cost and $b\nmid q+1$ would give $q+1=2\cdot3^{j_0} a^u$ with fixed $j_0\ge0$ and $u\ge1$. Here $b\nmid q+1$ follows by reducing $b^g+1=2q^j$ modulo $b$, which would otherwise give $1\equiv 2(-1)^j\pmod b$. Since $q\ll aT^3$ we have $u=1$, and hence $q>a$, so also $j=1$. The resulting $b^g+3=4\cdot3^{j_0}a$ would give $b^g+3+4\cdot3^{j_0}B=4\cdot3^{j_0}(a+B)$, another impossible square plus a fixed constant. This proves that $q$ is even.

There is a further restriction on the exterior product in this topology. The even rows send no factor 3. The valuation of $a^e+1$ at 3 is $k+\eta$ with $\eta\in\{0,1\}$, by lifting the exponent and primality of $e$. Here $\eta=1$ implies $e=3$ and $k\ge1$. The 3-adic valuation of the shifted identity gives $u_s(k+l+\eta)=\Delta(k+l)$. Since $u_s<\Delta$, it follows that either $k=l=\eta=0$ or $e=3$, $k\ge1$ and $\eta=1$. The second alternative sends at least two copies of 3 out of the growing part. It cannot occur at the anchor $(9,5)$, where the return from 5 has already supplied one of the two copies needed at 3.

The surviving cases have zero or one high repeated row and an even exponent at the least growing repeated base. These restrictions leave width six open. The arguments above use ordinary mathematics and are not formalised in Lean here.
