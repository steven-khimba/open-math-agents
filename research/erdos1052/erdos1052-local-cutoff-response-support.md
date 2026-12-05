# Local high-prime support from low-cutoff responses

Use the grouped repeated-donor graph of a candidate unitary perfect number. Let the binary exponent be $a$, total binary transfer $D$, residual dyadic cost $b$, and $g=\log(D/(2^b-D))>0$. The entire residual has abundance $1+e^{-g}$. Write $e_q,c_q,A_q$ for a repeated origin's full exponent, group dyadic cost and group abundance. Let $V_{qr}$ denote total valuation sent by group $q$ to repeated base $r$, including possible self-return, and put $d_q=e_q-V_{qq}>0$. The exact group relation after cancelling self-returns is

$$
d_q\log q-\sum_{r\ne q}V_{qr}\log r=c_q\log 2-\log A_q>0.
$$

Choose an anchor repeated base $p$ and a cutoff $Y\ge p$. Let $L=L_p(Y)$ be all bases reachable from $p$ along supply paths using only bases at most $Y$, including $p$. Let $B=B_p(Y)$ be the set of actual destinations outside $L$ receiving some payment from $L$. Every $r\in B$ satisfies $r>Y$. No cap, closure, or smallness assumption is made on the donors or exponents outside $L$.

## Exact partial elimination and response denominator

Set $M_L=(\operatorname{diag}(e)-V)_{L,L}$ and, for $r\in B$, let $v_r$ be the column $(V_{qr})_{q\in L}$. The exact restricted equation is

$$
 M_L(\log q)_{q\in L}=\mathbf c\log2+\sum_{r\in B}v_r\log r-\boldsymbol\ell,
 \qquad \ell_q=\log A_q.
$$

The inverse of $M_L$ exists and is entrywise nonnegative. For example scale its rows and columns using $d_q\log q$ and $\log q$. This produces $I-P_L$ where

$$
 (P_L)_{qr}=\frac{V_{qr}\log r}{d_q\log q}\quad(q\ne r),\qquad (P_L)_{qq}=0.
$$

The group cut makes every row sum strictly below one, giving the inverse by a geometric series. The $p$-entry of its inverse response to $v_r$ is positive for every $r\in B$, since a supplier of $r$ in $L$ has a directed path from $p$ inside $L$.

Write

$$
 z=(M_L^{-1}\mathbf c)_p,
 \qquad z_r=(M_L^{-1}v_r)_p,
 \qquad \xi=(M_L^{-1}\boldsymbol\ell)_p.
$$

Let $J$ be the least common multiple of the reduced denominators of the actual response numbers $z$ and all $z_r$. Put $B_0=Jz$ and $B_r=Jz_r$, nonnegative integers with $B_r\ge1$ for every $r\in B$. Then partial Schur elimination leaves the positive form

$$
 0<\Lambda=B_0\log2+\sum_{r\in B}B_r\log r-J\log p=J\xi
 \le e^{-g}B_0.                                                \tag{1}
$$

Indeed every $\ell_q\le e^{-g}$ and every $c_q\ge1$. Also $\ell_q\le c_q/3$ by the physical lower bound $x\ge3$ on odd row values, since group row count is at most $c_q$. Thus $\xi\le z/3$, and (1) shows

$$
 B_0+\sum_{r\in B}B_r\log r\ll J\log p.                    \tag{2}
$$

In particular the coefficient bound needs no exponent over the high region. The smallest possible $J$ is the denominator of the anchor row response restricted to the columns $\mathbf c$ and $v_r$. A common denominator of the entire inverse can be much larger.

A computable upper bound uses partial primitive scales. For every $q\in L\setminus\{p\}$ take

$$
 d_q^*=\gcd(d_q,(V_{rq})_{r\in L\setminus\{q\}}).
$$

At $p$ one may instead retain the global primitive scale $d_p^*=\gcd(u_p,(V_{rp})_{r\ne p})$, where $u_p$ and the supplies are taken in an enclosing downstream-closed collection. In particular if an indirect binary receipt at $p$ is present, this keeps $d_p^*\le u_p\ll a$, even if the entire high-to-low input into $p$ is huge. Any dividing column scale is valid, including 1. Set $M'_L=M_L\operatorname{diag}((d_q^*)^{-1})$. Then

$$
 J\mid d_p^*\det M'_L,\qquad
 \det M'_L\le\prod_{q\in L}d_q/d_q^*.
$$

The last inequality follows by factoring the matrix into its primitive diagonal and a substochastic transfer matrix, as in the transfer determinant argument. The same normalised fractions can use the closed-walk discounts from `erdos1052-primitive-transfer-forest.md`. For a sharper path bound, on the condensation of $L$ let $\delta_C$ be the determinant of the diagonal primitive block of component $C$. Block back substitution gives

$$
 J\mid d_p^*\operatorname{lcm}_{\mathcal P}
                \prod_{C\in\mathcal P}\delta_C,
$$

where the paths start in the component of $p$ and include the one-component path. This holds for each response column separately and hence for their lcm. If the low condensation depth is $d$ and each $\delta_C$ divides a fixed integer $Q_0$, the bound simplifies to $J\mid d_p^* Q_0^d$, regardless of the total low rank. For example if each $\delta_C\le X$, take $Q_0=\operatorname{lcm}(1,\ldots,\lfloor X\rfloor)$, with $\log Q_0=O(X)$.

## Pointwise boundary rank

The degree-one version of [Matveev's estimate](https://annals.math.princeton.edu/wp-content/uploads/annals-v163-n3-p05.pdf#page=21), applied to (1) with (2), gives for $s=|B|$

$$
 g\ll 30^{s+5}(s+2)^5(1+\log p)
       \log(3+J\log p)\prod_{r\in B}(1+\log r).               \tag{3}
$$

The linear form is strictly nonzero even when $B$ is empty. If it is larger than one, (2) already gives $g\ll\log(3+J\log p)$; otherwise one can use the multiplicative form $e^\Lambda-1$, comparable to $\Lambda$. The elementary integer gap gives the additional bound

$$
 g\le J\log p+O(\log(3+J\log p)),                             \tag{4}
$$

since $e^\Lambda=2^{B_0}\prod r^{B_r}/p^J>1$ has integer numerator. In the empty-boundary case one may also use the sharper two-logarithm version, as for the ordinary closed downstream determinant.

Suppose $g\ge\gamma a$, $p\le(\log(a+3))^{O(1)}$, $\log J\le a^\eta$ with fixed $0<\eta<1$, and the actual boundary primes are at most $a^\theta$ for fixed $\theta>0$. Then taking logs in (3) gives

$$
 |B_p(Y)|\ge(1-\eta-o(1))\frac{\log a}{\log\log a}.           \tag{5}
$$

For $s$ already much larger than this the assertion is automatic. Otherwise the dimension term $s\log30+O(\log(s+2))$ is lower order, while every prime factor of the height product contributes at most $\log\log a+O(1)$. This lower bound concerns distinct high receivers supplied by the actual low reachable group set. The cap $P$ on the largest downstream base is not used to count potentially present primes through $\pi(P)$. If there is no polynomial cap on the actual boundary, (3) still gives a necessary weighted sum of its prime log heights. A large response denominator or a very tall true boundary prime remains a separate escape.

This also gives a low packet-budget dichotomy. For example, the known estimates on physical packet bands upper bound $\log J$ by an exterior-site term $O(\log a)$ plus the sum of those packet costs at low reachable origins only, via $\log J\le\log d_p^*+\sum_{q\in L}\log e_q$. A small total low cost then forces many distinct high recipients (5), not merely primes available above the cutoff.

## Integrating over cutoffs without counting one recipient twice at a scale

For any reachable destination $r\ne p$, define $\beta(r)$ as the minimum over directed paths from $p$ to a supplier of $r$, of the largest prime on that path. The endpoint $r$ itself is not part of this maximum unless it was visited earlier. Thus $r\in B_p(Y)$ exactly when $\beta(r)\le Y<r$, and only bases with $\beta(r)<r$ contribute. These are intrinsic cut-crossing intervals attached to actual targets. For any nonnegative target weights $w(r)$ and $p\le Y_0<Y_1$, integrating gives the exact identity

$$
 \int_{\log\log Y_0}^{\log\log Y_1}
     \sum_{r\in B_p(Y)}w(r)\,d\log\log Y
 =\sum_r w(r)
   \left[\log\frac{\log\min(r,Y_1)}{\log\max(\beta(r),Y_0)}\right]_+ .
$$

If the response bound of (5) holds uniformly from polylogarithmic $Y_0\ge p$ to a fixed power $Y_1=a^\kappa$, and every crossing target obeys $r\le\beta(r)^\lambda$ with fixed $\lambda>1$, every contribution with $w(r)=1$ is at most $\log\lambda$. The length of the integration range is $(1-o(1))\log\log a$. Hence there are $\Omega_{\eta,\lambda}(\log a)$ distinct crossing targets. If the no-large-jump condition fails, the identity instead charges the actual long jumps by their log-log widths. It is not valid to sum (5) over successive cutoffs without accounting for those overlapping intervals.

## Probability meaning and a thin-boundary alternative

The normalised response $z_r\log r/\log p$ is exactly the probability of first leaving $L$ at receiver $r$ in the forward substochastic Markov chain starting at $p$. In fact the transition from $q$ to any distinct recipient $r$ is $V_{qr}\log r/(d_q\log q)$, with the missing mass killed by the dyadic dissipation. Summing over the possible number of low transitions gives this probability from $(I-P_L)^{-1}$ and the outward column. Fix a subset $B'$ of retained boundary arguments and let $\tau$ be the total probability of exit through its complement. The form obtained by removing the other terms is still nonzero: its negative coefficient is supported only at the odd prime $p$, absent from the positive arguments. It satisfies

$$
 |\Lambda_{B'}|\le C J\log p\,(e^{-g}+\tau).
$$

If $U(B')$ denotes the right-hand Matveev exponent using just those retained arguments and the common denominator coefficient bound from (2), then

$$
 e^{-g}+\tau\gg \frac{\exp(-U(B'))}{J\log p}.
$$

Thus sparse boundary support cannot simply be substituted on the evidence of small *relative* traffic to the omitted targets. A genuinely exponentially thin omitted exit mass is required to preserve a near-ceiling contradiction. This test tracks the transfer mass after low excursions, rather than only the size of the first payment leaving the anchor.

## Disjoint graph-distance frontiers

The partial-response argument used reachability inside the chosen retained set, and did not otherwise require a numerical prime cutoff. Take instead $L_j$ to consist of vertices at directed distance at most $j$ from $p$ in the actual supply graph. Every actual outgoing destination of $L_j$ outside it is at distance exactly $j+1$, and every vertex at distance $j+1$ occurs in this boundary by a shortest path. These boundaries are therefore disjoint for distinct $j$. For any $m$ such balls on which the response-denominator and boundary-height assumptions of (5) hold, the reachable support contains at least

$$
 m(1-\eta-o(1))\frac{\log a}{\log\log a}
$$

distinct primes, with no bound on size jumps. Equivalently a growing graph-distance radius under controlled response denominators forces genuine width on every layer, and a narrow layer forces a large response denominator or an exceptional height. This is complementary to prime cutoffs, where the boundaries need not be disjoint but the integral identity tracks their possible overlap.
