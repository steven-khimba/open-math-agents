# Bounds on combined returns in a simple forest

Let \(n\) be unitary perfect and fix a repeated odd prime power \(r^e\)
exactly dividing \(n\). Use the [simple supplier forest](erdos1052-compressed-suppliers.md)
rooted at the simple prime factors of \(r^e+1\). Here a simple prime
divides \(n\) exactly once. Give each vertex \(v\) the return \(h_v=v_r(v+1)\).

Choose a nonempty set of vertices with positive return. Write \(H\) for
the sum of their returns and \(s=e-H\). The repeated-origin size bound
gives \(s\ge1\). Keep the selected vertices and their ancestors, and let
\(T\) be the terminal set of this retained forest. Then

\[
  (1+r^{-s})\prod_{v\in T}(1-r^{-h_v})\le 1+r^{-e}.
  \tag{1}
\]

In particular, if \(|T|\le r-1\), some terminal has \(h_v\le s\).
This holds when the selection spans several trees or when \(n\) has
other repeated odd prime factors.

## Proof

At each vertex \(v\), write \(v+1\) as the product of its retained
children, the selected factor \(r^{h_v}\) if \(v\) was selected, and an
even integer multiplier. The multiplier absorbs the actual values of
omitted children and all other factors. Multiply over the retained
forest and cancel the internal vertices. If \(K\) is the product of the
multipliers and \(P\) is the product of the retained roots, then

\[
  A=\prod_{v\ {\rm retained}}\frac{v+1}{v}=\frac{K r^H}{P}>1.
\]

The retained roots are distinct simple prime factors of \(r^e+1\), so
\(P\mid r^e+1\). The positive integer

\[
  K+(K r^H-P)r^s=K(1+r^e)-Pr^s
\]

is a multiple of \(P\). Dividing by \(P\) shows that
\(A/r^H+(A-1)r^s\ge1\), or

\[
  A\ge\frac{1+r^{-s}}{1+r^{-e}}.
\]

Every retained terminal was selected. On the path from a terminal
\(v\) to its root, a parent \(p\) of a child \(w\) satisfies
\(p+1\ge2w\), hence \(p-1\ge2(w-1)\). The path abundance is
at most \((v+1)/(v-1)\) by multiplying the telescoping factors
\((1+1/(2^i(v-1)+1))\) for \(i\ge0\).
Since \(v+1\ge2r^{h_v}\), this is at most
\((1-r^{-h_v})^{-1}\). Multiplying over terminal paths covers
the retained forest, possibly counting some vertices several
times. Combining the two bounds for \(A\) gives (1).

If \(H\le s\), each selected return is at most \(s\). Otherwise
\(e\ge2s+1\). If every terminal has \(h_v\ge s+1\) and
there are at most \(r-1\) terminals, the left side of (1) is at
least \((1+r^{-s})(1-r^{-(s+1)})^{r-1}\). By strict Bernoulli,

\[
\begin{aligned}
 (1+r^{-s})(1-r^{-(s+1)})^{r-1}
 &>(1+r^{-s})(1-(r-1)r^{-(s+1)})\\
 &=1+(r^s-r+1)r^{-(2s+1)}
 \ge 1+r^{-e}.
\end{aligned}
\]

This contradicts (1).

## Consequences

Order the positive returns as \(h_{[1]}\ge\cdots\ge h_{[M]}\)
and put \(H_j=\sum_{i=1}^j h_{[i]}\). Selecting the \(j\)
largest gives at most \(j\) terminals. Thus for
\(j\le\min(M,r-1)\), \(h_{[j]}\le e-H_j\) and
\(e-H_{j-1}\le2(e-H_j)\). In particular,

\[
 H_j\le(1-2^{-j})e.
\]

Two simple primes together can return at most \(3e/4\).

If the full retained forest has at most \(r-1\) terminals, write
\(d=e-H_M\). Repeatedly remove a selected terminal and prune to the
remaining selections and their ancestors. Each removal adds at most
one new terminal, so the terminal count cannot increase. If the
removed returns in order are \(h_1,\dots,h_M\), each step gives
\(h_i\le d+\sum_{j<i}h_j\). Consequently \(e\le2^M d\).

## Ranked returns with arbitrarily many terminals

Select the \(j\) largest returns and put \(s_j=e-H_j\). There are
at most \(j\) retained terminals, each with return at least
\(h_{[j]}\). Equation (1) gives
\[
 (1-r^{-h_{[j]}})^j\le R_j,
 \qquad R_j=\frac{1+r^{-e}}{1+r^{-s_j}}<1.
\]
Concavity gives \(R_j^{1/j}\le1-(1-R_j)/j\), hence
\[
 h_{[j]}\le s_j+\lambda_j,
 \qquad \lambda_j=\log_r\frac{j(r+1)}{r-1}.
\]
Here \(1-R_j=r^{-s_j}(1-r^{-H_j})/(1+r^{-s_j})\), and both
\(s_j,H_j\) are at least one. Since
\(s_{j-1}=s_j+h_{[j]}\le2s_j+\lambda_j\), iteration gives
\(s_j\ge2^{-j}e-\lambda_j\). Thus for all \(M\) self-return sites
with external valuation \(d=e-H_M\),
\[
 e\le2^M\left(d+\log_r\frac{M(r+1)}{r-1}\right).
\]
In particular, \(d\le e^{1-\delta}\) forces
\(M\ge\delta\log_2 e-O_{r,\delta}(1)\). When \(d\) is bounded it gives
\(M\ge\log_2 e-\log_2\log e-O_r(1)\), with the constant also depending
on the bound on \(d\). Each of the \(M\) sites consumes a dyadic unit,
so these are logarithmic cost bounds without a branching cap.

## Shared budget across repeated origins

Let \(a=v_2(n)\) in a unitary perfect number. For each
repeated odd origin \(p\), write \(e_p=v_p(n)\),
\(d_p=e_p-H_p\) for its deficit after the returns from
its own simple forest, \(M_p\) for its number of such
return sites, and \(C_p\) for that forest's dyadic cost.
Let \(C_R\) be the total dyadic cost of the repeated
odd rows themselves, and put \(L_a=\log_3(2(a+1))\).
Then
\[
  \sum_{p\ \mathrm{repeated}}
      \log_2^+\frac{e_p}{d_p+L_a}\le a+1-C_R,
  \qquad \log_2^+ x=\max(0,\log_2 x).                 \tag{9}
\]
Indeed the ranked-return bound gives
\(e_p\le2^{M_p}(d_p+L_a)\), using
\(M_p\le a+1\) and \((p+1)/(p-1)\le2\).
When there is no return, \(e_p=d_p\).
The return sites across different origin groups are
distinct simple rows, and \(M_p\le C_p\).
The full dyadic budget therefore bounds \(\sum_p M_p\).

A [prefix carry bound](erdos1052-self-transfer-polynomial.md#cost-above-the-first-return-on-each-branch)
charges more for a group with little external input.
Write \(\beta=\log_3 2\) and use \([x]_+=\max(x,0)\).
The two bounds give
\[
 \sum_p
 \left[
   \log_2^+\frac{e_p}{d_p+L_a}
     -\beta\log_2\frac{2(p^{d_p}-1)}{p-1}
 \right]_+
  \ \le\ (1-\beta)(a+1-C_R).                         \tag{10}
\]
For \(M_p>0\), the prefix bound gives
\(M_p\le(1-\beta)C_p+
 \beta\log_2(2(p^{d_p}-1)/(p-1))\).
For \(M_p=0\) the summand vanishes.
In particular a column with \(d_p=1\) and return ratio
\(e_p/(1+L_a)>T>2^\beta\) uses at least
\((\log_2 T-\beta)/(1-\beta)\) units of cost
in its own simple forest.

These bounds also expose large inter-group supply.
For \(r\ge1\) repeated odd origins let
\(\mathcal E=(\prod_p e_p)^{1/r}\). If no one outside
group supplies more than \(D\) copies to any repeated
column, then \(d_p\le rD\): its outside suppliers are
at most \(r-1\) other repeated groups and the binary
group. Equation (9) gives
\[
 \mathcal E \le 2^{(a+1-C_R)/r}(rD+L_a).
\]
Thus a large geometric mean of repeated exponents
requires large inter-group valuation or a large
budget for simple rows. These alternatives permit
large inter-group transfers and leave the uniform
bound on \(a\) open.
