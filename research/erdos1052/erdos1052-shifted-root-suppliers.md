# A quadratic bound when returning valuations use separate trees

Let $n$ be unitary perfect. Fix one repeated origin $r^e$
and use its [group of simple descendants](erdos1052-compressed-suppliers.md).
Write $d$ for the exponent of $r$ supplied from outside
this group, so the return exponent is $H=e-d$.
A simple prime that returns valuation $h>0$ through
its successor satisfies
$$
2h\le e.
\tag{1}
$$
This bound holds at any position in the group, without
a restriction on its number of repeated bases or on
branching.

Suppose each simple tree rooted directly below $r^e$
contains at most one prime returning valuation to $r$.
If there are $M\ge1$ such primes, then
$$
e<2d+2M(d+\delta),\qquad \delta=\log_r\frac{r}{r-1}.
\tag{2}
$$
In particular the exponent is bounded by a quadratic
function of the external valuation $d$ for fixed $r$,
since $M<d\log_2 r$. If each returning node is itself a
root and is a terminal in the pruned forest, then the
stronger bound $e<2d+Md$ holds.

## Isolating the returning node

Let a simple prime with return exponent $h$ lie in the
tree rooted at $p$. Then $p\mid r^e+1$. Keep only the
path from that prime to $p$ and substitute the actual
prime values for the side branches. The initial node
has the form $A r^h-1$ with $A$ even. Each step up the
path applies an affine map $x\mapsto Bx-1$ with $B$
an even positive integer. A composition of such steps
has the form $x\mapsto Jx-S$ with $0\le S<J$,
including the empty path with $J=1$ and $S=0$. Thus
$$
p=K r^h-C,\qquad K=JA,\qquad C=J+S,\qquad 0<C<K .
$$
Here $K$ is an even integer. If $h>e/2$, write $e=h+s$
with $0\le s<h$. Since $r^e\equiv-1\pmod p$ and
$K r^h\equiv C\pmod p$, the positive integer
$K+C r^s$ is divisible by $p$. But
$$
p-(K+C r^s)=K(r^h-1)-C(1+r^s)
> K(r^h-2-r^s)\ge0 ,
$$
as $r^h-r^s\ge2$. This contradicts divisibility and
proves (1).

For a quantitative bound choose an integer $t$ nearest
to $e/h$, so $|s|\le h/2$ for $s=e-th$.
If $s\ge0$, the positive integer $K^t+C^t r^s$
is divisible by $p$. If $s<0$, the corresponding
positive multiple is $K^t r^{-s}+C^t$.
Put $k=\log_r K$ and $\gamma=\log_r(2r/(r-1))$.
The positive multiple is at most $2K^t r^{|s|}$,
whereas $p>K(1-1/r)r^h$, so
$$
h-|s|<\gamma+(t-1)k.
$$
If $s\ge0$, use $s\le h/2$ and $t\le e/h$. If
$s=-q<0$, also apply the congruence with $t-1$ and
remainder $h-q$ to get $q<\gamma+(t-2)k$. Adding
the two inequalities and using $t\le e/h+1/2$ gives
the same bound as in the first case:
$$
h^2<2ek+2h(\gamma-k).
$$
Since $K\ge2$ gives $\gamma-k\le\delta$, this yields
$$
(h-\delta)^2<2e\log_r K+\delta^2.
\tag{3}
$$

If the returning node is the root, then $C=1$.
In that case choose $t=\lfloor e/h\rfloor$ instead.
The positive multiple $K^t+r^s$ is at least
$p=Kr^h-1$, and $r^s\le r^{h-1}$. Thus $K^t>r^h$
and
$$
h^2<e\log_r K.
\tag{4}
$$

## Summing over trees with one returning node each

For a tree with just one returning node, the coefficient
$K$ above is precisely the product of the coefficients
on its retained path after substituting the constants of
uncharged subtrees. As in the
[polynomial pruning argument](erdos1052-self-transfer-polynomial.md#removing-branches-with-no-return-valuation),
substitution decreases the distinguished product.
The product of the $K_i$ over the returning trees is
therefore less than $r^d$: including the even factor
from the repeated origin gives a product at most
$r^d A_{r^e}<2r^d$. In particular
$$
\sum_{i=1}^M\log_r K_i<d,\qquad M<d\log_2 r .
$$
By (3) and Cauchy–Schwarz,
$$
(H-M\delta)^2 < M(2ed+M\delta^2).
$$
Substitute $H=e-d$ and discard the positive term
$d^2+2dM\delta$ after expanding to get (2).
When all charged nodes are roots, (4) gives
$H^2<eMd$, which implies $e<2d+Md$.

## Returns separated below one branch point

Suppose \(r=257\) is the sole repeated odd prime. Write
\(u=e-H\) for its external return. If all \(M\) returning
vertices lie strictly below one uncharged vertex \(z\), and each
child subtree of \(z\) contains at most one return, then
\[
 e<2u+2M\left(u+\log_r\frac{6r}{r-1}\right).
\]
For \(M=0\) we simply have \(e=u\). The estimate bounds
\(e\) quadratically in \(u\) since
\(M\le\lfloor\log_2(r^u)\rfloor\).

Let \(p_0\) be the repeated-seed root above \(z\) and
let \(Q\) be the product of the other seed roots.
All their trees are uncharged. Substitute the uncharged
side subtrees along the path from \(p_0\) to \(z\) to
write \(p_0=Az-D\), with \(0\le D<A\). Since
\(r^e+1=2Qp_0\), each child \(p\) of \(z\) divides
\(r^e+c\), where \(c=1+2Q(A+D)\).

For each child \(p_i\) whose subtree contains a return,
isolate that unique return \(h_i>0\) as above to obtain
\(p_i=K_i r^{h_i}-C_i\), with \(0<C_i<K_i\).
Every folded uncharged subtree has root less than the
product of its original dyadic coefficients, by induction
from the successor equation. The factors contributing to
\(Q\), \(A\) and the \(K_i\) use disjoint vertices and
exclude \(z\) itself. The whole simple repeated forest
costs \(B=\lfloor\log_2(r^u)\rfloor\), so
\[
 QA\prod_i K_i\le 2^{B-1}<r^u.
\]

Take \(t\) nearest to \(e/h_i\) and \(s=e-th_i\).
Modulo \(p_i\), the equation \(r^e\equiv-c\) shows
that \(p_i\) divides \(cK_i^t+C_i^t r^s\) if
\(s\ge0\), or \(cK_i^t r^{-s}+C_i^t\) otherwise.
This positive multiple is at most
\((c+1)K_i^t r^{|s|}\), while
\(p_i>(1-1/r)K_i r^{h_i}\).
Using \(|s|\le h_i/2\) and \(t\le e/h_i+1/2\) gives
\[
 (h_i-\gamma)^2<2e\log_r K_i+\gamma^2,
 \qquad \gamma=\log_r\frac{(c+1)r}{r-1}.
\]
Set \(W=\sum_i\log_r K_i\). Cauchy–Schwarz gives
\((e-u-M\gamma)^2<M(2eW+M\gamma^2)\).
Expanding and dropping the positive term
\(u^2+2uM\gamma\) yields \(e<2u+2M(W+\gamma)\).
Since \(c+1\le6QA\), the coefficient budget gives
\(W+\gamma<u+\log_r(6r/(r-1))\), as claimed.

## A cost-weighted bound and the sole-257 application

Write $\ell=\log_r2$ and $k_i=\log_2 K_i$.
If $K_i=2$, then $C=1$ and (4) gives
$h_i/k_i<\sqrt{e\ell}$. Otherwise $K_i$ is even
and at least 4, so $k_i\ge2$. By (3) and $\delta<1$,
$$
\frac{h_i}{k_i}
<\frac1{k_i}+
 \sqrt{\frac{2e\ell}{k_i}+\frac1{k_i^2}}
\le\frac12+\sqrt{e\ell+\frac14}.
$$
Summing gives the more uniform bound
$$
H<\left(\sum_i k_i\right)
          \left(\frac12+\sqrt{e\ell+\frac14}\right).
\tag{5}
$$
This uses the same hypothesis of at most one returning
prime in each rooted tree. The individual inequality
(1) has no such hypothesis.

For a sole repeated $r$, the 2-adic cost of the repeated
group is $b=1+\lfloor\log_2(r^d)\rfloor$ and all its
coefficients before pruning are powers of two. The
factor at the repeated origin costs at least one, so
$\sum_i k_i\le b-1$. At $r=257$ and $d\le255$, this is
at most 2,041 and $\ell<1/8$. Put $E=2^{19}$. The
following strict comparison holds at $e=E$:
$$
2041\left(\tfrac12+\sqrt{E/8+\tfrac14}\right)
<2041\cdot\frac{1027}{4}<E-255.
$$
For $e=\lambda E$ with $\lambda\ge1$, the expression on
the left with $e$ in place of $E$ grows by at most a
factor $\lambda$, while $e-255\ge\lambda(E-255)$.
Thus (5) is impossible for all $e\ge E$.
In the high-exponent sole-257 phase with transfer
exponent at most 255, **some one simple tree rooted
below the repeated origin contains at least two
distinct returning primes**. The earlier
[polynomial bound](erdos1052-self-transfer-polynomial.md#consequence-for-the-high-exponent-sole-257-branch)
also forces at least twelve returning primes in the
whole group in this range.

## A third-exponent bound for small direct-root coefficients

Suppose a direct root has the form $p=A r^h-1$ with
$A<r^h$ and $e\le3h$. Put $x=r^h$. Its complementary
factor in $r^e+1$ is $Bx-1$ for some positive odd
integer $B$, by reducing modulo $x$.
If $B\ge x$, then $(Ax-1)(Bx-1)\ge(2x-1)(x^2-1)>x^3+1$,
a contradiction. Thus $A,B<x$. Expanding their product,
using (1), and dividing by $x$ shows that $x\mid A+B$,
so $A+B=x$. The exact remaining equation is
$$
r^{e-2h}=A(x-A)-1.
$$
If $e=2h$, then $A(x-A)=2$, giving
$(r,e,h,p)=(3,2,1,5)$. If $2h<e\le3h$, reduction
modulo $r$ gives $A^2\equiv-1\pmod r$.
That is impossible for $r\equiv3\pmod4$.

In the sole-repeat case, if the direct charged root is
itself terminal in the original simple forest then
$A$ is a power of two. For $r\equiv1\pmod4$ the exact
equation rules out $4\mid A$. Thus $A=2$, and
$A^2\equiv-1\pmod r$ gives $r=5$. Then $h=1$ makes
$p=9$ composite, while $h>1$ gives 5-adic valuation
one on the right and would force $h=1$ again.
Consequently in the sole-repeat case any such
terminal root with $A<r^h$ has $h<e/3$, apart from
the configuration $(3,2,1,5)$.
