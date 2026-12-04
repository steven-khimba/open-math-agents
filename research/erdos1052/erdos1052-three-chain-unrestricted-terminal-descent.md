# Removing the exponent restriction from the large-terminal descent

Let $a=v_2(N)$ and consider a full odd-primary cover by at most
three chains. In the two large seed branches the terminal bases
consist of the moving seed prime $p$, with $\log p\asymp a$, and
at most two bounded bases. This follows from the
[prime-index phase and shared-base reduction](erdos1052-three-chain-two-shared-bases.md).
For sufficiently large $a$, the earlier
[binary-supply reduction](erdos1052-three-chain-shared-supply.md)
gives $Fp=2^a+1$ with $F\in\{1,5,17,257,65537\}$.

In this setting the moving terminal $p^e$ has at least
$$
\left\lfloor\frac{\log a}{5\log\log a}\right\rfloor
$$
smaller rows on its chain, each with a prime base at least
$\exp(c\sqrt a)$. This holds for arbitrary $e$. The immediate smaller
row is itself prime, even when $e$ grows. Under the initial pure-dyadic
condition below, the first odd transfer has bounded depth and the row
immediately after it is also prime. Also the exponent
$h$ of every terminal primary is less than $a^{3a}$, and
$\log N<a^{4a}$, for sufficiently large $a$. The thresholds
are effective and have not been evaluated. These bounds concern
the three-chain class.

## A logarithmic form that does not expand the seed

Start at any terminal $y_0=r^h$ and write $y_i$ for the
successively smaller rows on its chain. As in the
[accumulated correction identity](erdos1052-three-chain-large-terminal-descent.md#exact-accumulated-correction),
put $m_i=(y_{i-1}+1)/y_i$, $C_j=\prod_{i=1}^{j}m_i$,
$C_0=1$, and $E_j=\sum_{i=0}^{j-1}C_i$. A root is represented
by a fictitious last step with $y_j=1$. Then
$$
C_jy_j=r^h+E_j,\qquad
\frac{E_j}{r^h}<\frac{2}{y_{j-1}-1}.
$$
Every odd prime of $C_j$ is a terminal base even in this last
step. Keep the term $h\log r$ rather than replacing it by a
logarithm of a dyadic power. The resulting form satisfies
$$
0<\Gamma_j=\log(C_jy_j)-h\log r
           =\log(1+E_j/r^h)\le\frac{3}{y_{j-1}} .
$$

Its arguments are primes from the set of 2 and the terminal
bases, together with the base $q_j$ of $y_j$ for a true step.
The sum of logarithms of the positive prime factors with
multiplicity is at most $h\log r+O(1)=O(ha)$, so the coefficient
parameter is $O(ha)$. The product of logarithmic heights of
the terminal bases and 2 is $O(a)$. A true step adds a factor
$\log q_j$ to that height product. A fictitious step adds none.
Apply the rational case of
[Matveev's logarithm bound, Corollary 2.3](https://www.mathnet.ru/eng/im314).

There is an effective uniform constant $K$, which can be
chosen at least 2, such that with
$$
D(a,h)=K a\log(2ah)
$$
the following implication holds. If $\log y_{j-1}\ge D(a,h)$,
the step is genuine and
$$
\log q_j\ge\frac{\log y_{j-1}}{D(a,h)}.
$$
Indeed, the lower bound is $-O(a\log(2ah))$ for
$\log\Gamma_j$ at a fictitious step, contradicting the upper
bound $-\log y_{j-1}+\log3$ when $K$ is large enough. A true
step gives the same lower bound times $\log q_j$, yielding
the stated inequality after enlarging $K$.

## Terminal exponents admit a uniform bound

The exact dyadic balance is
$$
\sum_{x\ {\rm odd\ primary}}v_2(x+1)=a+1,
$$
so there are at most $a+1$ odd rows in all. If $h\ge D(a,h)^{a+2}$,
start at $\log y_0=h\log r\ge h$ and apply the descent
implication for $j=1,\ldots,a+1$. Before each step
$\log y_{j-1}\ge h/D(a,h)^{j-1}\ge D(a,h)^2$.
All the steps are genuine, producing at least $a+2$ odd rows.
Hence
$$
h<\bigl(K a\log(2ah)\bigr)^{a+2}.
$$

With $t=\log h$, the difference
$$
t-(a+2)\log\bigl(K a(t+\log(2a))\bigr)
$$
is positive at $t=3a\log a$ for sufficiently large $a$,
and its derivative is then positive for all larger $t$.
This proves $h<a^{3a}$. Each odd primary is at most the
terminal of its chain, and each terminal base has logarithm
$O(a)$. Together with the row count this gives $\log N<a^{4a}$
for sufficiently large $a$.

## The long descent holds for every moving exponent

Set $J=\lfloor\log a/(5\log\log a)\rfloor$ and let $y_0=p^e$.

If $\log e\le(\log a)^2$, use the earlier
[seed-expanded form](erdos1052-three-chain-large-terminal-descent.md#exact-accumulated-correction).
Its upper bound is
$\log\Lambda_j\le -R_{j-1}+O((\log a)^2)$, where
$R_{j-1}=\min(a\log2,\log y_{j-1})$. The coefficient parameter
of Matveev's bound likewise has logarithm $O((\log a)^2)$.
Thus, while $R_{j-1}$ is sufficiently large compared with
$(\log a)^2$, a true step exists and its base has logarithm
at least $R_{j-1}/(D_0(\log a)^2)$ for a uniform $D_0$.
Starting with $R_0\gg a$, this bound can be iterated for $J$
steps, since $(D_0(\log a)^2)^J\le\sqrt a$ for large $a$.
The resulting lower bound remains above the cutoff needed
to apply the implication.

If $t=\log e>(\log a)^2$, use the direct form in the first
section. Now $\log D(a,e)=\log(Ka(t+\log(2a)))\le2\sqrt t$
for large $a$, uniformly over $t\ge(\log a)^2$. Hence
$D(a,e)^J\le\sqrt e$. Starting from $\log y_0=e\log p$,
the direct descent keeps the height at least
$\sqrt e\,\log p$ through $J$ steps and gives the same lower
bound on the logarithm of each new prime base. This height
dominates $D(a,e)$, which ensures all the steps are genuine.
Both regimes give the claimed bound $\exp(c\sqrt a)$.

## A pure dyadic obstruction at large $e$

For the large seed forms, $p$ has order $2a$ for base 2.
In the prime-index form this is the primitive divisor of
the final layer, which is the unique large seed prime.
For the Fermat prime the order is immediate from $a$ being a
power of two. Suppose the orders of $p$ modulo both other
terminal bases are powers of two dividing $e$. Then $p^e-1$
is divisible by both bases.

If in addition $v_2(p^e-1)\ge a$, consider the possible pure
rows
$$
z_i=1+\frac{p^e-1}{2^i},\qquad 0\le i\le a-1.
$$
For $i\le a-2$, one has $z_i\equiv1\bmod4$ and $z_i+1$ is
coprime to both fixed terminal bases. It is also coprime to $p$,
since $2^i(z_i+1)\equiv 2^{i+1}-1\bmod p$ and $i+1<2a$.
Thus $z_i+1$ has no odd terminal factor. Its multiplier must
be 2, and the next row must be $z_{i+1}$, or no cover is possible.
All $a$ displayed rows would belong to the same chain.
There are at least two other terminal rows in the large seed
forms, so this contradicts the dyadic row budget.

For the Fermat seed the dyadic condition holds automatically.
Thus when $e$ exceeds the bounded terminal bases and is a
power of two, at least one other terminal base must see an
order of $p$ with an odd factor. For the prime-index seed
$a=bm$ the dyadic condition holds when $e\ge2^{a-b}$, since
$v_2(p-1)=b$ and $v_2(p^e-1)=b+\log_2 e$. In that case the
initial Fermat factor $2^b+1$ automatically has power-of-two
order for base $p$, and the other small terminal must see an
order with an odd factor.

## The first odd transfer and its following row

Under the dyadic hypothesis $v_2(p^e-1)\ge a$, some bounded
terminal base must be supplied during the first pure steps. If
none were, the preceding obstruction would force $a$ rows on
the moving chain. For a terminal base $s$ the test on the
pure prefix is
$$
s\mid z_i+1
\quad\Longleftrightarrow\quad
p^e\equiv1-2^{i+1}\pmod s .
$$
This is periodic in $i$ with period $\operatorname{ord}_s(2)$.
The first odd transfer index $i$ is therefore less than the
largest such period of the bounded terminals. All surveyed
indices are eventually less than $a-1$. In the prime-index case,
when $e$ is a sufficiently large power of two, the initial
Fermat factor $r$ cannot contribute: $\operatorname{ord}_r(p)$
is a power of two dividing $e$. Only the other bounded
terminal $s$ can supply the first odd factor.

For any fixed $i$ at which the chain still has the pure row
$z_i$, including this first transfer, write $q^f$ for the
next smaller row. Such a row exists and its base tends to
infinity by the unconditional descent. Put
$\kappa=2^{i+1}-1$. The exact identity is
$$
p^e+\kappa=2^i m_{i+1}q^f.
$$
The moving prime does not divide $m_{i+1}$, since it cannot
divide $z_i+1$ for bounded $i$ and growing $p$. Thus the
coefficient $2^i m_{i+1}$ is supported on the fixed set of
2 and the bounded terminals.

If $e\ge4$, it is a power of two, so $X=p^{e/4}$ gives
a fixed quartic equation $X^4+\kappa=u q^f$ with $u$ an
$S$-unit. The uniform exponent theorem of
[Bérczes, Bugeaud, Győry, Mello, Ostafe and Sha, Theorem 2.2](https://arxiv.org/abs/2310.09704)
bounds $f$ for $f\ge2$ because $q$ lies outside $S$ and $u$
has $S$-norm 1. Their Theorem 2.1 then bounds $X$ for every
fixed $f\ge2$: the quartic is separable, with four distinct
roots, so it meets the hyperelliptic condition for $f=2$
and the superelliptic condition for $f\ge3$. The uniform
coefficient version of the exponent bound is also given by
[Győry, Pink and Pintér, Theorem 1](https://publi.math.unideb.hu/load_doc.php?p=980&t=pap).

For $e=1,2$ use $X=2^{a/2}$ and multiply the original
equation by $F^e$. The left side becomes the fixed separable
polynomial $(X^2+1)^e+F^e\kappa$. Its derivative can vanish
only where $X=0$ or $X^2+1=0$, and the polynomial is nonzero
at these points. The same theorems apply apart from
$(e,f)=(1,2)$. In that case reduce the exponents of the
fixed-support coefficient modulo 2 to get
$DY^2-X^2=1+F\kappa$ with $D$ in a finite set. For square
$D$ the fixed difference of squares bounds $X$. For nonsquare
$D$ the two factors $X\pm\sqrt D\,Y$ have fixed nonzero
product and sum $2X$. Dividing the sum by the power of 2
gives an effective S-unit equation.
[Effective S-unit theorem](https://arxiv.org/abs/1107.5756).

Thus $f=1$ for sufficiently large $a$. The case $i=0$
proves that the moving terminal's immediate predecessor is
prime for arbitrary $e$, even if the pure-dyadic condition
is absent. The uniformly bounded first transfer permits
taking the maximum of the same threshold over its finitely
many possible indices. In the sole-$s$ prime-index transfer,
if $s\equiv2\bmod3$, its contribution exponent must be even:
$z_i\equiv1\bmod3$, the binary contribution is exactly 2,
and the next large prime row must be $1\bmod3$ by the
[profile at 3](erdos1052-three-chain-three-supply.md).

## The first rows stay near the terminal height at very large $e$

The top-chain correction also bounds how much valuation can be
supplied near the largest row. This is the $p$-adic continuation
from the parallel research pass. Put $P=p^e$ and
$T_j=E_j+C_j<2C_j$, so $C_{j+1}y_{j+1}=P+T_j$.
For $T_j<P$ one has
$v_p(P+T_j)=v_p(T_j)\le\log T_j/\log p$.
For a bounded terminal prime $\ell$, or for $\ell=2$,
there is no contribution if $\ell\mid T_j$. Otherwise apply
[Yu's valuation bound](https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/89/4/110761/p-adic-logarithmic-forms-and-group-varieties-ii)
to the rational units $p,-T_j$ with coefficients $e,-1$.
It gives $v_\ell(P+T_j)=O(a\log(2e)(1+\log T_j))$.
The support of $C_{j+1}$ now gives
$$
1+\log C_{j+1}\le K_1a\log(2e)(1+\log C_j).
$$

For any $j$ with $(K_1a\log(2e))^j\le e^{1/4}$, this
inequality can be iterated from $C_0=1$, since it keeps
$T_j<P$. In particular $C_jy_j\ge P$ forces a genuine row
with $\log y_j=e\log p-O(e^{1/4})$. The corresponding $j$
top rows supply at most $O(e^{1/4}/\log p)$ copies of $p$,
because their exact supply is $v_p(C_j)$. If $e$ grows
faster than every power of $a$, the bound
$\log e=O(a\log a)$ shows that the range of $j$ tends to
infinity. Almost all supply to $p$ must come from deeper
rows or other chains, apart from the one binary copy.

At the first odd transfer write its odd multiplier as
$D=r^u s^v$. The new prime $q$ then satisfies
$q\equiv D^{-1}\pmod{2^{a-i-1}}$. If only
$s$ transfers, its next dyadic cost is $1$ for even $v$
and $v_2(s+1)$ for odd $v$. With both factors present,
the same Yu bound first gives $u,v=O(a\log(2e))$ because
$p^e+\kappa$ has fixed $\kappa$ in this bounded-depth
step. The 2-adic application to $D^2-1$ gives
$v_2(D+1)=O(\log(2+u+v))=O(\log a)$.
This is smaller than the modulus exponent for large $a$,
so in either case the next dyadic cost is exactly
$v_2(q+1)=v_2(D+1)$.
