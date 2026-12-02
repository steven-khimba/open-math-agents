# Odd mass forced out of a bounded set of high-cost rows

For an odd prime-power row $p^e$, call $c=v_2(p^e+1)$ its dyadic cost. Fix a threshold $h\ge2$ and let $H$ be the physical rows of cost at least $h$ in a terminal transfer component, including its simple descendants. Write $K=|H|$. All odd successor factors from rows in this component stay in it by terminality. The following estimate allows arbitrary width among its remaining rows and also applies with the entire odd support in place of a component.

For $p^e\in H$, let $O_p$ be the product, with multiplicity, of the odd factors of $p^e+1$ whose bases are outside $H$. For each base $q\in H$ dividing the successor, set $d_q=\operatorname{ord}_q(p)/2$. The set $E_p$ contains 1 and all the distinct $d_q$. Put $r_p=|E_p|-1$ and $W_p=\sum_{d\in E_p}\varphi(d)$. Then

$$O_p\ \ge\ \frac{p^{e-W_p}}{e\exp((1+r_p)/(p-1))},\qquad r_p\le K-1.$$

Consequently the product of low-cost prime-power rows in the component is at least the product of these bounds over $p^e\in H$. If $H$ is taken over **all** odd rows and $h\ge3$, there is also the exact divisibility

$$(2^a+1)\prod_{p^e\in H}O_p\ \mid\ \prod_{q^f\notin H,\ q\ \mathrm{odd}}q^f,\qquad a=v_2(n).$$

Thus the low-cost rows must accommodate both this outgoing odd mass and the entire binary successor. An unbounded number of low-cost rows can still absorb an unbounded total product.

## Proof of the layer estimate

Each $p^e\in H$ has $p\equiv-1\pmod {2^h}$ and $e$ odd. In the factorisation $p^e+1=\prod_{d\mid e}\Phi_{2d}(p)$, the binary cost is confined to $d=1$. If $q\in H$ divides $p^e+1$, then $d_q$ is odd and divides $e$. All copies of $q$ in $p^{d_q}+1$ belong to the single factor $\Phi_{2d_q}(p)$ by minimality of its order. By lifting the exponent,

$$v_q(p^e+1)=v_q(p^{d_q}+1)+v_q(e/d_q).$$

Thus the product of copies of all such $q$ outside the selected layers divides $e$. No prime divides its own successor, so at most $K-1$ distinct $d_q>1$ can occur. The removed product $2^c\prod_{q\in H}q^{v_q(p^e+1)}$ divides $e\prod_{d\in E_p}\Phi_{2d}(p)$.

For odd $d$, Möbius inversion expresses $\Phi_{2d}(p)/p^{\varphi(d)}$ as $\prod_{t\mid d}(1+p^{-t})^{\mu(d/t)}$. Its logarithm is at most $\sum_{t\ge1}p^{-t}=1/(p-1)$. Dividing $p^e+1$ by the bound on the removed product proves the inequality. The products sent into a low base from different high rows count separate copies and are all covered by its exponent in $n$. For the global divisibility, every high base at threshold at least three is $7\bmod8$. The supplementary law for 2 then places its order in $(p-1)/2$, which is odd. Hence $2^a+1$ supplies only low bases; its copies are additional to the ones from the odd high rows.

## A fixed fraction for exponents divisible by a prime power

Let $\ell$ be an odd prime, $s=v_\ell(e)$, and suppose $s\ge r_p$. Then

$$e-W_p\ge e/\ell^{r_p}-1.$$

Indeed, for $0\le j\le s$, the sum of $\varphi(d)$ over $d\mid e$ with $v_\ell(d)=j$ equals $(e/\ell^s)\varphi(\ell^j)$. The largest $r_p$ classes together have mass $e(1-\ell^{-r_p})$. This bounds the contribution of the $r_p$ selected indices other than 1. The remaining selected index adds exactly 1. In particular, for fixed $K$ and $\ell$, if $\ell^{K-1}\mid e$, the outgoing log product is at least

$$\big(e/\ell^{K-1}-1\big)\log p-\log e-K/(p-1).$$

These inequalities can also use the observed internal arrows. Two high rows cannot supply each other's bases. Their bases are $3\bmod4$ and their exponents are odd. Mutual supply would give both Legendre symbols equal to $-1$, contrary to quadratic reciprocity. Therefore $\sum_{p^e\in H}r_p\le K(K-1)/2$. At least one row has $r_p\le\lfloor(K-1)/2\rfloor$. The exponent condition still has to hold at the row to which the prime-power estimate is applied.

For an exact local arithmetic check take $p=31$, $e=21$ and test high bases 31 and 7. The order of 31 at 7 is six, so $E_p=\{1,3\}$ and $e-W_p=18$. The selected factors have product $31^3+1=32\cdot7^2\cdot19$; the full successor has three copies of 7. The extra copy divides $e=21$. This illustrates why copies outside the designated layer must be charged. The check specifies a row and trial high support, with no assertion that a unitary perfect number realises it.

At prime $e$, a single high recipient of order $2e$ can cover the entire noninitial layer in this estimate. The unrestricted proof must also address such concentrated exponents and the incoming capacity of the low-cost rows. The [terminal determinant bound](erdos1052-terminal-component-determinant.md) gives a separate constraint on small physical rows.
