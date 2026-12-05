# Markov excision and actual exponent maxima near the dyadic ceiling

Let $S$ be a nonempty downstream-closed collection of repeated origins, including all their physical simple descendants up to the next repeated row. It can in particular be a terminal strongly connected component. Write $V_{ij}$ for the valuation sent by group $i$ to $j$, $u_j$ for the exterior valuation into $j$, and $e_j$ for the full exponent at $j$. Cancel self-returns and put

$$
d_j=e_j-V_{jj},\quad B_j=d_j\log j,\quad U_j=u_j\log j,
\quad g_j=\gcd(u_j,(V_{ij})_{i\ne j}),\quad t_j=d_j/g_j.
$$

Here donor letters such as $j$ stand for the corresponding prime bases. Let $J_{\rm ext}=\sum U_j>0$. The exact downstream cut gives $J_{\rm ext}\le\log D$, where $D$ is the total binary transfer to the repeated residual. If $w_{ij}=V_{ij}\log j$ for $i\ne j$, the exact group relations give

$$
 B_j=U_j+\sum_{i\ne j}w_{ij},\qquad
 B_i-\sum_{j\ne i}w_{ij}=c_i\log2-\log A_i>0.
$$

Consequently $P_{ij}=w_{ij}/B_i$ off the diagonal, with zero diagonal, is a strictly substochastic forward transition matrix. Its missing row mass is absorption by dyadic dissipation. Write $M'=M\operatorname{diag}(g_j^{-1})$ for the primitive valuation matrix, and $\Delta'=\det M'$. As in the transfer determinant argument, $\Delta'=(\prod_j t_j)\det(I-P)$.

## Exact excision of any one donor

Fix any $q\in S$ and put $L=S\setminus\{q\}$. A visit to $q$ from $q$ itself counts at time zero. Define

- $H_q=\sum_j U_j\Pr_j(\text{hit }q\text{ before absorption})$, the mass of exterior trajectories that ever hit $q$;
- $r_q=\Pr_q(\text{return to }q\text{ at positive time before absorption})$.

The full valuation balance is $B^T=U^T(I-P)^{-1}$. Expected visits to $q$ from any start factor into the probability of hitting $q$ times the expected visits starting there. By the Markov property the latter is $1/(1-r_q)$. Hence

$$
 B_q=H_q/(1-r_q),\qquad 0<H_q\le J_{\rm ext}.
$$

On the other hand $r_q=P_{q,L}(I-P_{L,L})^{-1}P_{L,q}$, so the scalar Schur complement gives $\det(I-P)=\det(I-P_{L,L})(1-r_q)$. Combining these two exact identities yields

$$
 \boxed{\quad
 \Delta'=\det M'_{L,L}\;\frac{H_q}{g_q\log q}.
 \quad}                                                       \tag{1}
$$

The principal minor keeps the original primitive column scales; it is not newly scaled after deletion. The formula also holds when $|S|=1$, with empty minor determinant one. It shows that the full factor $t_q$ at any specified vertex cancels against its effective return probability. In particular a very large actual cross-supplied height $B_q$ forces $r_q\ge1-J_{\rm ext}/B_q$, rather than just a large amount of incoming arithmetic weight.

In the exponential near-ceiling regime $g=\log(D/(2^b-D))\ge\gamma a$, suppose $S$ contains the polylogarithmic indirect binary receiver $p_0$ used in the two-logarithm determinant estimate. Its primitive scale $g_{p_0}$ is at most its positive exterior valuation, hence $O(a)$. The exact reduced denominator there satisfies $h_{p_0}\le g_{p_0}\Delta'$. Since $g\ll\log p_0(1+\log h_{p_0})$, (1) gives **for every $q\in S$**, including $p_0$ and the largest $t_q$,

$$
 \log\det M'_{S\setminus\{q\},S\setminus\{q\}}
 \gg_\gamma \frac{a}{\log\log(a+3)}-O(\log a).
$$

The factor $J_{\rm ext}/(g_q\log q)$ is at most $O(a)$, so there is no moving-prime boundary logarithm in this estimate. In particular the sum of $\log t_j$ over every remaining principal set, after removing any single donor, obeys the same lower bound. If $|S|\le a^\theta$, $\theta<1$, the **second largest** primitive exponent must have logarithm $\gg a^{1-\theta}/\log\log(a+3)$. This uses the actual maxima, not a population bound through all primes up to the cap.

## Simultaneous Schur compression and its limitation

For a nonempty set $R\subseteq S$ of removed vertices put $L=S\setminus R$. Define the effective transition on $R$ by

$$
 P^*=P_{R,R}+P_{R,L}(I-P_{L,L})^{-1}P_{L,R}.
$$

This records the next visit to $R$ before absorption, including returns to the same vertex through $L$. The effective exterior vector is $U_R^T+U_L^T(I-P_{L,L})^{-1}P_{L,R}$, whose total is at most $J_{\rm ext}$, by the first-entry interpretation. Both the exact visit balance and determinant factorisation pass to this embedded chain. In particular, if $\widehat P$ is obtained from $P^*$ by erasing its diagonal and dividing each row $q$ by $1-P^*_{qq}$, then

$$
 \Delta'=\det M'_{L,L}\;\det(I-\widehat P)
          \prod_{q\in R}\frac{B_q(1-P^*_{qq})}{g_q\log q}.     \tag{2}
$$

All divisors are positive, since every state is eventually absorbed. The factor $B_q(1-P^*_{qq})$ measures how much traffic remains after erasing excursions that leave and come back to this same removed vertex without visiting any other removed vertex. This can cancel several high exponents when those returns dominate separately. It does not cancel circulation between different high vertices, which is exactly retained in $\widehat P$.

No bound depending only on the ordinary exterior mass can uniformly cancel two arbitrary maximal vertices in a general weighted ledger. For example take a two-vertex ledger with weights $w_{12}=w_{21}=m$ and exterior weights $U_1=U_2=1$. The row visit masses are $B_1=B_2=m+1$ and both dissipations equal 1. Its unscaled visit-unit matrix is

$$
 \begin{pmatrix}m+1&-m\\-m&m+1\end{pmatrix},
$$

with determinant $2m+1$. Deleting a single vertex leaves the minor $m+1$, consistent with (1); deleting both leaves no capacity to account for the surviving factor $2m+1$. This exact countermodel demonstrates the limitation of the Markov/cut argument alone. It uses abstract weights, and does not claim that its two group abundances arise from a unitary perfect number. The two-prime abstract ledger at the end of `erdos1052-physical-packet-forest-budget.md` additionally satisfies the exact grouped abundance cut equations with a global gap tending to zero, still without realising physical rows.

## Actual order statistics from small proper boundaries

A separate use of the positive cutoff response handles more than one maximum, with a price that depends on the number of removed arguments. Suppose $S$ is downstream closed and all of its repeated bases are at most $a^\theta$ for fixed $0<\theta<1$, with $g\ge\gamma a$. Sort the actual $d_j$ in decreasing order, denoting the $(k+1)$-st value by $d_{(k+1)}$. Let $R$ contain the first $k$ donors and choose any $p\in S\setminus R$. Let $L$ be its reachable set in the induced graph on $S\setminus R$. The actual outgoing boundary of $L$ is contained in $R$. Apply the partial response form from `erdos1052-local-cutoff-response-support.md`, here taking no primitive column division so that its response denominator $J$ is at most $\det M_L\le\prod_{j\in L}d_j$. The boundary arguments are at most $k$ polynomially bounded primes. The explicit degree-one form of [Matveev](https://annals.math.princeton.edu/wp-content/uploads/annals-v163-n3-p05.pdf#page=21) in that estimate gives

$$
 \log g \le k(\log\log a+O_\theta(1))
             +\log\log(3+J\log p)+O(\log(k+3)+\log\log a).
$$

For fixed $\kappa<1$ and $k\le\kappa\log a/\log\log a$, this implies

$$
 \sum_{j\in L}\log d_j\ge\log J\ge a^{1-\kappa-o(1)}.
$$

The anchor can be any remaining prime, so removing the original small indirect binary anchor does not invalidate this demand. There is a remaining vertex for these $k$ for all large $a$: the ordinary exterior cut of downstream-closed $S$ has $O=1$, input at most $D$, and near-ceiling gap at most $e^{-g}$. The standard degree-one rank bound applied to that exterior form forces $|S|\ge(1-o(1))\log a/\log\log a$ under the same cap.

Since $|L|\le a^\theta$ and $d_j\le d_{(k+1)}$ on $L$, one obtains

$$
 \boxed{\quad \log d_{(k+1)}\ge a^{1-\kappa-\theta-o(1)}. \quad}
$$

For fixed $\kappa<1-\theta$, this forces order $\log a/\log\log a$ distinct repeated donors with exponentially large actual exponents $e_j\ge d_j$. It does not merely force one very large maximum. More locally, after any removal of at most $k$ vertices, this same total demand $a^{1-\kappa-o(1)}$ applies separately to every sink SCC of the remaining induced graph, since each is its own reachable set and only outputs to the removed vertices. These sink sets are disjoint, so their exponent budgets cannot be charged to the same physical groups. The argument does not bound the largest base outside the specified capped downstream closure.

## A high-return SCC around an actual maximum

Write $\delta_i=c_i\log2-\log A_i>0$ for the absorption mass at group $i$. For a real $T\ge1$, call $L_T=\{i:B_i/\delta_i\le T\}$ the low region and form the induced graph on its complement. Let $q$ lie outside $L_T$. Starting the forward chain at $q$, if it first visits $L_T$ before a positive return to $q$, immediate absorption at that visited state has conditional probability at least $1/T$. This event implies no positive return. Hence

$$
 \Pr_q(\text{hit }L_T\text{ before positive return or absorption})
 \le T(1-r_q)\le T J_{\rm ext}/B_q.
$$

It follows that the probability of a positive return to $q$ using only vertices outside $L_T$ is at least

$$
 1-(T+1)J_{\rm ext}/B_q.
$$

Every path realising such a return starts by entering the same SCC of the induced high graph as $q$. Thus at least this fraction of the full normalised outgoing mass at $q$ stays inside its high SCC. In particular for an actual maximum $B_q\gg J_{\rm ext}$, choose $T=\varepsilon B_q/J_{\rm ext}$ with fixed $0<\varepsilon<1$ and sufficiently large $B_q/J_{\rm ext}$. Its high SCC then has at least two donors and contains a directed cycle through $q$. The outgoing group mass of $q$ that does not remain within this SCC, including its absorption, is at most $(T+1)J_{\rm ext}$. This conclusion concerns actual weights, not just existence of a high edge. Near the ceiling one also has $\delta_i\ge\log2-e^{-g}$, so vertices of this SCC have actual log-height lower bounds $B_i>(\log2-e^{-g})T$.
