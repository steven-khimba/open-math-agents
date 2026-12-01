# Two exact root restrictions at the binary seed

Suppose two odd root primes satisfy
\[
  D_0PQ=2^a+1
\]
for a positive odd integer \(D_0\). The first restriction uses
\(D_0>1\) and allows unrelated upper paths. The second applies
to every fixed \(D_0\), including 1.

## A short pure suffix or many nonunit steps

Suppose each root is reached from an odd prime head through
a pure unary upper suffix, with no branches or odd return
on those steps. Write
\[
  P=2^{T_1}x-V_1,\qquad Q=2^{T_2}y-V_2,
\]
where \(T_i\) is total dyadic cost and \(r_i\) is the
number of steps of cost greater than one on suffix \(i\).
The words on the two suffixes may differ. Put
\(T=\min(a,T_1,T_2)\). If \(D_0>1\), then
\[
  T\le \bigl\lceil\log_2(4D_0+1)\bigr\rceil
               \bigl(2^{2(r_1+r_2)+1}-1\bigr).
  \tag{1}
\]
In fact the two displayed affine forms have \(0\le V_i<2^{T_i}\).
The heads are at least 3, so the seed identity implies
\(a\ge T_1,T_2\). Thus (1) bounds the shorter suffix.

For each suffix, order the costs \(b_j\) towards the root and let
\(t_j=\sum_{k>j}b_k\). Shifting each vertex by 1 through its
affine recurrence gives
\[
 V_i\equiv -1+
   \sum_{j:\,b_j>1}\left(2^{t_j+1}-2^{t_j+b_j}\right)
   \pmod{2^{T_i}}.
\]
The exponents of the positive terms are distinct within
each arm, as are the exponents of the negative terms.
After grouping, every surviving coefficient has magnitude
one. Let \(0<u_1<\cdots<u_\ell<T\) be the union of
the surviving exponents below \(T\) on the two arms. Then
\(\ell\le2(r_1+r_2)\). Set \(u_0=0\) and \(u_{\ell+1}=T\),
taking \(T=0\) separately.

The seed equation gives \(D_0V_1V_2\equiv1\bmod2^T\).
For \(0\le j\le\ell\), truncate both signed expansions
through exponent \(u_j\), keeping the constant \(-1\)
on each arm. Call the resulting odd integers \(V'_{1,j}\)
and \(V'_{2,j}\). Then \(D_0V'_{1,j}V'_{2,j}-1\) is
divisible by \(2^{u_{j+1}}\). This integer is nonzero
because \(D_0>1\), and \(|V'_{i,j}|<2^{u_j+1}\).
The absolute value of the integer is therefore at most
\((4D_0+1)2^{2u_j}\). It follows that
\[
 u_{j+1}\le 2u_j+\bigl\lceil\log_2(4D_0+1)\bigr\rceil.
\]
Iteration proves (1).

In particular, at fixed \(D_0>1\), a sequence with both
pure suffix costs tending to infinity must have an unbounded
number of nonunit steps across the two suffixes. When
\(r_1=r_2=0\), the congruence gives the sharper
bound \(T\le v_2(D_0-1)\) directly. If \(D_0\) is supported on
a fixed finite set of primes, lifting at each direct seed prime
gives \(D_0\ll a\): the product of those primes' parts of \(a\)
divides \(a\) itself. Then \(T\ge a^\delta\) for any fixed
\(\delta>0\) requires
\(r_1+r_2\ge(\delta/2)\log_2 a-O(\log\log a)\).
The nonzero-integer step uses \(D_0>1\).

## A common prefix with bounded unequal suffixes

Fix two distinct odd prime anchors \(p_0,q_0\) and \(D_0\).
Suppose the paths first use a common multiplier word of
product \(J2^S\), where \(J\) ranges over a fixed finite
set of positive odd integers. Write \(p,q\) for the vertices
at the end of the common word. After that word the two
paths use suffix maps
\[
  P=Ap-C,\qquad Q=Bq-E,\qquad
  0\le C<A,\quad 0\le E<B
\]
from a fixed finite set. Such a finite set arises, for
example, from bounded suffix dyadic costs and bounded
suffix odd multipliers. The common word can include odd
returns. Its odd multiplier product \(J\) has only
finitely many possibilities at fixed total binary transfer.

There are only finitely many such pairs of root primes
satisfying the seed identity. Indeed,
\[
 q-p=J(q_0-p_0)2^S,\qquad AQ-BP=d\,2^S+f,
\]
where \(d=ABJ(q_0-p_0)\) and \(f=BC-AE\).
The root sizes are bounded above and below by fixed
positive multiples of \(2^S\). To see this, composition
of the common word has the form \(z\mapsto J2^S z-F\)
with \(0\le F<J2^S\), and both anchors are at least 3.
The remaining affine maps have fixed bounded coefficients.
The seed identity thus bounds \(a-2S\). Pass to any of its
finitely many values \(c\), and any fixed tuple of all
the other bounded coefficients.

Put \(X=2^S\). Then
\[
  \bigl(D_0(AQ+BP)\bigr)^2
    =(D_0dX+D_0f)^2+4AB D_0(2^c X^2+1).
\]
After multiplying by the square of a fixed power of 2
if necessary, this is \(Y^2=KX^2+LX+M\) with integer
coefficients and \(K>0\). Its completed-square constant
\(4KM-L^2\) is strictly positive. In fact before clearing
denominators the quadratic is the square of an affine
linear expression plus \(F_1X^2+F_2\) with \(F_1,F_2>0\),
so \(KM-(L/2)^2\) is a sum of nonnegative terms including
\(F_1F_2\).

Let \(U=2KX+L\) and \(V=2Y\). The identity
\[
  U^2-KV^2=L^2-4KM\ne0
\]
has a fixed right-hand side. If \(K\) is a square, factoring
over the integers bounds \(U\) and hence \(X\). Otherwise
\(\xi_\pm=U\pm\sqrt K V\) are nonzero algebraic integers
of fixed product. Both are units outside the prime ideals
dividing that product. Their sum is
\(\xi_++\xi_-=4KX+2L\).

If \(L=0\), divide by \(4KX\) and apply the
[Evertse–Schlickewei–Schmidt unit theorem](https://annals.math.princeton.edu/2002/155-3/p04).
The group of units can include the primes above 2 and
the prime ideals dividing \(4K\). There are finitely many
normalised pairs, and their fixed unnormalised product
then bounds \(X\).
If \(L\ne0\), use the same theorem on
\[
  \frac{\xi_+}{2L}+\frac{\xi_-}{2L}-\frac{4KX}{2L}=1,
\]
adding the primes over \(2L\) to the fixed set. A zero
proper subsum in this equation is a vanishing pair.
If the two \(\xi\) terms cancel then \(U=0\), fixing \(X\).
If either cancels with the \(X\) term, the other \(\xi\)
is fixed at \(2L\) and their fixed product again fixes
\(X\). This handles the degenerate cases and proves
finiteness. Unlike the low-cost suffix estimate, this
argument allows \(D_0=1\).
