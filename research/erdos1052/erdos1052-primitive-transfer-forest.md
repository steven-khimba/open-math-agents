# A reduced transfer determinant from primitive receiving columns

Use the [downstream determinant estimate](erdos1052-terminal-component-determinant.md#extending-the-bound-across-several-components)
for a repeated base \(p\) and its closed downstream set \(S\).
Write \(V_{ij}\) for the supply from group \(i\) to \(j\),
\(e_j\) for the full exponent at \(j\), \(c_j\) for its
group's dyadic cost, \(u_j=e_j-\sum_{i\in S}V_{ij}\) for
its exterior receipt, and \(d_j=e_j-V_{jj}\). Then \(d_j>0\).
Define the primitive receiving scale \(g_j\) and degree \(t_j\) by
\[
  g_j=\gcd\bigl(u_j,(V_{ij})_{i\ne j}\bigr),\qquad
  t_j=d_j/g_j .
\]
Zero inputs can be included in this gcd. At least one of the
listed integers is positive, since their sum is \(d_j\).
For a nonempty \(U\subseteq S\) put
\[
 \rho(U)=\min\left(1,\sum_{j\in U}
       \frac{u_j+\sum_{i\notin U}V_{ij}}{d_j}\right).
\]
Here and below the internal indices range over \(S\).
For every family \(\mathcal U\) of pairwise disjoint nonempty
subsets of \(S\), the actual reduced denominator \(h_p\) in
the two-logarithm bound satisfies
\[
 h_p\ \le\ g_p\,\prod_{j\in S} t_j\,
                     \prod_{U\in\mathcal U}\rho(U).                 \tag{1}
\]
The product over subsets can be omitted. Any common valuation
scale at a receiver other than \(p\) is cancelled exactly before
the two-logarithm estimate. Nearly closed sets can reduce the
remaining determinant even if they contain many nonzero edges.

## The exact forest formula

Write \(M=\operatorname{diag}(e)-V\), and set
\(M'=M\operatorname{diag}(g_j^{-1})\). This matrix is integral
and has determinant \(\Delta'>0\), since \(M\) does. In the
elimination of the other prime logarithms the coefficient of
\(\log 2\) at \(p\) is
\[
 (M^{-1}c)_p=(M'^{-1}c)_p/g_p .
\]
In particular its denominator in lowest terms, \(h_p\), divides
\(g_p\Delta'\). There is no divisibility assumption on the
group costs.

In column \(j\), \(M'\) is the sum of an exit term
\((u_j/g_j)\mathbf e_j\) and the transfer terms
\((V_{ij}/g_j)(\mathbf e_j-\mathbf e_i)\) for \(i\ne j\),
where the bold symbols are coordinate vectors. Expand the
determinant multilinearly in these choices. The chosen edges
run backward from a recipient \(j\) to its supplier \(i\).
A directed cycle gives a linearly dependent collection of
columns because the corresponding unweighted columns sum
to zero. Every choice with no directed cycle has unweighted
determinant one by ordering vertices along the resulting
trees towards their exits. Thus the determinant is the sum
of the weights of the choices with no cycle. Equivalently,
choose independently at each vertex \(j\), with an exit
probability of \(u_j/d_j\) and a move to \(i\ne j\) with
probability \(V_{ij}/d_j\). Then
\[
 \Delta'=\prod_{j\in S}t_j\,
   \Pr(\text{the chosen edges contain no directed cycle}).
\]
An acyclic choice must exit each nonempty \(U\) in at least
one place, either by taking an exterior receipt or by moving
to a supplier in \(S\setminus U\). The chance of some such
choice is at most \(\rho(U)\) by the union bound. Choices
for disjoint \(U\) involve disjoint sets of vertices and
are independent. This proves (1).

## Fractional cuts and diffuse recycling

Write \(Q_{ij}=V_{ij}/d_j\) for \(i\ne j\), with zero diagonal.
Then \(M'=(I-Q)\operatorname{diag}(t_j)\). The backwards
transitions have spectral radius less than one by absorption,
and the same holds for any principal restriction \(Q_U\). The
trace expansion gives
\[
 -\log\det(I-Q_U)=\sum_{n\ge1}\operatorname{tr}(Q_U^n)/n .
\]
Each summand counts weighted closed walks in \(U\). Thus for
any nonnegative weights \(\lambda_U\) with
\(\sum_{U\ni j}\lambda_U\le1\) at each vertex,
\[
 -\log\det(I-Q)\ge \sum_U\lambda_U[-\log\det(I-Q_U)].
\]
Indeed each closed walk is counted with total weight at most
one, by choosing any vertex on that walk. The exit argument above
gives \(\det(I-Q_U)\le\rho(U)\), so (1) also holds with the
factor \(\prod_U\rho(U)^{\lambda_U}\) for overlapping cuts.

A diffuse block improves the exit factor from total to average
leakage. If \(U\) has size \(m\), all entries of \(Q_U\) are
at most \(C/m\), and \(\varepsilon_j=1-\sum_{i\in U}Q_{ij}\),
then
\[
 \det(I-Q_U)\ll_C \overline\varepsilon,\qquad
 \overline\varepsilon=m^{-1}\sum_{j\in U}\varepsilon_j.
\]
For small enough \(\overline\varepsilon\), keep the columns and
rows with loss at most \(\sqrt{\overline\varepsilon}\).
At most \(m\sqrt{\overline\varepsilon}\) vertices are removed,
so the remaining column sums are at least
\(1-(C+1)\sqrt{\overline\varepsilon}\ge1/2\).
Consequently the Perron root \(r\) of \(Q_U\) is at least \(1/2\).
For a nonnegative right Perron vector \(v\) with
\(\sum_jv_j=1\), one has \(v_j\le C/(mr)\) using the entry bound.
Summing the eigenvector equation yields
\(1-r=\sum_j\varepsilon_jv_j\le2C\overline\varepsilon\).
For the remaining eigenvalues \(\nu\),
\(\log|1-\nu|\le-\Re\nu+|\nu|^2/2\). Their real parts
sum to \(-r\) since the diagonal vanishes, and the sum of
squared moduli of all eigenvalues is at most the squared
Frobenius norm, which is at most \(C\).
This gives \(\det(I-Q_U)\le e^{1+C/2}(1-r)\).
When the average loss is bounded away from zero,
\(\det(I-Q_U)\le1\) gives the result directly.
The fractional cut inequality allows either estimate at each
block, whichever gives the smaller factor.

## Consequences at a small dyadic gap

Write \(a=v_2(n)\), let \(D\) denote binary transfer and
\(G=2^b-D\) the gap at the residual dyadic cost \(b\).
In the regime \(\log(D/G)\gg a\), the
[local receiver sieve](erdos1052-local-receiver-sieve.md)
supplies an indirectly fed \(p\le(\log(a+3))^{O(1)}\).
All residual physical rows are at least \(D/G\). The
downstream determinant bound therefore requires
\[
  \log g_p+\sum_{j\in S}\log t_j
       +\sum_{U\in\mathcal U}\log\rho(U)
     \gg \frac{a}{\log\log(a+3)}
\]
for large \(a\).
The binary payment into \(p\) is an exterior receipt into \(S\), so its gcd satisfies
\(g_p\le u_p\) and \(u_p\log p\le\log D\) by the exact
[downstream cut budget](erdos1052-upward-simple-feedback.md).
In particular \(\log g_p=O(\log a)\) then. For example, with
\(S\) of size at most \(a^\theta\), fixed \(\theta<1\), and a
uniform polynomial bound on the \(t_j\) throughout \(S\),
the resulting right-hand budget is \(O(a^\theta\log a)\).
Such a family is excluded, even if the unnormalised
valuations and the number of transfers per receiver grow
arbitrarily. For a general receiver the same application requires
an exterior receipt into the particular receiver used in the determinant.

More generally, under the same bound on \(|S|\), fix any
\(B>0\). The terms with \(t_j\le a^B\) contribute at most
\(B|S|\log a=o(a/\log\log a)\). The
[packet-band estimate](erdos1052-near-ceiling-packet-bands.md)
bounds \(\log t_j\le\log e_j\) using only the profile of the
group at \(j\). Writing \(L_j\) for its band count, \(s_j\)
for its number of receiving bases and \(P\) for the largest
base in \(S\), one obtains
\[
  \sum_{\substack{j\in S\\t_j>a^B}}(1+L_j)
     [\log(a+3)+(s_j+1)(1+\log\log(3P))]
      \gg \frac{a}{\log\log(a+3)} .
\]
For each fixed polynomial cutoff, receivers above that
cutoff must supply the stated outgoing packet complexity.
This combines incoming divisibility with outgoing sparsity.

The choice \(U=S\) saves at least one exterior factor:
\[
 h_p\le g_p\sum_{j\in S}\frac{u_j}{g_j}
                      \prod_{i\ne j}t_i .
\]
If all exterior receipts are at a single vertex \(j\),
the factor in the forest probability can be taken to be
exactly \(u_j/d_j\) before any other disjoint tests.
The remaining arithmetic issue is to deduce cancellation
or small exit probabilities from the powers in actual
simple-row successors.
