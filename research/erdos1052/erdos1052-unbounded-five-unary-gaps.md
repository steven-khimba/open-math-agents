# Uniform exclusions for powers of five with three unary arms

Let \(T=5^e\) be the total binary transfer and let
\(W=T/2^{\lfloor\log_2T\rfloor}\). With at most three unary seed arms,
no unitary perfect number has one of the following combinations:

- \(e\ge5\) and \(399/200\le W\le1999/1000\).
- \(e\ge23\) and \(2-2^{-53}\le W<2\).

There is no bound on \(e\) or on the number, position, or multiplicity
of returns to 5 along an arm. The first interval alone excludes a
positive-density set of exponents \(e\), of natural density
\(\log_2(1999/1995)\).

## Search with no return cap

The [capped unary search](erdos1052-five-power-unary-gaps.md#the-exact-capped-search)
bounds the next row by an abundance horizon \(H\) independent of any
bound on repeated outputs. Every candidate row below that horizon
satisfies \(2\cdot5^j\le H+1\) if its successor spends \(5^j\), since
the successor also contains an even factor. Thus there are finitely
many local amounts to try, even when the remaining budget is
unrestricted. After each candidate the search retains this
unrestricted budget. Every finite unary forest with at most three
terminals and with repeated output only at 5 is covered by this
relaxation. The [exact verifier](erdos1052-unbounded-five-unary-gaps.py)
checks the half-open gaps
\[
 [997/500,1999/1000),\qquad [2-2^{-52},2),
\]
in 84 and 820 states respectively.

## From an abundance gap to nonexistence

Let \(a=v_2(n)\). The simple binary forest has abundance
\(W/(1+2^{-a})\), strictly below \(W\). If \(W\in(L,U]\) and
\([L,U)\) is one of the gaps, that abundance is below \(L\), so
\(2^a<L/(W-L)\).

Also \(T\le2^a+1\). To see this, multiply the odd successors of the
binary and simple rows and cancel the simple prime factors in the
group. The ratio between the odd successor of a simple row \(p\) and
\(p\) is at most \((p+1)/(2p)<1\). The seed therefore bounds the
total repeated transfer that can leave the binary group.

In the first stated window \(W-L\ge1/1000\), so \(2^a<1994\);
then \(T\le1025<5^5\). In the second window \(W-L\ge2^{-53}\),
so \(2^a<2^{54}\) and \(T\le2^{53}+1<5^{23}\). These contradict
the respective lower bounds on \(e\). Finally
\(W=2^{\{e\log_2 5\}}\), where \(\log_2 5\) is irrational by
unique factorisation. The fractional parts of this irrational
rotation are equidistributed, giving the density of the first window.
