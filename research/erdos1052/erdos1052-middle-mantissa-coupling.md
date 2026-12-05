# A compulsory charge on one side at middle binary mantissas

Let \(n\) be unitary perfect, let \(a=v_2(n)\), and let \(D>1\) be
the full binary transfer in the
[compressed supplier decomposition](erdos1052-compressed-suppliers.md).
Put \(W=D/2^{\lfloor\log_2D\rfloor}\). The abundance of the simple rows
assigned to the binary origin and the abundance of all residual odd
rows are, respectively,
\[
 A_{\mathrm b}=\frac{W}{1+2^{-a}},
 \qquad A_{\mathrm r}=\frac2W.
\]
Let \(F_{\mathrm b}\) be the simple forest assigned to the binary
origin, and let \(F_{\mathrm r}\) contain the remaining simple odd
rows. Both are closed under simple children, because each simple
odd prime has precisely one supplier and following simple suppliers
upwards has a unique first origin. A charged row of one forest is a
simple prime that pays an odd prime with repeated exponent in \(n\).
For \(F=F_{\mathrm b}\) or \(F_{\mathrm r}\), let \(S_F\) be its actual
set of charged receiving primes; direct seed payments and payments
made by repeated rows are excluded from this definition.

Use the [certified pure no-3 cap](erdos1052-pure-prime-square.py)
\[
 H_0=\frac{1319}{1000}.
\]
Define
\[
 P=\prod_{q\ge5\ {\rm prime}}(1+q^{-2})=\frac{54}{5\pi^2},
 \qquad
 G=H_0P\,\frac{49}{50}\frac{169}{170}\frac{961}{962}.
\]
Here \(G\approx 1.404692\) and \(2/G\approx1.423800\).
Fix a compact subinterval \(I\) of \((H_0,2/G)\). For sufficiently
large \(a\) with \(W\in I\), there are constants \(C,\rho>0\),
depending only on \(I\), such that
\[
 \sum_{\substack{q\in S_F\\ q\le(\log(a+3))^C}}\frac1q>\rho,
 \tag{1}
\]
where \(F=F_{\mathrm b}\) if \(3\notin F_{\mathrm b}\) and
\(F=F_{\mathrm r}\) if \(3\in F_{\mathrm b}\).
In particular, one of the selected side's simple rows pays a
repeated prime at most \((\log(a+3))^C\). The result is valid in
the dominant-transfer regime and does not require that regime.
It imposes no bound on the number, exponent or size of the
other repeated bases.

## A pure prefix coupled to the repeated full rows

Suppose \(3\in F_{\mathrm b}\), so 3 is simple. Let \(P_0\) be any
closed pure subset of \(F_{\mathrm r}\), and let \(A(P_0)\) be its
abundance. The factors from all repeated odd rows satisfy
\[
 A_{\rm rep}\le
 P\prod_{q\in P_0}(1+q^{-2})^{-1}.
 \tag{2}
\]
Every repeated base is at least 5 and has exponent at least two,
and a base in \(P_0\) is simple instead. The identity for \(P\)
follows from \(\prod_q(1+q^{-2})=\zeta(2)/\zeta(4)=15/\pi^2\)
after removing 2 and 3. We claim \(A(P_0)A_{\rm rep}\le G\).

In a pure simple forest each terminal is a Mersenne prime.
Assign each row to one terminal descendant. Rows assigned to a
terminal \(q\) form a subsequence of its upward path; successive
entries grow at least by the map \(x\mapsto2x-1\).
Consequently the assigned path abundance is at most \((q+1)/(q-1)\).
A collection of terminal paths has combined reciprocal abundance
at least \(1-\sum_q 2/(q+1)\), by the product inequality
\(\prod(1-t_i)\ge1-\sum t_i\).
A pure forest omitting simple 3 has only rows equal to \(1\bmod3\),
since a row \(2\bmod3\) would supply 3.
A unary parent therefore has odd dyadic cost: if its sole child
is \(x\), then the parent \(2^c x-1\equiv1\bmod3\) gives \(c\) odd.

- If \(7\notin P_0\), every terminal has exponent at least 5.
  Even exponents give composite Mersenne values. Allowing all odd
  exponents at least 5 gives total reciprocal deficit at most
  \(2^{1-5}/(1-2^{-2})=1/12\). Thus \(A(P_0)A_{\rm rep}\le(12/11)P\).
- If \(7\in P_0\) and \(31\notin P_0\), bound the path from 7.
  Its first parent, if present and different from 13, is at least
  55. A unary parent has odd cost, and a fork has another child
  above or equal to a distinct terminal, hence at least 31.
  If its first parent is 13, the next ancestor, if present, is
  at least 103: the next unary candidate of cost one is the
  composite 25, and a fork costs at least \(2\cdot13\cdot31-1\).
  The full path bound is therefore at most
  \((8/7)(14/13)(104/102)=832/663\).
  The competing bound with first parent at least 55 is
  \((8/7)(56/54)=32/27\), which is smaller.
  All other terminals have exponent at least 7, so their
  reciprocal deficits sum to at most \(1/48\).
  In (2) remove the factor at 7 to get
  \(A(P_0)A_{\rm rep}\le (832/663)(48/47)P(49/50)\).
- If 7 and 31 occur but 13 does not, the path from 7 has its
  first parent at least 55, if it has one. The other terminals
  have exponent at least 5. Thus
  \(A(P_0)A_{\rm rep}\le(32/27)(12/11)P(49/50)(961/962)\).
- If 7, 13 and 31 all occur, use \(A(P_0)\le H_0\) and
  remove the three factors in (2), giving exactly the bound \(G\).

The first three bounds divided by \(P\) are strictly less than
\(H_0(49/50)(169/170)(961/962)\), by rational cross multiplication.
This proves the claim without individually bounding any repeated
exponent or needing to identify its supplying group.

## The selected side must have positive charge

Choose \(\eta>0\) so that, uniformly for large \(a\) and \(W\in I\),
\[
 \log(A_{\mathrm b}/H_0)>\eta,\qquad
 \log(A_{\mathrm r}/G)>\eta .
\]
If a cutoff \(H\) contains no charged row of \(F\), then the set
of its rows through \(H\) is pure. A simple child is always
smaller than its supplier, and no small row pays a repeated
prime by hypothesis. If \(3\notin F_{\mathrm b}\), this pure
binary prefix has abundance at most \(H_0\). If \(3\in
F_{\mathrm b}\), the pure residual simple prefix, multiplied
by **all** the residual repeated rows, has abundance at most
\(G\), by the preceding calculation. Hence in either case
\[
 \sum_{\substack{p\in F\\p>H}}\log(1+1/p)>\eta .
 \tag{3}
\]

There is also a cutoff-free version. Delete each charged row of
\(F\) and all its simple ancestors. The retained forest is pure.
The log abundance removed is at most
\[
 \sum_{p\in F\text{ charged}}\log\frac{p+1}{p-1}
 \le 6\log(3/2)\sum_{p\in F\text{ charged}}\frac1{p+1}.
 \tag{4}
\]
The upward path bound gives the first inequality even at forks;
overcounting intersections only increases the right-hand side.
For \(p\ge5\), \((p+1)\log((p+1)/(p-1))\) is decreasing, with
value \(6\log(3/2)\) at 5. Since \(3+1\) has no odd divisor,
every charged row has \(p\ge5\). The pure retained bound implies
that (4) is at least \(\eta\) on the selected side. In particular
the choice of side gives a positive amount of weighted charge,
even with arbitrary receiving support.

The [bounded-reciprocal-support tail sieve](erdos1052-binary-transfer-support-tail.md)
applies separately to either simple forest. Its zero-child count
uses \(S_F\); a one-child row has form \(2^c d r-1\) with distinct
simple child \(r\) and \(d\) supported on \(S_F\); and the
multichild estimate uses uniqueness of both selected children.
Removing charged ancestors leaves a pure forest in either side.
There is no use in that proof of which origin pays the roots.
Consequently if \(\sum_{q\in S_F}1/q\le M\), (3) forces
some charged row below a bound depending only on \(I,M\).
When the reciprocal bounds hold on both sides, a sequence with
both least charged receiver primes tending to infinity is ruled
out throughout \(I\). If only binary charged recipients become
rough with bounded reciprocal mass, then simple 3 must lie in the
binary forest and the compulsory charge is in the residual side.

## Polylogarithmic cutoff from the actual receiving ledger

Apply the [local receiver sieve](erdos1052-local-receiver-sieve.md)
to the selected side. For any fixed reciprocal-mass bound \(M\),
one can choose \(H,C\) so that its tail through a cutoff
\(H\) is less than \(\eta\) whenever the reciprocal mass of
\(S_F\) below \((\log(a+3))^C\) is at most \(M\).
In view of (3), a charged row through \(H\) must then occur.
Taking \(M=1\) and \(\rho<1/(H+1)\) proves (1).

The [valuation-sensitive ledger sieve](erdos1052-receiving-columns.md#a-stronger-condition-from-the-full-incoming-ledger) quantifies an alternative to a bounded charged row.
For each fixed \(B,M_1>0\), there are cutoffs \(H,C\) such that,
in the absence of a charged row through \(H\) in the selected side,
\[
 \sum_{\substack{q\le(\log(a+3))^C\\ q\in S_F,\ V_q>q^B}}\frac1q>M_1.
\]
Here \(V_q=\sum_{p\in F}v_q(p+1)\) is the local receiving
valuation. The linked ledger proof first discards at most \(O(t)\)
log abundance by assigning a row satisfying
\(V_q\le t(p+1)/(q\sqrt{1+\log q})\) to one such divisor \(q\).
The remaining rows in a block \(Z\le p<2Z\) avoid \(-1\)
modulo every odd \(q\le Y=\exp(\log(2Z+1)/(\log\log(2Z+1))^2)\)
with \(V_q\le tZ/(q\sqrt{1+\log q})\).
The last threshold exceeds \(q^B\) for all these \(q\) once
\(Z\) is large. Thus the same mixed-residue sieve only needs
the reciprocal mass of the local \(V_q>q^B\) recipients up
to \(U=(\log(a+3))^C\). In the tail estimate use
\(\min(U,Y)\) in place of \(\min(U,Z^{\gamma/12})\).
The sum of \(1/(\log Z\log Y)\) over large dyadic blocks is
convergent, and the sum of \(1/(\log Z\log U)\) through
\(a^2\) is \(O(1/C)\). Taking \(t\) small and then \(H,C\)
large enough contradicts (3) if the local high-capacity mass
is at most \(M_1\).

## The earlier no-3 gaps and their residual reflections

The same local argument extends the certified pure no-3 gaps
\([1.060,1.142)\) and \([1.245,1.252)\), among others in the
[exact pure-gap replay](erdos1052-prime-transfer-intervals.py).
For \(W\) in a compact interior of either gap, \(A_{\mathrm b}<4/3\)
and so the binary forest omits 3. Choose \(\eta>0\) such that
an abundance within \(\eta\) downwards in log of \(A_{\mathrm b}\)
is still in the gap. A charge-free small binary prefix would
therefore be impossible if the tail were below \(\eta\).
Both the local reciprocal-bound version and (1) apply to the
binary side, without a fixed or squarefree transfer assumption.

There is a complementary residual test when simple 3 lies in the
binary forest. If the **actual** residual simple abundance
\(2/(W A_{\rm rep})\) lies in a compact interior of a certified
pure no-3 gap, the same argument applies to the residual side.
For example, if the least repeated full row tends to infinity,
then \(A_{\rm rep}\to1\): when all repeated full rows exceed \(Y\),
their log abundance is at most \(\sum_{q\ {\rm prime}}
\min(Y^{-1},q^{-2})=O(Y^{-1/2})\).
Thus the reflected window
\((2/1.252,\ 2/1.245)\) forces the residual charge when 3
is binary simple. If 3 is outside the binary forest,
that same window is above \(H_0\) and forces the binary charge.

The coupling excludes a middle interval when both local receiving
supports stay rough with bounded reciprocal mass, or when their
small-prime masses are too small at the polylogarithmic cutoff.
It does not exclude arbitrary low receivers or bound \(a\) in the
remaining dominant-transfer cases.
