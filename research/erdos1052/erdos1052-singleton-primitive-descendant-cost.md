# Physical descendant cost of singleton primitive rows

Let $q^e$ be a repeated origin in a downstream-closed collection of repeated groups, all with bases at most $P$. Suppose it has exactly one simple child, a singleton primitive quotient

$$
r=\frac{q^e+1}{q^h+1},\qquad e/h\text{ an odd prime},\quad 1\le h<e.
$$

The immediate odd baseline is the odd part of $q^h+1$. The intended regime is the low-phase case of `erdos1052-local-cyclotomic-divisor-gap.md`, where $h=2^s\le(P-1)/2$. Let $F_q$ contain $r$ and all its simple descendants stopping at repeated rows, let $N_q=|F_q|$, let $C_q$ be their total dyadic cost, and let $T_q$ be all their repeated payments. All prime factors of $T_q$ are at most $P$, but their valuations are arbitrary. Different such origins have disjoint physical forests, even if they return to the same repeated primes.

## A height bound that permits arbitrary branching

The exact subtree cut $r A_F=2^{C_q}T_q$ gives

$$
 C_q\log2+\log T_q+\log(q^h+1)-e\log q
 = \delta+\sum_{x\in F_q}\log(1+1/x),\qquad
 \delta=\log(1+q^{-e})>0.                                      \tag{1}
$$

Sort the actual simple primes $x_1<\dots<x_N=r$. For a prefix through $x_j$, subtract its exact abundance logarithm from the left of (1). Pool this prefix into one rational number, whose log height is at most $Z_j=\sum_{i\le j}\log(x_i+1)$. The form is always strictly positive because it equals the remaining abundance plus $\delta$. There is no assumption on disjointness between its prime arguments. Let $S_q=\operatorname{supp}T_q$, $s_q=|S_q|$, and choose an absolute constant $C$ sufficiently large. A convenient rational linear-form parameter is

$$
 U_q=C\,30^{s_q+8}(s_q+5)^5 (1+\log(q^h+1))\log(a+e\log q+3)
       \prod_{p\in S_q\cup\{q\}}(1+\log p).
$$

The coefficients are $O(a+e\log q+1)$ since dyadic cost is at most $a+1$, payments are bounded by the initial simple root mass, and the pooled rational argument has coefficient one. The degree-one case of [Matveev](https://www.mathnet.ru/eng/im314) bounds the negative log of the prefixed form by $U_q(1+Z_j)$. For $j<N$, its absolute value is at most $(N+1)/x_{j+1}$ because $q^e>r\ge x_{j+1}$. Thus

$$
 \log x_{j+1}\le U_q(1+Z_j)+\log(N+1).
$$

As $N\le a+1$, this gives $1+Z_{j+1}\le C U_q(1+Z_j)$. In particular

$$
 N_q\ge \frac{\log(1+\log r)}{\log(C U_q)}.                    \tag{2}
$$

This controls physical simple rows rather than just packet types. The proof handles any branching and any collisions of destinations after the simple forest. One may trade the extra baseline factor $1+\log(q^h+1)$ for the distinct ordinary prime logs in its factorisation, if cheaper. Since the forests are disjoint, $\sum_{q\text{ singleton}}N_q$ is genuinely spent from the dyadic budget. Formula (2) also gives an alternative weighted estimate for the singleton subset in determinant or packet-band arguments:

$$
 \sum_{q\text{ singleton}}N_q\log(C U_q)
 \ge\sum_{q\text{ singleton}}\log(1+\log r_q).
$$

The local height of $q$ and its actual repeated receiving support enter; no artificial caps on other groups are used.

## An effective bound on payments anywhere on a selected path

The path estimate holds for either singleton phase. Write
\(r=(q^e+1)/A\), where \(A=q^h+1\) in the low phase or
\(A=2\) in the high phase. At each edge of any selected
simple path, keep the full multiplier, including all
off-path children, the dyadic cost and repeated payments.
If their product through the previous row is \(M\), the
row \(y\) on the path satisfies \(r=My-W\), with \(0\le W<M\),
by composition of the identities \(u=m v-1\).
Consequently
\[
  AM(y+1)=q^e+C,\qquad C=1+A(M+W).
\]

For each prime \(t\le P\), \(t\ne q\), dividing \(C\)
gives valuation zero on the right. Otherwise apply
[Yu, Theorem 1 and (1.10), pp. 338–339](https://doi.org/10.4064/aa-89-4-337-378)
to the two \(t\)-adic units \(q,-1/C\) with exponents
\(e,1\). Their product minus one is nonzero and has
valuation \(v_t(q^e+C)\). The theorem only needs the
unit and nonvanishing hypotheses here. For odd \(t\equiv3
\pmod4\) use the rational field, and for \(t\equiv1\pmod4\)
use \(\mathbb Q(i)\), where the place over \(t\) has
ramification and residue degrees one. For \(t=2\) use
\(\mathbb Q(\zeta_3)\), with bounded local parameters.
Formula (1.10) for two arguments bounds the coefficient by
\(O(t/(\log(2t))^2)\); its height factors are bounded by
\(\max(1,\log q,\log t)\) and \(\max(1,\log C,\log t)\).
At \(t=q\), if \(v_q(C)\ne e\) then
\(v_q(q^e+C)\le v_q(C)\); otherwise \(q^e+C\le2C\).
Dividing by \(AM\) cannot increase any valuation.
It follows by summing that the log weight of the entire
\(P\)-smooth part of \(y+1\), including the dyadic part, is
at most \(B(R+\log M)\), where one may take
\[
  R=1+\log A,\qquad
  B=C_0 P^2(\log(2P))^2\log(e+3)
\]
for a sufficiently large effective absolute \(C_0\).
The estimate permits arbitrary payments outside that prime set.

In particular, at the root \(M=1\). If \(e\log q\ge\gamma a\)
and \(P\le a^\theta\), then \(BR=o(\log r)\) holds uniformly
for high-phase singletons at fixed \(\theta<1/2\), and for
low-phase singletons with \(h\le P\) at fixed \(\theta<1/3\).
For this uniformity, use \(e\ge\gamma a/\log P\) and the
eventual monotonicity of \(\log(e+3)/e\). Hence such roots
each supply another physical simple child.

## Counting charged rows on an unbranched path

Suppose the simple subtree is a single path, and let \(m\)
be the number of its physical rows that make any repeated
payment. The product \(M\) grows at each step by the dyadic
factor and the repeated payments. The same applies at the
terminal step if the next value is taken to be 1. Reserve
the entire available dyadic cost in advance by starting
the budget at \(Z=R+(a+1)\log 2\). Track \(Z\) plus the log
weight of repeated payments already made on the path.
Only charged rows increase this quantity. By the path
estimate each increase is at most \(B\) times the current
quantity, because it dominates \(R+\log M\). Therefore
\[
 \log r\le Z(1+B)^m.                                        \tag{3}
\]
This allows grouped payments to arbitrary numbers of
small repeated primes at every charged row.

For example, consider the exponent-maximal repeated origin
in a closure of the small binary receiver. Assume
\(g=\log(D/G)\ge\gamma a\) and \(P\le a^\theta\), where
\(0<\theta<1/2\). Write \(E=e\log q\) for the largest
height in this closure. The
[local height bound](erdos1052-local-cyclotomic-divisor-gap.md#the-small-receiver-height-bound-localises)
and the downstream determinant estimate give
\(\log E\gg_{\gamma,\theta}a^{1-\theta}\log a/\log\log a\).
If this origin is a singleton with an unbranched simple
subtree, then \(\log A=O(P\log P)\) and \(\log r\asymp E\).
From (3) and \(m\le a+1\) one first gets
\(\log E\ll a(\log a+\log(2+\log E))\), hence
\(\log E\ll a\log a\). Substituting back into \(B\) gives
\[
 m\gg_{\gamma,\theta}\frac{a^{1-\theta}}{\log\log a}.
\]
In the linear-height regime, the simpler bound
\(\log r\le (R+(a+1)\log2)(1+B)^m\) counts charged
rows. To count all rows at small depth instead, charge
the full smooth factor at every step. This gives
\(\log r\le R(1+B)^N\) when the path has \(N\) rows.
In particular at least three simple rows are required
in the low phase at fixed \(\theta<1/5\): a path with
\(N\le2\) would give \(R(1+B)^2=o(\log r)\), and a
branch already needs three rows.

## A long path or two large incomparable rows

The same estimates apply if the subtree branches.
Follow the largest simple child at every step. Fix a
threshold \(H>0\). Unless some row has two children of
log height greater than \(H\), every omitted sibling
on this path has log height at most \(H\). There are
at most \(a+1\) such physical children, so their total
cost in the multiplier is at most \((a+1)H\). Stop at
the first row of log height at most \(H\), or include the
terminal multiplier if the path ends above \(H\).
Reserving the dyadic and omitted-child budgets in
advance, as in (3), yields
\[
 \log r\le H+[R+(a+1)(\log2+H)](1+B)^m,
\]
where \(m\) counts charged rows before that exit.
For a singleton origin of maximal height as above,
take \(H=\sqrt{\log r}\). Either two incomparable
simple descendants exceed this threshold in log
height, or the largest-child path has
\(\Omega_{\gamma,\theta}(a^{1-\theta}/\log\log a)\)
charged rows before the exit. In the second case the
same inequality first gives \(\log E\ll a\log a\),
since the initial budget only uses a square root of
the root height.

## A sharper self-return bound on the same path

In this section write \(p\) for the repeated origin, \(C=A\) for the baseline divisor and \(E=e\log p\).
Let \(u_i\) count own returns on row \(i\), \(k_i\) its dyadic cost, \(v_{iq}\) its valuation to a different repeated base \(q\), and \(W_i\) its simple side children. Put \(H_j=\sum_{i\le j}u_i\) and \(A'_j=M_j/p^{H_j}\), where \(M_j\) is the product of multipliers through row \(j\), counting no own return in the multiplier. If \(u_i>0\), the identity \(Cr=p^e+1\) and \(H_i\le e\) give
\[
 p^{H_i}\mid C\sum_{j<i}A'_j p^{H_j}+1
      < 3C A'_{i-1}p^{H_{i-1}} .
\]
The bound follows from factor-of-two growth of \(M_j\). Thus
\[
 u_i\log p<\log(3C)+
 \sum_{j<i}\biggl(k_j\log2+\sum_{q\ne p}v_{jq}\log q+
                            \sum_{w\in W_j}\log w\biggr).
\]
The accumulated earlier own returns cancel exactly. On a full unary path, put \(K=\sum_jk_j\), write \(U_j=\sum_{q\ne p}v_{jq}\log q\) and let \(m_0\) be the number of self-marked rows. Summing and using the full leading product gives
\[
 E<(m_0+1)(\log(3C)+K\log2)
       +\sum_j \bigl(1+\#\{i>j:u_i>0\}\bigr)U_j .
\]
If all cross outputs occur after the last self mark, total self-return log mass is at most \(m_0(\log(3C)+K\log2)\). More generally if \(e\log p\) dominates the first term on the right, the group must send genuine cross output of log mass at least of order \(e\log p/(m_0+1)\), with early cross packets contributing the most to this inequality.

## Each singleton subtree has substantial cross-output

Write $T_q=q^H O$ where $O$ is supported on repeated bases other than $q$. In (1) use the three arguments $2,q,(q^h+1)O$. The positive form is at most $e^{-e\log q}+\log(1+e^{-g})\le2e^{-g}$ at near-ceiling scale $g=\log(D/G_*)$, because $e\log q\ge g$. Its exponent $e-H$ has logarithmic height controlled by $a+\log((q^h+1)O)+3$ using the same positive exact relation. Therefore

$$
 g\ll (1+\log q)(1+h\log q+\log O)
       \log(a+h\log q+\log O+3).                              \tag{5}
$$

For $g\ge\gamma a$, $h\le P\le a^\theta$ with fixed $\theta<1/2$, this implies $\log O\gg_\gamma a/[(1+\log q)\log(a+3)]$. If $\log O\ge a$ there is nothing to prove; otherwise the baseline term is $o(a)$ in (5). In particular the singleton cannot discharge its whole simple forest through self-returns. These cross-payments are actual payments from distinct physical forests and so add over all singleton origins, including when several of them share a destination. A coupled configuration that tries to retain all of the large singleton flow within each origin must pay this export on each origin separately. Together with the root estimate, for polynomially bounded $e$ and $\theta<1/3$, most of this cross-output must occur after the first primitive row.
