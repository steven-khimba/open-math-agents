# A fixed width-eight set with three repeated rows and one simple row

Consider a fixed closed part $S$ of a hypothetical unbounded-transfer sequence, with three repeated rows and one simple row. The cases below concern a width-eight limit with exactly four fixed rows. They use the [deletion of growing-base supply paths](erdos1052-width6-transfer-bound.md#the-binary-forest-after-deleting-the-large-base-supply-paths). The retained simple binary forest approaches $W=2/A_S$ from below, spending at most the deficit at each fixed repeated base. With $C_S$ the sum of the four fixed costs and $D_S$ the product of those deficits, closed cancellation gives $D_S A_S=2^{C_S}$ and $W=D_S/2^{C_S-1}$. These identities concern the input into $S$, which can include factors from growing residual rows.

A surviving fixed set is strongly connected after contracting the simple row into its repeated origin. At most one repeated row can have dyadic cost at least two, by the high-row calculations and the [final saturation argument](#the-saturation-congruence-excludes-two-high-repeated-rows).

## The repeated graph must be strongly connected

Contract the simple row into its repeated supplier's group when the supplier lies in $S$. If it does not, every successor of a repeated row in $S$ targets another repeated row in $S$, since the simple capacity has already been filled from outside. Consider the graph on the three fixed repeated origins and their attached simple rows. A proper terminal strongly connected component cannot exist, as follows.

With a single repeated origin and no simple row, closed output would have to be a power of two, impossible for an odd repeated prime power. With two repeated origins and no simple row, both arrows must occur. [Reciprocity](erdos1052-k3-all-repeated-exclusion.md) forces both costs to equal one, so the [closed mutual-pair calculation](erdos1052-bounded-denominator-finiteness.md#classifying-the-bounded-two-row-part) makes the pair impossible.

With one repeated and one simple row, the same classification gives $(9,5)$ or $(27,7)$. The two outside repeats $p^e,q^f$ cannot supply the already saturated simple prime in the pair. Each must supply the other repeated base, since an even exponent cannot supply 3 and an odd exponent at least three has a primitive prime of order greater than two in its successor, which cannot be 3. Thus there are reciprocal edges, both rows have cost one, and their equations are

$$ p^e+1=2\cdot3^u q^h,\qquad q^f+1=2\cdot3^v p^k, \qquad h\le f,\ k\le e. $$

Here $u+v\le1$ at $(9,5)$ and $u+v\le3$ at $(27,7)$. If one exponent is odd, its row has just one possible primitive recipient other than 3. [Bang–Zsigmondy](https://zenodo.org/records/2131326) applied at order $2t$ for each divisor $t>1$ of that exponent makes the exponent prime. The primitive recipient does not divide the base plus one. Thus an odd row with cost one has base $2\cdot3^a-1$ with $1\le a\le u+v$.

At $(9,5)$ the only possibility for an odd row would have base 5, which is already occupied. Both exterior factors must then be one, and the two repeats would form an impossible closed mutual pair. At $(27,7)$ the odd-exponent bases belong to $\{5,17,53\}$. If $h=f$, substitute the second equation in the first to get $p^k\mid 2\cdot3^u+1$. For even $e$ we have $u=0$, so $p$ would equal the occupied base 3. For odd $e$, the values of $p$ just found and $u\le3$ leave only $p=5,u=3,k=1$. Then $v=0$ and $q^f+1=10$, again giving the occupied base 3. The same argument excludes $k=e$.

With both receiving inequalities strict, multiplication gives $pq\le4\cdot3^{u+v}\le108$. Both exponents cannot be even, because then $u=v=0$. If only $e$ is odd, the possibilities are $p=5$ with $q\in\{11,13,17,19\}$, or $p=17,q=5$. The even row $q$ has one recipient, so Bang–Zsigmondy forces $\operatorname{ord}_p(q)=2f$. For $p=5$, this requires $f=2$ and $q\equiv\pm2\pmod5$, leaving $13,17$, whose squares plus one are $170,290$, neither twice a power of 5. For $p=17,q=5$, the order is 16, so $f=8$, and $5^8+1=2\cdot17\cdot11489$ is not twice a power of 17. If both exponents are odd, the only eligible pair of bases is $5,17$, but $\operatorname{ord}_{17}(5)=16$ would force the exponent at 5 to be even. Thus the closed pair cannot occur in either anchor.

With two repeated rows and one simple row in the component, the [local classification of two-repeat triples](erdos1052-width7-fixed-triple.md#two-repeated-rows-and-a-low-simple-row) gives either $(13,25,49)$ or $(7,9,125)$.

- For $(13,25,49)$ only one copy of 7 is available, so the extra repeated row $a^j$ must satisfy $a^j+1=2^c\cdot7$. Its exponent is odd, and the primitive order $2j\mid6$ gives $j=3$. The alternating quotient $a^2-a+1=7$ then gives $a=3$. The whole fixed set $(13,25,27,49)$ has $D_S=27$. The [gap at $27/16$](erdos1052-width6-transfer-bound.md#two-exact-gap-searches) applies with the fixed bases 3 and 7 omitted, allowing up to three copies of 3.
- For $(7,9,125)$ only two copies of 5 remain available. Thus $a^j+1=2^c5^h$, $h\in\{1,2\}$. The primitive order gives $2j\mid4$, hence $j=2$ and $c=1$. The two possibilities $a=3,7$ are occupied. This excludes the last proper terminal component.

Consequently the contracted repeated graph is strongly connected. Also the simple row is supplied from within $S$. Otherwise the three repeated rows are themselves closed, and we can insert the extra fixed simple row into the retained binary forest. It has no simple child in the original binary forest because those simple rows have their unique suppliers within the binary group. The resulting limit is twice the reciprocal abundance of the repeated triple, with repeated output bounded by that triple's deficits. The [fixed three-repeat gap calculation](erdos1052-width7-fixed-triple.md#three-repeated-rows) excludes this forest. In particular a surviving four-row fixed set is the entire downstream closure of every repeated origin in it.

## A singleton edge between Mersenne bases

Suppose a repeated row $a^e$ at a Mersenne base has odd exponent and only one odd recipient, which has Mersenne base $b$. Then $a^e=27$ and $b=7$. The argument uses only the local equation of this row.

Write $a=2^i-1$, $b=2^j-1$ and $H_e(a)=(a^e+1)/(a+1)=b^v$. Bang–Zsigmondy gives $e$ prime and $\operatorname{ord}_b(a)=2e$. The square classification quoted in [Bennett–Levin, Proposition 1](https://arxiv.org/pdf/1312.4037) precludes even $v$, since the equation with base $-a$ has no square solution. For odd $v>1$, the same proposition gives a prime divisor of $-a$ congruent to one modulo $v$. The exceptional negative base $-19$ is not relevant. Thus $v\mid a-1$, with the same divisibility for $v=1$, and

$$ v\le 2^{i-1}-1. $$

If $j\le i$, reduction of the alternating sum modulo $2^j$ gives $e\equiv\pm1\pmod{2^j}$, forcing $e\ge b$ and contradicting $2e\mid b-1$. Thus $j>i$, so $e\equiv-1\pmod{2^i}$ and $e\ge2^i-1$. If $i=2$, the bound on $v$ gives $v=1$ and the [local Mersenne quotient equation at 3](erdos1052-two-row-mersenne-anchor.md) gives $e=3,b=7$. Take $i\ge3$ below.

Since $H_e(a)>2^{(i-1)e-i}$ and $b^v<2^{jv}$, we first get $j>2i-2-1/(2^{i-1}-1)$. The index $j>i$ is odd, so $j\ge2i-1$. Put $X=2^i$ and $e=-1+Xu$. We have

$$ H_e(a)+1=e+1-\binom e2 X+\binom e3 X^2-\cdots. $$

Its valuation at 2 is $j$, because $v$ is odd. After dividing by $X$, reduction modulo $X/2$ gives $u-1\equiv0\pmod{X/2}$. Indeed $\binom e2\equiv1\pmod{X/2}$. Thus $e\equiv X-1\pmod{X^2/2}$. If $e=X-1$, the quotient by $X$ has valuation $i-1$: its first two terms are $1-\binom{X-1}{2}=3X/2-X^2/2$, and the subsequent terms are multiples of $X$. This would give $j=2i-1$. On the other hand $e=a$ and $2e\mid b-1$ imply $a\mid2^{j-1}-1$, so $i\mid j-1$. This contradicts $j=2i-1$ for odd $i\ge3$. Consequently $e\ge X-1+X^2/2$. The size estimate now gives $j> (i-1)2^i-1\ge3i-2$.

The [third-order calculation](erdos1052-2adic-return.md#a-third-order-2-adic-restriction-on-f) therefore applies with source index $i$ and target index $j$. Together with the preceding bound on $v$ it gives $j\ge J_i=(i-1)(2^{2i-1}+2)$. The [specialised Bugeaud–Laurent estimate](erdos1052-repeated-mersenne-exclusion.md#the-explicit-bugeaudlaurent-bound) applies to $(-a)^e-(a+2)$, whose valuation is $i+j$. Its two bases are multiplicatively independent since $\gcd(a,a+2)=1$. Using $e<j2^{i-1}$, as in that estimate, gives

$$ i+j <110\,i(i+1)\max\{10,\log j+i\}^2. $$

For $i\ge13$, the logarithmic term exceeds 10 at $j=J_i$. The function $j/(\log j+i)^2$ is increasing there and $\log J_i<3i$. But

$$ \frac{J_i}{(\log J_i+i)^2}>\frac{(i-1)2^{2i-1}}{16i^2}>110i(i+1). $$

The last comparison holds at $i=13$ and its left-to-right ratio increases thereafter. This contradicts the estimate. The remaining Mersenne indices are $3,5,7$. For any of these, $j\ge10^8$ would already contradict the same increasing-function estimate at $j=10^8$, using $\log(10^8)<24$. Hence $j<10^8$ and $e<10^{10}$. Also $j\ge J_i>40$, so $(-a)^e\equiv a+2\pmod{2^{i+40}}$. The base $-a$ has order $2^{40}$ at this modulus by lifting the exponent. The following exact lifts give the unique exponent classes, all with least representative larger than $10^{10}$.

~~~python
expected = {3: 1016512645479, 5: 937891520031, 7: 836725366911}
for i, residue in expected.items():
    a = (1 << i) - 1
    exponent = 0
    for k in range(1, 41):
        modulus = 1 << (i + k)
        if pow(-a, exponent, modulus) != (a + 2) % modulus:
            exponent += 1 << (k - 1)
        assert pow(-a, exponent, modulus) == (a + 2) % modulus
    assert exponent == residue and exponent > 10**10
~~~

## Restrictions when several repeated rows are high

Call a row high when its cost is at least two. A high repeated row has base $3\bmod4$ and odd exponent. A high repeated row with just one odd recipient has a Mersenne base, by Bang–Zsigmondy since the recipient cannot divide the base plus one. An odd repeated row of cost one has at least two odd recipients for the same reason. Write $A$ for the repeated origin of the simple row $s$ and $B,C$ for the other repeated origins.

Suppose all three repeated rows are high. If $B,C$ each supply only $A$, then $A$ only supplies $s$ by reciprocity. Both supply edges into the Mersenne base of $A$ would have to be $27\to7$ by the singleton result, impossible with distinct bases. If $B,C$ each have one recipient but $B$ supplies $C$, then $C$ only supplies $A$. The singleton result gives $B=27$ and makes 7 the base of $C$. The row $A$ cannot be singleton because the edge from 7 to another Mersenne base is impossible. Its recipients are therefore $s$ and 3. Its base $a$ satisfies $a\equiv-1\pmod3$ because its exponent is odd. The alternating quotient at the row on 7 is $a^v$ for an odd $v$, yet $H_f(7)\equiv1\pmod3$ for odd $f$, a contradiction.

It remains that one origin, say $B$, sends to both other repeated bases. Reciprocity forces $C$ to supply only $A$ and $A$ to supply only $s$. The singleton edge $C\to A$ then gives $C=27$ and makes 7 the base of $A$. The row at the base $b$ of $B$ supplies both 3 and 7. Every primitive divisor of its successor must be 7, so its exponent is 3 with primitive order 6 at 7. Thus $b+1=U=2^c3^a$ and $H_3(b)=3\cdot7^v$, with $a\in\{1,2\}$ since 3 can receive at most three copies and the quotient already supplies one. Modulo 4 the high base $b$ gives $H_3(b)\equiv3$, so $v=2\ell$. Substitution gives

$$ 7^{2\ell}-1=2^c3^a(2^c3^{a-1}-1). $$

The valuation at 2 gives $c=4+v_2(\ell)$. Also $7^\ell<b+1\le144\ell$, so $\ell\le3$. For $\ell=1,3$ the two possibilities for $b$ are 47 and 143, giving $H_3(b)=2163,20307$, whereas $3\cdot7^{2\ell}$ is 147 or 352947. For $\ell=2$ the possible $b$ are 95 and 287, giving $H_3(b)=8931,82083$ instead of 7203. This excludes three high repeated rows.

Suppose exactly two repeated rows are high and the third is odd and low. If the odd low row supplies $s$, it must send to a high base as well, but cannot send to both or neither high row could send back. Thus the high row it supplies can only send to the other high row, which can only send to the low row. As before the singleton edge is $27\to7$, the low base sends to 3, and the alternating quotient at the row on 7 gives the same contradiction modulo 3.

If one of the high rows supplies $s$, the odd low origin sends to both high bases. Then the other high row only supplies the high origin of $s$, which only supplies $s$. The singleton edge again gives $27\to7$, so the odd low row has recipients 3 and 7. Its exponent is 3 by primitive order, and its base $b$ satisfies $b+1=2\cdot3^a$ for $a\in\{1,2\}$, by the capacity at 3. The possible bases are 5 and 17. The latter fails because $H_3(17)=273$ has an extra factor of 13. Thus the low row is $5^3$, and strongly connected supply requires $s$ to send to 5. But $s=H_f(7)\equiv-1\pmod5$ would give $2^f\equiv1\pmod5$, impossible for odd $f$. Consequently a surviving case with two high repeated rows has a single even repeated row.

That even row necessarily supplies only the simple row $s$, since it cannot supply either high base. Write it as $a^e$, so $a^e+1=2s$, $s\equiv1\pmod4$, and $e$ is a power of two by Bang–Zsigmondy. The simple row supplies at least one high base by strong connectivity. Every high base $p$ receiving from $s$ is distinct from 3, since $3\mid s+1$ would force $a=3$. It satisfies $p\equiv1\pmod3$ because $p\mid a^e+3$ and $e$ is even, so $-3$ is a square modulo $p$.

If both high rows have only one recipient and one supplies the other, the singleton result would give $27\to7$. Then the only possible supplier of the base 3 is $s$, which would force $a=3$. Thus if both high rows are singleton they both supply $a$, and both receive from $s$. If a high row branches, the other only supplies $a$, while the branching row has to receive from $s$. In both cases $a$ is non-Mersenne. Otherwise an edge from a singleton high row to $a$ would force its source to be 3. In the first case that source receives from $s$, already ruled out. In the second case the branching high row supplying 3 would be $-1\pmod3$, though its receipt from $s$ forces $1\pmod3$. Also $a\ne3$, since a singleton high row could not have 3 as its primitive recipient. Thus $s$ does not return to $a$, since $s+1=(a^e+3)/2$.

When both high rows are singleton, write them as $b^f,c^g$, with $H_f(b)=a^j$ and $H_g(c)=a^k$. Write $s+1=2b^u c^v$, with $u,v>0$. The exponents $j,k$ are odd. If $j=1$, reducing $H_f(b)=a$ modulo $b$ gives $a\equiv1$, whereas $b\mid a^e+3$ gives $a^e\equiv-3$, impossible. The same applies to $k$. Thus $j,k\ge3$, and $e\ge j+k$ gives $e\ge8$ because $e$ is a power of two. The [Bennett–Levin bound](https://arxiv.org/pdf/1312.4037) also gives $b,c\ge10^4$, and reducing $H_f(b)=a^j$ modulo 3 gives $a\equiv1\pmod3$.

Now $a^e+3=4b^u c^v$ gives $u+v$ even by reduction modulo 16. Thus the deficits $f-u$ and $g-v$ have the same parity, and $e-j-k$ is even. The exact balance gives

$$ D_S=\frac{4(b+1)(c+1)}{A_S},\qquad 1<A_S<2. $$

If both high deficits are positive, the upper bound forces both to equal one and the deficit at $a$ to be zero. Indeed $D_S/(bc)<4(1+1/b)(1+1/c)<5$, whereas increasing either high deficit beyond one introduces a factor at least $10^4$, and a positive even deficit at $a$ introduces at least $a^2$. But then $D_S=bc$, contrary to the displayed lower bound. If both high deficits are zero, substituting $b^f+1=(b+1)a^j$ and $c^g+1=(c+1)a^k$ into $a^e+3=4b^f c^g$ gives $3\equiv4\pmod a$. Therefore exactly one high deficit is zero and the other is even. In particular $D_S$ is a square.

Relabel so $u=f$. Then $v$ is odd, and reducing $a^e+3=4b^f c^v$ modulo $a$ gives $c^v\equiv-3/4\pmod a$, since $b^f\equiv-1$. The other singleton equation gives $c^g\equiv-1\pmod a$, with $g$ odd. Taking quadratic characters and using $a\equiv1\pmod3$ yields $(-1/a)=(-3/a)=1$, so $a\equiv1\pmod4$.

In fact $b>c$, so the larger high base is fully supplied. Otherwise write $b=2^i-1$, $c=2^j-1$ with $i<j$. The total cost is $i+j+2\le2j$, since the two Mersenne indices are distinct odd primes. The positive even deficit at $c$ gives $D_S\ge c^2$. A higher deficit at $c$ or a positive even deficit at $a$ would give $D_S>(c+1)^2\ge2^{C_S}$, so $D_S=c^2$. As the bit length of $c^2$ is $2j$, necessarily $C_S=2j$ and $i=j-2$, giving $c=4b+3$. The claimed abundance would be $A_S=(1+1/c)^2$. However all four physical rows exceed $3c$: this holds for $b^f\ge b^3$ and $c^g\ge c^3$, and then for $a^e=4b^f c^v-3$ and $s=(a^e+1)/2$. Therefore $A_S\le(1+1/(3c))^4<(1+1/c)^2$, a contradiction.

The even donor also has positive deficit. If its deficit were zero, then $D_S=c^{g-v}$. Combining the abundance factors of $a^e$ and $s=(a^e+1)/2$ gives

$$ A_S=(1+3/a^e)(1+1/b^f)(1+1/c^g). $$

In particular $D_S/c^g=c^{-v}\le1/c$, $D_S/b^f<16/b$ since $D_S<4(b+1)(c+1)$ and $b>c$, and $3/a^e\le1/b^f$ since $a^e=4b^f c^v-3$. The positive integer $2^{C_S}-D_S=D_S(A_S-1)$ would be at most $2(32/b+1/c)<1$, using $A_S<2$ to bound the product difference. Hence the even donor and the smaller high base both have positive even deficits.

Since $C_S$ is even and $D_S$ is square, the difference $2^{C_S}-D_S$ between these two squares is at least $2\sqrt{D_S}$. From the product factors just written this gives

$$ 1\le\sqrt{D_S}(2/b^f+1/c^g). $$

The first summand is less than $8/b^2<1/2$ because $\sqrt{D_S}<4\sqrt{bc}<4b$. Consequently $c^g<8\sqrt{bc}$ and $b>c^{2g-1}/64>(c/64)a^{2k}$. The last comparison uses $a^k=H_g(c)<c^{g-1}$. As $c>10^4$, we now have $a^j=H_f(b)>b^{f-1}/2>a^{2k(f-1)}$. Also $f\ge5$ by Bennett–Levin since $j>1$. Thus $e\ge j+k>9k$.

Write $m=v_2(a-1)\ge2$, $e=2^t$, and $c=2^J-1$, with the index of $b$ strictly larger than $J$. Both $f$ and $v$ are odd. Hence $v_2(b^f c^v-1)=J$, and $a^e-1=4(b^f c^v-1)$ gives $m+t-2=J$ by lifting the exponent. Thus $e\le c+1$. Moreover $a^e\equiv-3\pmod c$ and $a^k=H_g(c)\equiv1\pmod c$ give $\operatorname{ord}_c(-3)\mid k$. It follows that $9\operatorname{ord}_c(-3)<c+1$.

This forces $c>10^{13}$. The only Mersenne primes between $10^4$ and $10^{13}$ are $131071,524287,2147483647$, as in the [bounded Mersenne-base enumeration](erdos1052-width7-mersenne-chain.md). The respective orders of $-3$ are $65535,262143,357913941$, all too large. For an exact check, each listed power gives one and dividing its exponent by any of the listed prime factors gives a different residue.

~~~python
orders = (
    (131071, 65535, {3: 1, 5: 1, 17: 1, 257: 1}),
    (524287, 262143, {3: 3, 7: 1, 19: 1, 73: 1}),
    (2147483647, 357913941, {3: 1, 7: 1, 11: 1, 31: 1, 151: 1, 331: 1}),
)
from math import prod

for prime, order, factors in orders:
    assert prod(p**e for p, e in factors.items()) == order
    assert pow(-3, order, prime) == 1
    assert all(pow(-3, order // p, prime) != 1 for p in factors)
    assert 9 * order >= prime + 1
~~~

By the [least repeated base bound](erdos1052-terminal-prime-bounds.md#a-bound-for-the-least-repeated-prime-for-any-bounded-count), the least repeated base at width eight is at most $10^{13}$. Therefore the even donor $a$ is the least repeated base in this square-transfer case.

## The branching case has even exponent at least eight

Suppose the high row at $b$ supplies both $a$ and $c$, and the high row at $c$ supplies only $a$. Write the necessary equations as

$$
 a^e+3=4b^u c^v,\qquad
 b^g+1=2^z a^j c^w,\qquad
 H_f(c)=a^k,
$$

where $u,j,w,k>0$, $v\ge0$, $u\le g$, $v+w\le f$ and $j+k\le e$. The row at $s$ must supply $b$ by strong connectivity, giving $u>0$.

If $k=1$, then $a=H_f(c)\equiv1\pmod c$. Hence $c\nmid a^e+3$ and $v=0$. Reducing the first equation modulo $c$ now gives $b^u\equiv1$, whereas the second shows $b^g\equiv-1$ with $g$ odd. Thus $u$ is even. This is impossible because $a^e+3=4b^u$ would give

$$ (2b^{u/2}-a^{e/2})(2b^{u/2}+a^{e/2})=3, $$

and the only positive factor pair forces $a=1$. So $k\ge3$ is odd by the square classification for the alternating quotient. Also $c\ge10^4$ by [Bennett–Levin, Proposition 1](https://arxiv.org/pdf/1312.4037). The capacity $j+k\le e$ gives $e\ge4$.

In fact $v>0$. If $v=0$, reducing $a^e+3=4b^u$ modulo 16 gives $b^u\equiv1\pmod4$ because $4\mid e$. The high base $b\equiv3\pmod4$ forces $u$ even, giving the same contradiction. If $e=4$, then $k=3$ by the capacity. The conditions $v>0$ and $H_f(c)=a^3$ give $a^4\equiv-3\pmod c$ and $a^3\equiv1\pmod c$, hence $a\equiv-3\pmod c$ and $c\mid28$, contradicting $c\ge10^4$. Thus $e\ge8$.

Both high rows therefore receive from $s$, so both bases are $1\bmod3$. It follows from $H_f(c)=a^k$ that $a\equiv1\pmod3$. Modulo 16 the first equation gives $u+v$ even. If both were even, $a^e+3$ would again be four times a square, which the same factorisation excludes. Thus $u$ and $v$ are both odd.

## A branching origin has prime exponent

Continue in the branching case above. Every nontrivial divisor $t$ of the odd exponent $g$ forces an odd prime of order $2t$ in $b^g+1$. Only $a,c$ are available, so $g$ is prime or the square of a prime. If $b$ is non-Mersenne, at least one of $a,c$ divides $b+1$ and cannot be primitive at any $2t>2$. Thus $g$ is prime in that case. Suppose instead $b=2^i-1$ is Mersenne, with $b>3$ since $s$ supplies it.

Assume $g=\ell^2$. The quotients

$$ H_\ell(b)=\frac{b^\ell+1}{b+1},\qquad
   H_\ell(b^\ell)=\frac{b^{\ell^2}+1}{b^\ell+1} $$

must have different prime factors of orders $2\ell$ and $2\ell^2$, respectively. The two quotients cannot share a prime: by lifting the exponent a shared prime would have to be $\ell$, which cannot itself have order $2\ell$ modulo the same prime. Thus each quotient is a pure power of its primitive prime. The first cannot be a power of $c$, since the [singleton Mersenne edge exclusion](#a-singleton-edge-between-mersenne-bases) applied to $b^\ell$ would force $b=3$. Hence $H_\ell(b)=a^j$ and $H_\ell(b^\ell)=c^w$. The exponents $j,w$ are odd by the square classification for negative-base alternating quotients. The [Bennett–Levin divisibility](https://arxiv.org/pdf/1312.4037) gives $j\mid b-1$, so $j\le(b-1)/2$.

Write $c=2^n-1$. If $n\le i$, reducing the second quotient modulo $2^n$ gives $\ell\equiv-1\pmod{2^n}$, contrary to its primitive order $2\ell^2\mid c-1$. Thus $n>i$, so reducing modulo $2^i$ gives $\ell\equiv-1\pmod{2^i}$ and $\ell\ge b$. Consequently $a^j=H_\ell(b)>b^{\ell-2}>b^j$, giving $a>b$.

The deficits at $a,b,c$ have parities even, even, odd: they are $e-j-k$, $g-u$, and $f-v-w$. Hence $c$ contributes at least one copy to $D_S$. Since $c>b$ and

$$ D_S=\frac{4(b+1)(c+1)}{A_S}<4(b+1)(c+1), $$

it cannot contribute three copies. Also $a,b$ cannot contribute a positive even deficit, since either would give at least $b^2 c>4(b+1)(c+1)$. This leaves $D_S=c$, contradicting the same balance with $A_S<2$. Thus the Mersenne branching exponent must be prime.

## The Mersenne branching origin is the larger high row and is saturated

Still take $b$ Mersenne. Put $D=D_S$ and use

$$ D A_S=4(b+1)(c+1),\qquad
 A_S=(1+3/a^e)(1+1/b^g)(1+1/c^f),\qquad a^e>3bc. $$

The middle identity groups the even repeated row with its simple child. The inequality follows from $a^e+3=4b^u c^v$ with $u,v\ge1$. The deficit at $b$ is even, since $g,u$ are odd. The deficit at $c$ has the parity of $w$, since $f,v$ are odd.

If $w$ is odd and $c>b$, the deficit at $c$ must equal one, because $c^3>4(b+1)(c+1)$. As the indices of the two Mersenne primes are odd, $c\ge4b+3$. Put $N=4(b+1)(1+1/c)$, so $D/c=N/A_S$. We have

$$ 4(b+1)<N<4(b+1)+2,
 \qquad 0<N-D/c\le N(3/a^e+1/b^g+1/c^f)<1. $$

For the last inequality, $N<6b$ and the three terms give an upper bound $6(1/c+1/b^2+b/c^3)<1$ for $b\ge7$ and $c\ge4b+3$. Thus the integer $D/c$ equals $4(b+1)$ or $4(b+1)+1$. The former is even and the latter is divisible by 3 since the Mersenne index of $b$ is odd. Both are impossible since all fixed repeated bases are $1\bmod3$. So $b>c$. Any positive deficit at $b$ would then give $D\ge b^2c>4(b+1)(c+1)$, because the deficit at $c$ is odd. Therefore $b$ is saturated.

If $w$ is even, it is at least two. The quotient $H_g(b)=a^j c^w$ cannot be a square, so $j$ is odd. Now all three deficits are even, and $D$ and $4(b+1)(c+1)$ are squares because the Mersenne indices are both odd. The exact balance and the square gap give

$$ 1\le\sqrt D(3/a^e+1/b^g+1/c^f). $$

Indeed the difference between the squares is at least $2\sqrt D$, and $A_S-1\le2(3/a^e+1/b^g+1/c^f)$. If $c>b$, then $b^g+1=2^z a^j c^w$ gives $b^g>c^2$ and $c^f\ge c^3$. Using $\sqrt D<4\sqrt{bc}$ gives a right-hand side less than $4/\sqrt{bc}+4/c+4/c^2<1$ for $b\ge7,c\ge4b+3$. Thus $b>c$. If $b$ had a positive even deficit, then $b^2\le D<4(b+1)(c+1)$ would force $b=4c+3$, because any larger odd-index Mersenne base is at least $16c+15$. For $b=4c+3$ and $c\ge7$, the terms on the right are bounded by $4/\sqrt{bc}+4/b^2+4b/c^3<1$, using $\sqrt D<4\sqrt{bc}<4b$ and $b^g\ge b^3$. This again contradicts the square gap. Therefore $b$ is saturated in the even-$w$ case as well.

## The non-Mersenne branching origin is also saturated

If the branching base $b$ is non-Mersenne, exactly one of $a,c$ divides $b+1$. There must be a primitive recipient in $b^g+1$, so both cannot divide $b+1$. The exponent $g$ is prime by the preceding argument.

First suppose $a\mid b+1$. This prime cannot also divide $H_g(b)$. Otherwise lifting the exponent gives $g=a$ and $H_a(b)=a c^w$, with only one factor of $a$ in the quotient. Expanding the alternating quotient at $b=-1\pmod a$ gives $H_a(b)\equiv a\pmod{a^2}$, since the linear coefficient is divisible by $a$. Thus $c^w\equiv1\pmod a$. But the singleton row at $c$ has primitive order $\operatorname{ord}_a(c)=2f$, and $w<f$ since $s$ also supplies $c$. This is impossible.

Consequently $b+1=2^z a^j$ and $H_g(b)=c^w$, so $w$ is odd by the square classification. The deficit at $c$ is odd and positive. The even deficit at $b$ must be zero, since two copies of $b$ and one of $c$ would cost $b^2c>4\cdot2^z(c+1)>D_S$. Here $b=2^z a^j-1$ with $z\ge2$ and $a\ge5$. Moreover $c^w\equiv g\pmod a$ by reducing the alternating quotient, while $a^e+3=4b^u c^v$ gives $c^v\equiv-3/4\pmod a$ since $u$ is odd. Both $v,w$ are odd and less than the prime $f$ by $v+w\le f$. Hence

$$ \operatorname{ord}_a(g)=\operatorname{ord}_a(-3/4)=2f. $$

In particular $-3$ is a square modulo $a$ since $a\equiv1\pmod3$, and the congruence with $c^v$ implies $a\equiv1\pmod4$ as $c^f\equiv-1\pmod a$ and $f,v$ are odd.

Now suppose $c\mid b+1$, so $b=2^z c^h-1$ for $h\ge1$. Here $b^2>4\cdot2^z(c+1)>D_S$ even without any lower bound on the deficit at $c$. The deficit at $b$ is even, so it again vanishes. The alternating quotient is $a^j$ unless $g=c$, in which case $H_c(b)=c a^j$ by lifting the exponent. If $g=c$, expansion modulo $c^2$ gives $a^j\equiv1\pmod c$. Also $a^k\equiv1\pmod c$ from $H_f(c)=a^k$, whereas $a^e\equiv-3\pmod c$ from the simple row supply. Hence

$$ \operatorname{ord}_c(-3)\mid\gcd(j,k). $$

In particular $j,k$ cannot be coprime in this overlap case. Whether or not there is overlap, saturation at $b$ gives $a^e+3=4b^g c^v$ and hence $c^v\equiv-3/4\pmod a$ using $b^g\equiv-1\pmod a$. The same character comparison again gives $a\equiv1\pmod4$.

## The even donor has positive deficit in every branching case

Suppose instead that the even donor were saturated. Since the branching high row at $b$ is saturated in all cases above, $D_S=c^{f-v-w}$. In particular $D_S/c^f\le c^{-2}$. The equality $a^e+3=4b^g c^v$ gives $3/a^e\le1/(b^g c)$.

If $b$ is Mersenne or $c\mid b+1$, then $b>c$ by the respective arguments above. Thus $D_S/b^g<4(b+1)(c+1)/b^g<16/b$. If $a\mid b+1$, we have $2^z=(b+1)/a^j$ and $c^w=(b^g+1)/(b+1)$ with $w\ge1$. Consequently

$$ D_S<4\cdot2^z(c+1)\le \frac{4(b^g+b+2)}{a^j},
   \qquad \frac{D_S}{b^g}<\frac5{a^j}\le\frac5{13}, $$

where $a\equiv1\pmod{12}$ and $b\ge7$. In either case, the positive integer $2^{C_S}-D_S=D_S(A_S-1)$ is at most

$$ 2\left(\frac{3D_S}{a^e}+\frac{D_S}{b^g}+\frac{D_S}{c^f}\right)<1, $$

using $A_S<2$ and $c\ge10^4$. This contradiction forces a positive deficit at the even donor.

## The other possible overlap is also excluded

Suppose $c\mid b+1$ and $g=c$, so that $b+1=2^z c^\alpha$ with $\alpha\ge1$ and $H_c(b)=c a^j$. The primitive prime $a$ has order $2c$ for $b$, so $a\equiv1\pmod{2c}$. Since $a\equiv1\pmod3$ and $c\ne3$, this gives $a\ge6c+1$. Also $b>c$, so $c$ is the least repeated base. The width-eight least-base bound gives $c\le10^{13}$. Together with $c\ge10^4$ and the Mersenne requirement, this leaves $c\in\{131071,524287,2147483647\}$.

Write $c=2^y-1$. If $z=y$, the balance gives $D_S<4(c+1)^2$. The positive deficit at $a$ must be exactly one, since $a^2$ exceeds this bound. Its presence also precludes any deficit at $c$, since $ac>4(c+1)^2$. Therefore $D_S=a<4(c+1)^2$. But the positive integer $2^{C_S}-D_S=D_S(A_S-1)$ is at most

$$ 2D_S(3/a^e+1/b^g+1/c^f) < \frac{40(c+1)^2}{c^3}<1, $$

using $A_S<2$, $a,b>c$, and $e,f,g\ge3$. This is impossible.

If $z\ne y$, then $v_2(b^u c^v-1)=\min(z,y)$ since both $u,v$ are odd and the two successor valuations differ. Using $a^e-1=4(b^u c^v-1)$ and $a\equiv1\pmod4$ gives $e\le2^{\min(z,y)}\le c+1$. We already know $L=\operatorname{ord}_c(-3)$ divides both $j,k$. Put $J=j/L$ and $K=k/L$. The exact orders verified above give $L=(c-1)/2,(c-1)/2,(c-1)/6$ for the three possible bases. Since $j+k\le e-1$, we obtain $J+K\le2,2,6$, respectively, with $K$ odd.

Expand the two relevant alternating quotients modulo $c^2$. The substitution $b=-1+2^z c^\alpha$ gives $H_c(b)/c\equiv1+2^{z-1}c^\alpha$. Also $H_f(c)\equiv1-c$. Their exact values are $a^j$ and $a^k$, respectively. Raising them to $K$ and $J$ therefore gives

$$ 1+K2^{z-1}c^\alpha\equiv1-Jc\pmod {c^2}. $$

As $0<J<c$, this already forces $\alpha=1$. Then $K2^{z-1}\equiv-J\pmod c$. That congruence has no solution in the displayed finite ranges, as the following replay checks using $\operatorname{ord}_c(2)=y$.

~~~python
for y, cap in ((17, 2), (19, 2), (31, 6)):
    c = (1 << y) - 1
    for J in range(1, cap):
        for K in range(1, cap - J + 1, 2):
            assert all((K * (1 << z) + J) % c for z in range(y))
~~~

Thus in the non-Mersenne branching case the two factors $b+1$ and $H_g(b)$ have disjoint odd support. One is supported on $a$, and the other on $c$.

## The branching cost exceeds the other high cost

Write $c=2^y-1$, with $z$ still the cost of the branching row. If $z\le y$, then $D_S<4(c+1)^2$. Also $D_S/b^g<5/13$: for Mersenne $b$ or $c\mid b+1$ it follows from $b>c$ and $D_S/b^g<16/b$, and for $a\mid b+1$ it is the estimate above. The other contributions satisfy $3D_S/a^e\le D_S/(b^g c)$ and $D_S/c^f<4(c+1)^2/c^5$, since $f\ge5$ by Bennett–Levin and $k\ge3$. Consequently

$$ D_S(A_S-1)\le2(3D_S/a^e+D_S/b^g+D_S/c^f)<1, $$

using $c\ge10^4$. This contradicts positive integrality, so $z>y$.

In particular the non-Mersenne case $a\mid b+1$ is impossible. It would have $H_g(b)=c^w$ with $w$ odd. As $b\equiv-1\pmod{2^y}$, reduction of this alternating quotient gives $g\equiv-1\pmod{2^y}$. This forces $g\ge c$, contradicting the primitive order $2g\mid c-1$. Thus if $b$ is non-Mersenne the only remaining possibility is $b+1=2^z c^w$ and $H_g(b)=a^j$. In that case $z$ is odd because $b,c\equiv1\pmod3$. It is also odd when $b$ is Mersenne.

In all surviving branching cases, saturation at $b$ gives $b^u=b^g\equiv-1\pmod a$, so $c^v\equiv-3/4\pmod a$. Since $c^f\equiv-1\pmod a$, both $f,v$ are odd, and $a\equiv1\pmod3$, the quadratic characters give $a\equiv1\pmod4$. Write $e=2^t$ and $m=v_2(a-1)\ge2$. Then the odd exponents $u,v$ and the strict inequality $z>y$ give $v_2(b^u c^v-1)=y$. Since $a^e-1=4(b^u c^v-1)$, lifting the exponent gives $t+m-2=y$, so $e\le c+1$.

## Even branching output forces the even donor to be the least base

Assume $w$ is even. Then $j$ is odd, by the square classification for $H_g(b)$, and all deficits are even. Also $C_S=z+y+2$ is even, so the exact balance is between squares. The square-gap argument gives

$$ 1\le\sqrt{D_S}(3/a^e+1/b^g+1/c^f). $$

Here $b>c$, $b$ is saturated, and $a^e=4b^g c^v-3>3b^g$. Since $\sqrt{D_S}<4\sqrt{bc}$, the first two terms total less than $8/b^2<1/2$. Therefore $c^f<8\sqrt{bc}$ and $b>c^{2f-1}/64>(c/64)a^{2k}$. We also have

$$ a^j c^w=\frac{b^g+1}{2^z}>\frac{b^{g-1}}2,\qquad
 c^w<(64b)^{1/2}, $$

where the second inequality uses $w<f$ and $c^{2f-1}<64b$. Thus $a^j>b^{g-3/2}/16>a^{k(2g-3)}$, using $c\ge10^4$. The congruence $H_g(b)=a^j c^w\equiv1\pmod4$ gives $g\equiv1\pmod4$, so $g\ge5$. It follows that $e\ge j+k>8k$. As $\operatorname{ord}_c(-3)\mid k$ and $e\le c+1$, the exact order table above rules out all Mersenne $c$ between $10^4$ and $10^{13}$. Thus $c>10^{13}$ and, since $b>c$, the least-base bound forces $a$ to be the least repeated base with $a\le10^{13}$.

## The saturation congruence excludes two high repeated rows

The preceding graph calculation leaves two high repeated rows only when the third repeated row is even. In both of its remaining topologies, write $a^e$ for the even row and $b^g,c^f$ for the high rows, with $b>c$. The preceding capacity calculations force $b$ to be filled entirely by the simple row, and $c$ to be singleton with pure-power output into $a$. In the two-singleton topology take $w=0$ below and relabel the high exponents from the earlier equations. In the branching topology the exclusion of $a\mid b+1$ ensures $b>c$ also for non-Mersenne $b$. Thus in both cases

$$ a^e+3=4b^g c^v,\qquad
 b^g+1=2^z a^j c^w,\qquad c^f+1=(c+1)a^k, $$

where $j,k,v>0$, $w\ge0$, $v+w\le f$, $v$ and $f$ are odd, and $c\ge10^4$, $f\ge5$ by the Bennett–Levin bound. We have $g\ge3$ and $z=v_2(b+1)$.

Reducing the first equation modulo $a^j$ using the second gives $a^j\mid4c^v+3$. The third equation gives $c^f\equiv-1\pmod{a^k}$. Raising the two congruences to $f$ and $v$, respectively, gives

$$ a^{\min(j,k)}\mid 4^f-3^f. $$

If $j\ge k$, then $a^k=H_f(c)>c^{f-2}>4^f$, which is impossible. Thus $j<k$ and $a^j<4^f$.

On the other hand set $D=D_S$. The integer $2^{C_S}-D=D(A_S-1)$ is positive, and

$$ D<4\cdot2^z(c+1)\le4(b+1)(c+1)<16bc,\qquad
 A_S=(1+3/a^e)(1+1/b^g)(1+1/c^f). $$

The contributions from the first two factors satisfy

$$ 2D(3/a^e+1/b^g)<\frac{32}{b}\left(1+\frac1c\right)<\frac12, $$

because $b>c\ge10^4$, $b^g\ge b^3$ and $a^e=4b^g c^v-3\ge3b^g c$. As $A_S<2$, we have $A_S-1\le2(3/a^e+1/b^g+1/c^f)$. Therefore $D>c^f/4$, yielding $b>c^{f-1}/64$ from the upper bound on $D$. Now

$$ a^j=\frac{b^g+1}{2^z c^w}>
 \frac{b^{g-1}}{2c^w}>
 \frac{c^{(f-1)(g-2)}}{2\cdot64^{g-1}}>4^f. $$

The middle comparison uses $w\le f-1$. The last holds at $g=3,f=5,c=10^4$ and strengthens as any of $g,f,c$ increases. This contradicts the saturation congruence. Hence the fixed set has at most one high repeated row.

The congruence argument only needs the indicated local supplies. At arbitrary width let an even repeated row $a^e$ supply only one simple child $s=(a^e+1)/2$. Suppose $s+1=2^d b^g Q$ with $b^g$ a repeated row whose entire demand is filled by $s$. If $b^g+1$ supplies $a^j$, then $a^j\mid2^{d+1}Q+3$ by reducing $a^e+3=2^{d+1}b^gQ$ modulo $a^j$. When $Q=c^v$ and the other repeated row has odd exponent $f$ and sends $a^k$, with $v$ odd, the same comparison gives $a^{\min(j,k)}\mid2^{(d+1)f}-3^f$. Additional rows elsewhere do not affect that local congruence.

## A singleton high row with two even rows and a singleton simple donor

Suppose there is one high repeated row $c^f$ and both other repeated exponents are even. Assume $c^f$ has only one recipient and the simple row's repeated origin also has only one recipient. The high row cannot supply the simple row: neither even row could supply $c$ and the high row's direct child could not return to $c$ by reciprocity. This would contradict strong connectivity of the contracted repeated graph. So the simple row is supplied by an even row $a^e$, with $a^e+1=2s$. The remaining even row $b^g$ only supplies $a$ because it cannot supply $c$ and $s$ is already supplied. Thus $b^g+1=2a^j$ for $j>0$, and $j\le e$. The singleton high row has Mersenne base $c=2^d-1$. The simple row has cost one, as its prime divides an even power plus one. Thus $C_S=d+3$, and the finite transfer screen gives $C_S\ge16$, so $c\ge8191$. In this case $D_S<8(c+1)<9c$.

If the high row supplies $b$, its alternating quotient is at least $c^2/2$, which gives $b^g>c^2/2$ by capacity. Then $a^e>c^2/4$ since $b$ supplies $a$. Combining the even row with its simple child gives $A_S=(1+3/a^e)(1+1/b^g)(1+1/c^f)$. Therefore

$$ D_S(A_S-1)\le2D_S(3/a^e+1/b^g+1/c^f)<\frac{253}{c}<1, $$

which contradicts positive integrality.

So the high row must supply $a$, with $H_f(c)=a^k$ for an odd $k$ and $a^e\ge a^k>c^2/2$. If the deficit at $c$ were positive, $D_S/c$ would be an odd integer. But $b^g\ge9$ gives $A_S\le(10/9)(1+6/c^2)(1+1/c^3)<8/7$, so the balance forces $7<D_S/c<9$. Thus $c$ has no deficit and is filled by $s$, which must also supply $b$ by strong connectivity. Further $a\ne3$, because $c$ can only have a primitive recipient at $a$, of order $2f$. Hence $s$ cannot supply $a$, since $s+1=(a^e+3)/2$. We now have $a^e+3=4c^f b^w$, with $w>0$.

The exponent $k$ cannot be one: $a=H_f(c)\equiv1\pmod c$ would contradict $a^e\equiv-3\pmod c$. Thus $k\ge3$ is odd and $e\ge j+k\ge4$. Also $e$ is a power of two by Bang–Zsigmondy, since $a$ has only one recipient. Reducing $a^e+3=4c^f b^w$ modulo 16 now gives $b\equiv3\pmod4$ and $w$ odd. Because $c>3$ is Mersenne, $H_f(c)\equiv1\pmod3$, forcing $a\equiv1\pmod3$. It follows that $b\ne3$ from $b^g+1=2a^j$.

The integer gap and $D_S<9c$ give

$$ 1\le2D_S(3/a^e+1/b^g+1/c^f)
 <\frac{18c}{b^g}+\frac{108}{c}+\frac{18}{c^2}, $$

so $b^g<36c$ and $a^j=(b^g+1)/2<19c<a^k$. Thus $j<k$. The saturated high row gives $4b^w\equiv-3\pmod{a^k}$, since $c^f\equiv-1\pmod{a^k}$. Raising to the even exponent $g$ and using $b^g\equiv-1\pmod{a^j}$ with odd $w$ gives $a^j\mid4^g+3^g$. But $(b^g+1)/2>4^g+3^g$ for $b\ge7$ and even $g$, except when $b=7,g=2$. In that case $a^j=25$ forces $a=5$, which contradicts $a\equiv1\pmod3$. This excludes the stated singleton topology.

## Transfers of bit length at most twelve

The [complete four-row enumeration through 4095](erdos1052-four-row-transfer-range.md#exact-residual-enumeration) applies to $D_S$ since it uses only the closed abundance equation, distinct bases, the sum of costs and capacities at primes dividing $D_S$. Filtering that list for precisely three repeated rows leaves $D_S=13,15,27$.

| $D_S$ | Fixed rows | Limiting forest exclusion |
| ---: | --- | --- |
| 13 | $(9,17,25,169)$ | Budget one copy of 13, omit $3,5,13,17$. The interval $[13/8-2^{-30},13/8)$ is excluded by the replay below. |
| 15 | $(41,49,81,125)$ | The [transfer-15 forest gap](erdos1052-transfer15-exclusion.md) omits 3 and 5, with a copy of each allowed. |
| 27 | $(13,25,27,49)$ | The [gap at $27/16$](erdos1052-width6-transfer-bound.md#two-exact-gap-searches) omits 3 and 7, with three copies of 3 allowed. |

The D=13 replay uses the same uncapped forest generator and verifier as the width-seven gap. Run from the research directory.

~~~python
from fractions import Fraction
from runpy import run_path

pure = run_path('erdos1052-pure-forest-gap.py')
verify_gap = run_path('erdos1052-semiprime-three-intervals.py')['verify_gap']
omitted = {3, 5, 13, 17}

def next_vertices(roots, cutoff, horizon):
    for prime, children in pure['next_vertices'](roots, cutoff, horizon):
        if prime not in omitted:
            yield prime, children

def could_be_prime(prime):
    return prime not in omitted and pure['could_be_prime'](prime)

upper = Fraction(13, 8)
assert verify_gap(
    upper - Fraction(1, 2**30), upper, next_vertices, could_be_prime,
    base=13, budget=1, omit_three=True,
) == (3, 52)
~~~

## Extending the transfer range

The same four-row replay covers composite transfers through 524289, with only two additional ledgers through that range. Both have two repeated rows, so no composite $D_S\le524289$ contributes to this case. Replaying the local enumeration on the 5,234 prime transfers from 4097 through 61439 visits 5,731,266 states and gives no ledger with exactly three repeated rows. In particular every transfer with bit length at most fifteen is excluded.

~~~python
from runpy import run_path

replay = run_path('erdos1052-four-row-transfer-replay.py')
factor = replay['FACTOR']
prime_power_base = replay['BASE_OF']
residuals = replay['residuals']
primes = states = 0
for transfer in range(4097, 61440, 2):
    if factor(transfer) != {transfer: 1}:
        continue
    rows, examined = residuals(transfer, tighten=True)
    primes += 1
    states += examined
    assert all(sum(x == prime_power_base(x) for x in row) != 1 for row in rows)
assert (primes, states) == (5234, 5731266)
~~~

Larger prime transfers still require local enumeration or separate limiting arguments. An exclusion that uses the original exact binary seed equation does not suffice for the deleted forest.
