# Overlap bounds for several rational-product pure paths

Consider \(h\ge2\) infinite paths of odd integers greater than one. Along each path the updates are \(q\mapsto2^u q-1\) with positive integer \(u\). If the product of their normalised limits is rational, the merged cumulative positions grow strictly more slowly than the \(h\)-step Fibonacci recurrence. For odd \(h\), or when the reduced denominator has an odd prime factor, there is a stronger explicit bound that subtracts a gap between merged positions.

## Truncation and the latest-step congruence

For path \(i\), let \(q_{i,0}\) be its initial value, \(s_i\) the current cumulative position and \(q_i\) the current value. The normalised limit \(x_i\) is positive and satisfies
\[
 0<q_i2^{-s_i}-x_i\le 2^{1-n_i},
\]
where \(n_i\) is the next position on path \(i\). This follows by summing the subtracted dyadic digits. In particular \(x_i\ge q_{i,0}-1>0\).

Suppose \(\prod_i x_i=J/E\) with coprime positive integers \(J,E\). At a merged state let \(T=\sum_i s_i\) and \(N=\min_i n_i\). The positive integer residual obeys
\[
 0<D=E\prod_i q_i-J2^T\le 2^{C+T-N},
 \qquad C=\left\lceil\log_2\!\left(2E\sum_i\prod_{j\ne i}q_{j,0}\right)\right\rceil.
 \tag{1}
\]
For the upper bound, telescope the difference between the two products and use \(q_i2^{-s_i}\le q_{i,0}\). Thus \(N\le T+C\).

After every path has advanced, let \(M\) be the smallest of their latest update costs. Each current \(q_i\) is \(-1\pmod{2^M}\), and \(T\ge M\), so
\[
 D\equiv(-1)^h E\pmod{2^M}.
 \tag{2}
\]
When \(h\) is odd, positivity excludes \(D=-E\). When \(E\) has an odd prime factor, \(D=E\) is also impossible, since that equality would imply \(E\mid J2^T\). In either case \(D\ge2^{M-1}\) whenever \(2^{M-1}>E\). For smaller \(M\), the original bound \(N\le T+C\) suffices after enlarging the constant. Thus
\[
 N\le T-M+O(1)
 \tag{3}
\]
in these cases. Constants in the overlap estimates may depend on the paths and the rational product.

## An explicit base for odd path count or a denominator with an odd factor

Merge all positive positions into \(z_1,z_2,\ldots\), retaining every tied entry in any fixed order of its labels. Set \(z_j=0\) for \(j\le0\) as placeholders for initial positions. At state \(k\), exactly the first \(k\) merged events have been processed, and \(N=z_{k+1}\). The latest positions on the paths have sum at most \(\sum_{j=0}^{h-1}z_{k-j}\).

If the last \(h\) labels are distinct, the latest costs are at least the corresponding gaps \(z_i-z_{i-1}\), for \(k-h+1\le i\le k\). Indeed, each previous position of that label is at most \(z_{i-1}\). If a label repeats in the last \(h\) events, at least one path's latest position comes from before that window. In this case \(T\) falls short of the top-\(h\) sum by at least \(z_{k-h+1}-z_{k-h}\). These statements also hold with ties, for which the relevant gap may be zero. Combining them with (3), or with \(N\le T+C\) in the repeated-label case, proves
\[
 z_{k+1}\le\sum_{j=0}^{h-1}z_{k-j}
       -\min_{k-h+1\le i\le k}(z_i-z_{i-1})+O(1).
 \tag{4}
\]
The right side replaces one entry \(z_i\) of the top-\(h\) sum by \(z_{i-1}\), taking the largest of the resulting expressions. Shift all positions by a sufficiently large constant to absorb the additive error, since each expression still has \(h\) terms. In an exponential induction with base \(\mu>1\), replacing the oldest entry gives the largest expression under the inductive bounds. Thus
\[
 z_k=O(\mu_h^k),\qquad
 \sum_{j=1}^{h-1}\mu_h^{-j}+\mu_h^{-(h+1)}=1.
 \tag{5}
\]
The positive root \(\mu_h>1\) is strictly less than the usual root \(\lambda_h>1\) of \(\sum_{j=1}^{h}\lambda_h^{-j}=1\). For two paths and a reduced denominator with an odd prime factor, (5) gives \(\mu_2^3=\mu_2^2+1\) and \(\mu_2\approx1.46557\), improving the [two-path Fibonacci comparison](erdos1052-two-path-overlap.md#merging-the-positions).

## A strict improvement for even path count and dyadic product

The original bound \(N\le T+C\) always gives \(a_{k+1}\le\sum_{j=0}^{h-1}a_{k-j}\) for \(a_k=z_k+C\). Set
\[
 d_k=\sum_{j=0}^{h-1}a_{k-j}-a_{k+1},\qquad
 \varepsilon=\frac{1}{8h^{h+1}}.
\]
Call step \(k\) near equality if \(d_k<\varepsilon a_k\). Since \(a_k\le h a_{k-1}\), near equality gives
\[
 z_{k+1}-z_k\ge a_{k-1}-d_k>a_k/(2h).
 \tag{6}
\]
In particular these events are distinct. If steps \(k-h\) and \(k\) are both near equality, the last \(h\) labels at state \(k\) must be distinct. Otherwise the deficit of \(T\) in the top-\(h\) sum is at least \(z_{k-h+1}-z_{k-h}>a_k/(2h^{h+1})\), using (6) and \(a_k\le h^h a_{k-h}\). The estimate \(N\le T+C\) makes this deficit a lower bound on \(d_k\), which contradicts near equality.

If steps \(k-h,\ldots,k\) are all near equality, each latest cost at state \(k\) is at least its global gap, and these gaps exceed \(a_k/(2h^{h+1})\). By (1), \(D_k\le2^{d_k}<2^{\varepsilon a_k}\). For large \(k\), (2) forces \(D_k=(-1)^h E\), since the congruent integers are separated by a larger scale than both \(D_k\) and \(E\). This directly excludes such a block for odd \(h\) or for \(E\) with an odd prime factor.

Suppose \(h\ge4\) is even and steps \(k-h,\ldots,k+2\) are all near equality. Then \(D_k=D_{k+1}=D_{k+2}=E\), and the last \(h\) labels at each of these three states are distinct. The next update at state \(k\) must replace the oldest label in its window, because every other label remains in the next window. Similarly the following update replaces the second oldest label from state \(k\). Let \(p,q\) be their respective values before those updates, let \(u,v\) be the costs, and let \(L\) be the product of the other \(h-2\) current values. With \(p'=2^u p-1\), the exact residual update between equal values of \(E\) gives
\[
 qL=2^u-1,\qquad p'L=2^v-1.
 \tag{7}
\]
The recent position gaps tend to infinity by (6). Every current value on a path of position \(s\) is between \(x_i2^s\) and \(q_{i,0}2^s\). Consequently for large \(k\) we have \(p<q<p'\), and \(q\) is smaller than every current node in the product \(L\). It follows from (7) that
\[
 \log_2 L\ge\frac{h-2}{h-1}\log_2(2^u-1)>u/2,
 \qquad u<v<2u.
\]
For the strict upper bound on \(v\), use \(p'L<2^u qL=2^u(2^u-1)<2^{2u}-1\). Yet \(L\) divides both Mersenne numbers in (7), so it divides \(2^{\gcd(u,v)}-1\). This forces \(\gcd(u,v)>u/2\), hence \(u\mid v\), a contradiction.

For \(h=2\) four consecutive near steps already give equal residuals \(E\) immediately before and after an update. Its untouched node would be \(2^u-1\), since the product of untouched values has only one factor. At sufficiently late states this node is noninitial. Its successor has its odd predecessor as a factor, so cannot be a pure power of two.

For a uniform rate, set \(B=h+3\) for even \(h\ge4\) and \(B=4\) for \(h=2\). The preceding contradictions show that each sufficiently late block of \(B\) steps contains a step with \(d_k\ge\varepsilon a_k\). Set
\[
 W_k=\sum_{i=0}^{h-1}\left(\sum_{j=1}^{h-i}\lambda_h^{-j}\right)a_{k-i}.
\]
The coefficients are positive, start at one and are at most one. They give \(W_{k+1}=\lambda_hW_k-d_k\) and \(W_k\le h a_k\). Thus a deficient step has factor at most \(\lambda_h-\varepsilon/h\), while every other step has factor at most \(\lambda_h\). It follows that
\[
 z_k=O(\rho_h^k),\qquad
 \rho_h=\lambda_h\left(1-\frac{\varepsilon}{h\lambda_h}\right)^{1/B}<\lambda_h.
\]
The more explicit bound (5) applies whenever its parity or denominator hypothesis holds. Both bounds concern rational-product paths and allow composite nodes. They do not prove irrationality of the combined abundance for prime paths.
