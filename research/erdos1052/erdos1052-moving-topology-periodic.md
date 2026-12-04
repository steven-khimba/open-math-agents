# A grouped height gap for periodic binary supplier forests

Consider the actual binary-simple forest of a unitary perfect number.
Let \(a=v_2(n)\), \(x=2^a\), \(D\) be its exact odd repeated
transfer and \(C\) its simple dyadic cost. Assume the transfer
dominates: \(C+\operatorname{clog}_2D=a+1\) and
\(C\le\operatorname{clog}_2D\). In particular
\[
 \log D>(a-1)\log 2/2,\qquad C\le a+1,\qquad D\le x+1.
\]
Use natural logarithms throughout.

Choose any subset of the simple seed roots and retain their supplier
components. Put \(I\) equal to the product of the other simple seed
primes, with \(I=1\) if there are none. Retain the exact direct
repeated seed portion \(J\). Choose any core subset \(R_0\) of the
primes of \(D\), and define
\[
 \tau=\sum_{r\mid D,\ r\notin R_0}v_r(D)\log r,\qquad
 T_0=1+\log I+\tau,\qquad
 W_0=1+|R_0|+\sum_{r\in R_0}\log\log r+\log\log(3a).
\]

A simple row has multiplier \(A_u\) defined by
\[
 u=A_u\prod_{v\text{ simple child}}v-1,
 \qquad A_u=2^{v_2(u+1)}
             \prod_{r\mid D}r^{v_r(u+1)}.
\]
In each selected component, one may replace a unary run with one
periodic block whenever its full multiplier word
\(A_1,\ldots,A_d\) repeats \(L\) times. Count one unit for each
uncompressed ordinary node, and \(d\) units for each periodic block.
Let \(K\) be this total for the selected components. A constant
multiplier run has cost one in this count. A length-one period can
also represent any single unary row.

There is an absolute effective constant \(c_*\) such that, with
\(G=\exp(c_* W_0)\), all sufficiently large dominant instances
satisfy
\[
             G^{\,2K+2}T_0>a\log 2/100. \tag{1}
\]
As a consequence, selected components must have
\(K\gg\log a/\log\log a\) if \(R_0\) has bounded cardinality,
its independently varying primes are at most a fixed power of
\(a\), and \(T_0\le a^\theta\) for any fixed \(\theta<1\).
There is no bound on the number of unselected components or tail
recipient primes in this consequence.

## Period arithmetic and the recorded heights

A period represents the outward affine map \(v\mapsto A v-B\),
where
\[
 A=A_1\cdots A_d,\qquad
 B=1+A_1+\cdots+A_1\cdots A_{d-1},\qquad
 b=\frac B{A-1}.
\]
Thus for its lower endpoint \(v\), the upper endpoint \(u\) of \(L\)
periods is \(u=A^L(v-b)+b\). All \(A_i\ge2\), and
\[
 0<b\le1,\qquad
 \frac B A=\sum_{k=1}^d(A_k\cdots A_d)^{-1}.
\]
Record the logarithm of the value at every compressed forest node
and the logarithm of each separate letter \(A_i\) in each period.
The lower endpoint of a run is its child node, so it is already
recorded. There are at most \(K\) node entries and \(K\) letter
entries, hence at most \(2K\) in total. Repeated numerical values
are recorded with their multiplicity. Also \(K\le C\le a+1\):
each compressed period of length \(d\) represents at least \(d\)
actual simple rows.

## A gap against cumulative height

Let \(H_{\rm cap}=a\log 2/100\) and \(F=G/2\), with \(c_*\)
large enough that \(F>1\). List the recorded heights strictly
below the cap in nondecreasing order and append the artificial
height \(H_{\rm cap}\). Start a running low-height budget at
\(T_0\). Stop at the first next entry \(H\) greater than \(F\)
times the current budget \(T\). If none exists, adding any actual
entry increases the budget by a factor at most \(1+F\), and the
artificial height satisfies
\[
 H_{\rm cap}\le F(1+F)^{2K}T_0\le G^{2K+1}T_0 .
\]
This is impossible under the negation of (1). Thus a gap is
found with \(H>FT\) and \(H\le H_{\rm cap}\). Call values with
logged height below \(H\) low and the others high. The sum of
the low recorded heights, together with \(T_0\), is exactly
the budget \(T\).

## The grouped multiplicative approximation

A low node and its whole actual supplier subtree are left
unexpanded, using its prime value exactly. All its descendants
are smaller. Approximate a high ordinary row by its multiplier
times its children's approximate contributions, incurring a
local logarithmic error at most \(e^{-H}\) when compared with
its exact children.

At a high periodic block, use \(A^L\) times an approximation to
its lower endpoint, with the following choices and local error
bounds.

1. For a high lower endpoint \(v\), use \(v\), and then
   approximate its subtree recursively. Since \(b\le1\), the
   local error is at most \(2/v\le2e^{-H}\).
2. For a low endpoint and all letters low, use the exact rational
   \(v-b\). The dropped positive summand \(b\) has relative size
   at most \(1/u\), so the logarithmic error is at most
   \(2/u\le2e^{-H}\). The logarithmic height of \(v-b\) is at most
   \(\log v+\sum_i\log A_i\), and its denominator divides \(A-1\).
3. For a low endpoint and some high letter, let \(j\) be the
   rightmost high letter. Put
   \[
     b_0=\sum_{k>j}(A_k\cdots A_d)^{-1}
   \]
   and use \(v-b_0\). The omitted terms of \(B/A\) have sum
   at most \(2/A_j\). The difference from replacing \(B/A\) by
   \(B/(A-1)\) is at most \(1/(A-1)\le2/A_j\).
   Therefore \(0\le b-b_0\le4/A_j\). Also \(b/A^L\le1/A_j\).
   Since \(v-b_0\) and \(u/A^L=v-b+b/A^L\) are both at least
   \(v-1\ge2\), the logarithmic error is at most \(3/A_j\le3e^{-H}\).
   The rational height and the logarithm of the denominator are
   charged only to the low endpoint and the low suffix letters:
   the denominator divides \(\prod_{k>j} A_k\), and the full
   logarithmic height is at most
   \(\log v+\sum_{k>j}\log A_k\).

Multiply the resulting selected root approximations by \(IJ\) to
obtain \(P\). The logarithmic errors add using exact-child
comparisons, since approximations multiply. With
\(H\le H_{\rm cap}<a\log2\), this gives
\[
 |\Lambda|:=|\log(P/x)|\le (3K+1)e^{-H}. \tag{2}
\]
The product \(P\) is \(2^z\) times the complete retained repeated
transfer times a product of the low prime values, the low
rational corrections and \(I\). Move the tail repeated factors
into that same product and call the resulting single positive
rational factor \(\beta\). Then
\[
       P=2^z\prod_{r\in R_0}r^{d_r'}\,\beta,\qquad h(\beta)\le T.
\]
Here \(h\) is logarithmic Weil height over \(\mathbb Q\).
A low endpoint is charged once as an exact prime or once as
part of a correction, and low letters are charged only for
their own block. The budgets for \(I\) and for the kept part of
the tail are \(\log I\) and at most \(\tau\). Subadditivity of
rational height proves the bound for this single grouped base.
The coefficients in \(\log(P/x)\), apart from the coefficient
one on \(\log\beta\), are \(O(a)\) by the full binary budget
\(2^C D\).

## The form cannot vanish, and cannot be that small

If \(P=x\), the odd repeated transfer in the retained rows and
in \(J\) divides the product of correction denominators. Their
total log size is at most the sum of charged low letter heights.
The repeated transfer of any omitted subtree is at most its
top prime by cancellation, since its ratio to the top is
\(\prod_u(1+1/u)/2^{v_2(u+1)}\le1\). Thus the output of the
unselected components contributes at most \(I\), and the other
omitted subtrees are paid for by their low top heights. Taken
together, this would give \(\log D\le T<H/F\le H_{\rm cap}\),
contradicting dominance.

For the nonzero form \(\Lambda\), apply
[Matveev's real logarithmic-forms bound](https://www.mathnet.ru/eng/im314)
to \(2\), the core receiver primes and the single \(\beta\).
Its estimate is
\[
 |\Lambda|\ge\exp(-M),\qquad
 M\le\exp(c_1 W_0)(1+h(\beta))
\]
for an absolute effective \(c_1\). Indeed the prefactor is
exponential in the number of bases, the product of their height
parameters contributes \(\prod_{r\in R_0}\log r\,(1+h(\beta))\),
and the coefficient bound contributes \(O(\log a)\). Trivial
bases can be removed, and the same weaker estimate for a single
rational logarithm is elementary. Choose \(c_*\) so that
\(F\ge 4\exp(c_1W_0)\). As \(T\ge1\) and \(H>FT\),
we obtain \(M<H/2\). Also \(K\le a+1\) and
\(H>F\), with \(F\) a sufficiently high power of \(\log(3a)\),
so \((3K+1)e^{-H}<e^{-H/2}\) for all sufficiently large \(a\).
This contradicts (2) and proves (1).

This argument constrains a chosen giant partition with
sublinear discarded logarithmic mass. It does not show that a
general binary seed has such a partition or bound its total
compressed complexity from above.
