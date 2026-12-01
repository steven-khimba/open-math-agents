# Overlap of cumulative positions for two rational-product tails

Consider two infinite chains of odd integers greater than one,
with steps \(q_{n+1}=2^{u_n}q_n-1\) and \(r_{m+1}=2^{v_m}r_m-1\),
where all step exponents are positive integers. Write \(s_n\) and
\(t_m\) for their cumulative positions, with \(s_0=t_0=0\), and let
\[
 x=\lim_n q_n/2^{s_n},\qquad y=\lim_m r_m/2^{t_m}.
\]
The abundance of a chain telescopes to \((q_0+1)/x\) or
\((r_0+1)/y\), so rationality of the combined abundance is
equivalent to rationality of \(xy\). Assume \(xy=J/E\) with
coprime positive integers \(J,E\).

## Merging the positions

At indices \(n,m\), let \(T=s_n+t_m\) and \(N\) be the smaller
of the next positions on the two chains. Each individual error is
strictly positive and at most twice two to the negative next
position. For example,
\[
 0<q_n/2^{s_n}-x=\sum_{a>n}2^{-s_a}\le 2^{1-s_{n+1}}.
\]
The truncations are at most \(q_0,r_0\). Telescoping their product
therefore shows that the positive integer residual satisfies
\[
 0<D=E q_n r_m-J2^T\le 2E(q_0+r_0)2^{T-N}.
 \tag{1}
\]
Put \(C_0=\lceil\log_2(2E(q_0+r_0))\rceil\), so \(N\le T+C_0\).

Merge the positive cumulative positions into a nondecreasing list
\(z_1,z_2,\ldots\), keeping both entries of any tie, with either order
of the two labels in a tie. Give the initial state two placeholder
positions \(z_{-1}=z_0=0\). After event \(k\), the latest position on
its chain is \(z_k\), and the latest on the other chain is at most
\(z_{k-1}\). The next position \(N\) is \(z_{k+1}\), even if both
chains have an event at \(z_k\) and only the first has been processed.
It follows that
\[
 z_{k+1}\le z_k+z_{k-1}+C_0.
 \tag{2}
\]
In particular \(z_k=O(\varphi^k)\), where
\(\varphi=(1+\sqrt5)/2\). While one chain alone advances and the
other's latest position stays at \(b\), the advance in each step
is at most \(b+C_0\).

## A strict improvement on Fibonacci growth

Write \(a_k=z_k+C_0\) and \(d_k=a_k+a_{k-1}-a_{k+1}\). Then
\(d_k\ge0\), \(a_k\) is nondecreasing, and \(a_k\le2a_{k-1}\).
Call a step \(k\) near equality if \(d_k<\varepsilon a_k\), with
\(\varepsilon=1/128\). At such a step,
\[
 z_{k+1}-z_k=a_{k-1}-d_k>a_k/4.
 \tag{3}
\]
In particular no tie occurs between these two events.

If events \(k-1,k\) have the same chain label, then after event
\(k\) the other chain's latest position is at most \(z_{k-2}\).
The proof of (2) now gives \(d_k\ge z_{k-1}-z_{k-2}\). If step
\(k-2\) is near equality, (3) gives
\(d_k>a_{k-2}/4\ge a_k/16\). Thus if steps \(k-2,k\) are both
near equality, events \(k-1,k\) alternate. In particular four
successive near steps \(j-3,\ldots,j\) make the last three
updates \(j-2,j-1,j\) alternate, with the positions in those
updates distinct by (3).

Let \(D_i\) denote the residual after event \(i\). An update
of cost \(u\) replaces the residual by \(D_{\rm new}=2^uD-E r\)
when the untouched argument is \(r\). For three alternating updates
with costs \(u,v,w\), eliminate the untouched argument in the
first and third updates. If the four residuals just before,
between and after them are \(D_0^*,D_1^*,D_2^*,D_3^*\), this gives
\[
 2^wD_2^*+2^vD_1^*=2^{u+v}D_0^*+D_3^*-E,
 \qquad 2^{\min(v,w)}\mid D_3^*-E.
 \tag{4}
\]
Indeed, writing \(r\) for the argument untouched in the first
update, its value at the third is \(2^v r-1\).

Under the four near steps \(j-3,\ldots,j\), the costs of the
last two updates are at least the two global gaps
\(z_{j-1}-z_{j-2}\), \(z_j-z_{j-1}\), respectively. By (3),
both are greater than \(a_j/16\). After event \(j\) the latest
positions are exactly \(z_j,z_{j-1}\), so (1) gives
\(D_j\le 2^{d_j}<2^{\varepsilon a_j}\). For sufficiently large
\(a_j\), the fixed integer \(E\) and this bound imply
\(|D_j-E|<2^{a_j/16}\). Applying (4) gives \(D_j=E\).

Seven consecutive near steps \(k,\ldots,k+6\) far enough out
would therefore give \(D_j=E\) for \(j=k+3,\ldots,k+6\).
The three updates between these four states alternate. An
update of cost \(u\) between equal residuals \(E\) has untouched
argument \(2^u-1\). Thus the first and third updates would
have untouched arguments of that form at consecutive nodes
of the same chain. This is impossible for integers greater
than one, since \(2^b-1=2^v(2^a-1)-1\) requires the odd factor
\(2^a-1\) to be one. If \(E\) has an odd prime factor, already
\(D_j=E\) is impossible by \(E\mid J2^T\). In that case four
consecutive near steps are excluded sufficiently far out.

Finally set \(W_k=a_k+a_{k-1}/\varphi\). Then
\(W_{k+1}=\varphi W_k-d_k\). Every step grows \(W_k\) by a
factor at most \(\varphi\), and when \(d_k\ge\varepsilon a_k\)
the factor is at most \(\varphi-\varepsilon/\varphi\) because
\(a_k\ge W_k/\varphi\). Each block of seven sufficiently
late steps contains such a step, proving
\[
 z_k=O(\rho^k),\qquad
 \rho=\varphi(1-\varepsilon/\varphi^2)^{1/7}<\varphi.
\]
The implicit constant may depend on the chains and the product.
If \(E\) has an odd prime factor, the exponent \(1/7\) in the
formula for \(\rho\) can be replaced by \(1/4\). Thus the merged
positions through a large cutoff \(X\), counted with multiplicity,
number at least \(\log X/\log\rho-O(1)\). This restriction does
not require primality and does not exclude rational products.

## Composite chains that pass any fixed small-prime test

Fix a cutoff \(H\ge3\). Choose an odd prime \(u\) larger than
\(\operatorname{ord}_p(2)\) for all odd primes \(p\le H\), and take
\(b=2^u\). Then \(b-1\) is coprime to every such prime. By the
Chinese remainder theorem, choose two distinct large integers
\(C_1,C_2\), each of 2-adic valuation one, each divisible by every
odd prime through \(H\), and each \(-1\pmod{b-1}\). Define
\[
 q_{i,n}=\frac{C_i^u b^n+1}{b-1}\qquad(i=1,2;\ n\ge0).
\]
These are odd integers and \(q_{i,n+1}=bq_{i,n}-1\). At odd
primes \(p\le H\) they have the fixed residue \((b-1)^{-1}\),
which is neither zero nor minus one, so both a node and its
successor avoid those prime divisors.

Each numerator is \((C_i2^n)^u+1\). As \(u\) is odd, this
is a product of \(C_i2^n+1\) and its alternating quotient of
degree \(u-1\). Both factors exceed \(b-1\) for large \(C_i\),
so division by \(b-1\) leaves a composite integer. The two
chains are disjoint, since equality of two nodes would give
\(C_1/C_2=2^{m-n}\), incompatible with distinct \(C_i\) of equal
2-adic valuation. Their limits are \(C_i^u/(b-1)\), so their
abundance product is rational. The individual limits are
rational as well. This construction shows the limitation of
using any one finite collection of small-prime exclusion tests
without further properties of prime nodes.
