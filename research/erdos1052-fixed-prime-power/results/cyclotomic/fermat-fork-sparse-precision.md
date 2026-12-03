# Sparse dyadic expansions at charged Fermat forks

An ordinary prime dividing \(2^{2^t}+1\) is \(1\pmod{2^{t+2}}\).
Let a charged terminal of this kind have shift
\[
 r+1=2M\prod_{i=1}^k p_i,
 \qquad H=t+1,
\]
where \(M>1\) is odd and contains its positive charge. The product of the
selected children then satisfies \(M\prod_i p_i\equiv1\pmod{2^H}\).
The following bound measures how much nonunit behavior is needed among
the children. There is also a version that allows arbitrary branching
inside the visible parts of their descendant trees.

## An integer precision inequality

Let \(A=\sum_{i=0}^n c_i2^{e_i}\), with nonzero integer coefficients and
strictly increasing nonnegative exponents \(e_0=0<\cdots<e_n<H\).
Assume \(2^H\mid A\), and that every partial sum
\(S_i=\sum_{j=0}^ic_j2^{e_j}\) is nonzero. Then
\[
 H\le \log_2|c_0|+\sum_{i=1}^n\log_2(1+|c_i|).
\]
In fact \(S_{i-1}\) is divisible by \(2^{e_i}\) since every later term
and \(A\) is. Set \(u_i=S_i/2^{e_i}\). For \(i\ge1\), let
\(d=e_i-e_{i-1}\). We have \(|u_{i-1}|/2^d\ge1\) and
\[
 |u_i|\le |c_i|+\frac{|u_{i-1}|}{2^d}
       \le(1+|c_i|)\frac{|u_{i-1}|}{2^d}.
\]
These inequalities telescope. The last nonzero partial sum, normalized
at its last exponent, has magnitude at least \(2^{H-e_n}\), which gives
the stated bound. Terms with exponent at least \(H\) can always be
discarded before applying this inequality.

In applications there is an odd \(M>1\) such that every term is a
multiple of \(M\) except a fixed nonmultiple at exponent zero. Every
partial sum therefore stays nonzero. If there are \(K\) raw terms,
each equal to \(\pm M2^e\), plus the constant term \(-1\), the bound
simplifies to
\[
 H\le K\log_2(M+1).
\]
When \(n_i\) raw terms occur at exponent \(e_i>0\), their combined
coefficient has magnitude at most \(Mn_i\), and
\(1+Mn_i\le(1+M)^{n_i}\). At exponent zero the magnitude is at most
\(Mn_0+1\le (1+M)^{n_0}\) for \(n_0\ge1\). Zero coefficients only
reduce the bound. If \(n_0=0\), the constant magnitude contributes zero
logarithmic cost. More generally the same partial-sum proof works with
any constant not divisible by \(M\).

## Pure child descents

Suppose each selected child follows pure unary steps through the first
\(H\) dyadic bits. A pure step has the form \(p+1=2^b p'\), so following
the child path writes the binary digits of \(-p_i\pmod{2^H}\) as 1s at
the accumulated path valuations below \(H\). A finite pure path ending
at a Mersenne leaf can be extended formally for this purpose by
following the leaf with the value 1 and then using unit shifts from 1
to itself. This is the exact numerical recurrence and asserts nothing
about ordinary primality at the added positions.

If \(C_i\) is the number of consecutive runs of ones in this bit word,
then \(p_i\pmod{2^H}\) is a sum of at most \(2C_i\) signed powers of 2.
A run at positions \(a,a+1,\ldots,b-1\) contributes \(2^a-2^b\) to
\(p_i\). A term at \(b=H\) can be omitted. Expanding the child product
therefore gives
\[
 \boxed{\ t+1\le \log_2(M+1)\,2^k\prod_{i=1}^k C_i\ }. 
\]
For fixed \(k\) and \(M\), some child has \(\gg_{k,M}t^{1/k}\) distinct
runs. Each new run after the first needs a nonunit step within the
visible bit word. In particular a bounded collection of pure paths
with bounded numbers of nonunit steps cannot fill the charged fork
congruence, even if their unit runs have unbounded lengths. The same
argument applies to odd 2-adic child values whose product is a reduced
rational \(N/M\) with \(M>1\), using \(-N\) as the nonmultiple constant.

## Arbitrary visible descendant branching

Now select every ordinary child of the charged root and use its charge
power as \(M\). No bound on root arity or descendant leaf count is
needed. Starting at each ordinary child, assign cumulative dyadic depth
\(d=0\). A child's descendants have depth increased by the valuation
\(b\) of its own shift. Stop a branch when depth reaches \(H\). If the
shift valuation of a node at depth \(d<H\) is at least \(H-d\), then its
label is \(-1\pmod{2^{H-d}}\); use the constant polynomial \(-1\) and
ignore its descendants. Count by \(V\) the visible nodes that are not
neutral unary unit nodes, including actual leaves and stopping nodes
of this kind.

Represent the visible tree by integer polynomials evaluated at \(X=2\).
At a node that is not in a pure unit block, use
\(P=3^jX^b\prod P_i-1\), where \(j\) is its charge and \(P_i\) are its
child polynomials. An empty child product is 1. Compress a maximal pure
unit block of length \(L\) into \(1+X^L(P_{\rm end}-1)\), using the
exact iteration of \(p=2p'-1\). If a unit block reaches the horizon,
use the constant polynomial 1 at the start of the block. Each unit
block that actually costs a polynomial operation ends at its own
visible node counted by \(V\). The number of costed blocks is therefore
at most \(V\). Induction from the cut boundary verifies the required
congruences modulo \(2^{H-d}\) at every retained node.

Using the maximum of 1 and the coefficient \(\ell^1\) norm, a unit
block multiplies its endpoint bound by at most 3. Each other node
multiplies the product of its children's bounds by at most \(2\cdot3^j\).
If \(w\) bounds the total charge in the actual component including the
root, the coefficient mass of the root product times its charge minus
1 is therefore at most \(1+3^w6^V\). The integer precision inequality
finally yields
\[
 \boxed{\ t+1\le1+3^w6^V\ }.
\]
Thus a bounded charge budget forces an unbounded number of visible
nonunit or branching events at a charged Fermat terminal. More
precisely there are at least \(\log_6 t-w\log_6 3\) such vertices
within cumulative dyadic depth \(t+1\). Vertices deeper in the forest
and arities of the recorded forks are unrestricted. A large depth by
itself does not satisfy this bound if it consists of unit blocks that
reach the cutoff.

## Large pure shifts are necessary

When the \(k\) pure child prefixes through precision \(H\) have all
labels greater than 7, let \(L_i\) count their visible pure shifts of
valuation at least 5, or multiplier at least 32. Here visibility
counts shifts that separate consecutive ones in the \(H\)-bit mark
word. Every pure shift between high primes has odd dyadic valuation: its parent and child are neutral and hence both 1 modulo 3.
Split a path at its \(L_i\) large shifts. On the remaining segments only
valuations 1 and 3 occur. The [small-multiplier transitions](local-multiplier-terminal-geometry.md)
show that in each such segment there is at most one gap-3 step before
reaching the final mod-5 state, and at most five consecutive gap-3
steps in that state because each translates by \(-1\) modulo 7. A
segment therefore has at most six gap-3 steps. The number of visible
nonunit steps on the entire path is at most \(L_i+6(L_i+1)\), so
\(C_i\le7(L_i+1)\). Consequently
\[
 \boxed{\ t+1\le 14^k\log_2(M+1)\prod_{i=1}^k(L_i+1)\ }.
\]
For fixed \(k,M\), some pure child sees \(\gg_{k,M}t^{1/k}\) shifts
with actual multiplier at least 32 before its path consumes \(t+1\)
dyadic bits. This condition is stronger than the need for arbitrarily
many nonunit shifts alone.
