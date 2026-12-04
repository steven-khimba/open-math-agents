# Large rows below the moving seed terminal

Write $a=v_2(N)$. In the two large seed branches of a three-chain
full-primary cover, write $Fp=2^a+1$, with $p$ the unique large
seed prime and $F$ from the fixed set $\{1,5,17,257,65537\}$.
For sufficiently large $a$, the seed pays exactly one copy of
$p$ and the other terminal bases are bounded. Put $p^e$ for
the terminal primary based on $p$. These inputs are established in
the [small-phase reduction](erdos1052-three-chain-two-shared-bases.md)
and [moving-exponent reduction](erdos1052-three-chain-shared-supply.md).

Two consequences follow.

- If $e\le a^K$ for a fixed $K$, the chain below $p^e$ contains
  at least $\lfloor\log a/(3\log\log a)\rfloor$ further rows for
  sufficiently large $a$. The prime base of every one of those
  rows is at least $\exp(c\sqrt a)$ for an effective $c>0$.
- If $e$ stays bounded, then at each fixed distance below $p^e$
  the prime base is at least $\exp(c_j a)$ and the exponent of
  that row is bounded. The immediate smaller row is prime for
  all sufficiently large $a$.

The lower thresholds on $a$ are effective and have not been
evaluated. The argument applies to either large seed form.

## Exact accumulated correction

Write the descending rows on the chain as $y_0=p^e,y_1,\ldots$,
and let $m_i=(y_{i-1}+1)/y_i$. Each multiplier is even. If the
chain stops at $y_{j-1}$, use the fictitious last row $y_j=1$
and multiplier $m_j=y_{j-1}+1$. This last convention allows a
root to be tested by the same calculation as a true link.

Let $C_j=\prod_{i=1}^j m_i$, $C_0=1$, and
$E_j=\sum_{i=0}^{j-1} C_i$. Telescoping gives
$$
 C_jy_j=p^e+E_j,\qquad
 E_j<2C_{j-1},\qquad C_{j-1}(y_{j-1}-1)<p^e .
$$
For the last inequality, $C_{j-1}y_{j-1}=p^e+E_{j-1}$ and
$E_{j-1}<C_{j-1}$ because successive products at least double.

All odd primes of a multiplier are terminal bases. This includes
the fictitious last multiplier, since an actual root has no
selected recipient below it. Let $S$ contain 2 and the other
terminal bases. In the applications every prime factor of $F$
already lies in $S$. Write $C_j=U_jp^{u_j}$ with $U_j$ supported
on $S$. The factors of $p$ in these multipliers come from distinct
odd rows. Their exponent sum satisfies $u_j\le e-1$, because
the binary row already pays one copy of $p$. Thus $d=e-u_j\ge1$.

After substituting $Fp=2^a+1$, the positive logarithmic form is
$$
 \Lambda_j=\log(F^d U_j y_j)-ad\log2
     =d\log(1+2^{-a})+\log(1+E_j/p^e).
$$
In particular, for $R_{j-1}=\min(a\log2,\log y_{j-1})$,
$$
 0<\Lambda_j\le e\,2^{-a}+\frac{2}{y_{j-1}-1}
                  \le (e+3)\exp(-R_{j-1}).
$$
In the prime logarithm expansion of $\Lambda_j$, the absolute
value of every coefficient times its prime logarithm is
$O(ea)$, uniformly in $j$. For the positive contributions this
follows by bounding $\log(F^d U_jy_j)=ad\log2+\Lambda_j$.
The subtraction at the prime 2 satisfies the same estimate.
The support is the fixed set $S$, with at most one extra prime,
the base of $y_j$.

## A long chain of large rows

Use the rational case of [Matveev's logarithm bound, Corollary 2.3](https://www.mathnet.ru/eng/im314).
When $e\le a^K$, the unweighted coefficient parameter has
logarithm $O_K(\log a)$. The product of logarithmic heights
is bounded if $y_j=1$ or has base in $S$. Otherwise it is
$O_S(\log q_j)$, where $q_j$ is the base of $y_j$ outside $S$.
All constants can be made uniform over the finitely many
bounded terminal-base pairs.

If $R_{j-1}$ is larger than a suitable constant times $\log a$,
comparison with the upper bound rules out both $y_j=1$ and a
base in $S$. In the remaining case, increasing the constant
and using $R_{j-1}\gg\log a$ gives
$$
 \log q_j\ \ge\ \frac{R_{j-1}}{D\log a}
$$
for an effective $D$. Moreover $R_j\ge R_{j-1}/(D\log a)$,
since $y_j$ is a power of $q_j$ and $R_{j-1}\le a\log2$.
The initial $R_0$ is bounded below by a positive constant
times $a$ since $p=(2^a+1)/F$.

Iterate while $j\le \log a/(3\log\log a)$. For sufficiently
large $a$, $(D\log a)^j\le\sqrt a$ throughout this range.
The induction keeps all $R_{j-1}$ of order at least $\sqrt a$,
so the logarithm estimate remains applicable. Every step
produces a true row with a new prime base outside the fixed
support and with $\log q_j\ge c\sqrt a$.

## At fixed distance with bounded $e$

Now use Matveev's weighted parameter with the variable prime
$q_j$ as the last argument. The effective coefficient parameter
is at most $\max(1,D_1a/\log q_j)$ when $e$ is bounded, because
the preceding estimate bounds every coefficient times its
logarithmic height by $O(a)$. The contribution from the
height product is $O(\log q_j)$.

Suppose $R_{j-1}\ge c_{j-1}a$, as holds at the top. Then the
upper bound gives $\log\Lambda_j\le-c_{j-1}a+O(1)$.
A fictitious last row or a base in $S$ is again impossible.
With $V=a/\log q_j$, the weighted lower bound gives
$$
 V\ll_{S,j,e}1+\log^+V,
$$
so $V$ is bounded. In particular $\log q_j\gg_{S,j,e}a$.
This propagates the induction at every fixed distance $j$.
The exponent of $y_j$ is bounded because
$\log y_j\le\log(F^dU_jy_j)=O_e(a)$.

For the first actual row, write $y_1=q_1^f$. The previous
[fixed terminal exponent reduction](erdos1052-three-chain-shared-supply.md#repeated-predecessors-at-fixed-terminal-exponent)
bounds $a$ for each fixed divisor $k\ge2$ of $f$. More explicitly,
it absorbs the fixed-support multiplier into finitely many
possible coefficients modulo $k$ and uses an effective
superelliptic or S-unit estimate. Since both $e$ and $f$ now
range over finite sets, every case with $f\ge2$ is bounded.
Thus $y_1=q_1$ for sufficiently large $a$.

The same weighted estimate gives a bound for the immediate
smaller row when $e$ varies. If $e\le2^{a/2}$, then the upper
bound at $j=1$ is $O(2^{-a/2})$. The weighted parameter is
$O(\max(1,eV))$, which gives $V\ll_S1+\log e$ and hence
$f\ll_S e(1+\log e)$. This last estimate does not require
the fixed-exponent superelliptic step.
