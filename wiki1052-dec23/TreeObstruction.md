# A local obstruction on arbitrary transfer trees

There is no size hypothesis on n here. The cost of the generality is an explicit charge for payments outside the chosen tree edges. The obstruction is local to **one** branch at 2. In particular large payments elsewhere do not enter its bound.

Take a unitary perfect n, a=v₂(n), X_v the full power of an odd prime v, t_v=v₂(X_v+1). Payments to odd q from p have size q^v_q(X_p+1). Choose any rooted tree of distinct odd vertices with a payment on every edge and one additional payment P from 2 to its root r. Use full payments on these selected edges. There is no need to span all odd primes. Define

* I_v and O_v as the products of all remaining incoming and outgoing odd-target payments at v, respectively. Include incoming payments from 2 unless selected.
* W=∏ I_v, V=∏ O_v, B_v=Σ t_u over the subtree at v including v, T=B_r, and l the number of leaves.
* N the number of antichains, including the empty one, and C=1+log₂(N W V).

For any Δ≥1 choose integers m_v and set b_v=Δ B_v−a m_v. Put

    E = max over antichains S of |Σ_{v∈S} b_v|.

**Obstruction.** If M=max_v |b_v| and (l+1) M < a, then at least one of the following holds, with binary logs.

    log P ≤ C Δ + 2 E + log Δ,                                (1)
    a ≤ |b_r| + Δ (2 + log W + log Δ).                       (2)

The use of the maximum over antichains in (1) is important. The accumulated errors along a long path need not be charged separately.

## Proof

Write n_v=m_v−Σ_{u child of v}m_u. Each n_v is nonnegative, since a n_v=Δt_v−b_v+Σ b_u>−a. Their sum is m_r. Use polynomials over the rationals

    F_v(x) = O_v 2^t_v x^n_v ∏_{u child of v}(F_u(x)/I_u) − 1,
    G(x) = (W/I_r) F_r(x),            H(x) = 1+2^a x^Δ.

Then F_v(1)=X_v by induction, G(1)=P W, and G has integral coefficients. Indeed an expansion stops at an antichain S and chooses the positive product at vertices outside the union of the stopped subtrees. Each denominator I_u, u≠r, occurs at most once and cancels. Before specialising powers of 2 the coefficient has magnitude ≤ W V. The binary and x exponents for S are

    T−Σ_{v∈S} B_v,             m_r−Σ_{v∈S} m_v.

Also 2^T V/(P W)=∏_v(1+1/X_v) lies strictly between 1 and 2, by multiplying the row equations and bounding by the full abundance of n. Thus

    T−1 < log G(1),             log P ≤ T + log V.

If m_r=0 then Δ T=b_r, so (1) holds by E≥|b_r|. Otherwise G has degree at most m_r and has a positive root. Choose a vertex with n_v>0. Its polynomial is −1 at zero and positive at 1. At a root in (0,1) of a child's polynomial its parent takes value −1, so a zero propagates to the root by continuity.

Factor H=K L with K the primitive gcd of G,H normalised at zero. At a root of H the binary exponent of the magnitude of the specialised monomial before its coefficient is

    (b_r − Σ_{v∈S} b_v)/Δ.

Let u and z be the minimum and maximum of the numerator over S. They bracket zero by S={r}, and z−u≤2E. As in the [univariate product argument](VariableBranching.md), the nonzero rational product of G over the roots of L multiplied by 2^(−u) is a nonzero integer. Its log absolute value is at most Δ log(N W V)+z−u. Its p-adic valuation for P=p^v is at least min(v_p(L(1)),v). If (1) fails the derivative argument there gives |G(1)/K(1)|≤W Δ.

If (2) fails then D=a/Δ>2+log Δ. The positive root of G is absent from H, so deg K≤m_r−1 and log |K(1)|≤D(m_r−1)+1. Therefore

    log |G(1)/K(1)| > D−|b_r|/Δ−2 > log(W Δ),

a contradiction. This proves the obstruction.

## A bound using the number of independent approximating parameters

Suppose for some s≥1, real λ_i, integers h_vi and integers c_v,

    |B_v − c_v a − Σ_{i=1}^s h_vi λ_i| ≤ e,
    Σ_i |h_vi| ≤ J,                 J ≥ 1.

Put A=C+s+e. Then

    T ≤ 2A + 64 (l+1) J a (A/a)^(1/(s+1)).                  (3)

One can always take s equal to the vertex count, J=1, e=0. Clusters of similar costs modulo a, or a few common steps, can reduce s. For a fixed number of steps with bounded coefficients and leaves, (3) is a power saving whenever A=o(a).

Indeed T≤a+1+log W+1≤a+2A. For A≥a use instead T≤a+log W+2≤2A since s≥1. Otherwise let L₀=floor((a/A)^(1/(s+1))). If L₀≤16(l+1)J then (3) is immediate. Otherwise simultaneous approximation of the λ_i/a gives 1≤Δ≤L₀^s with |Δ λ_i−a z_i|≤a/L₀ for integers z_i. Set m_v=Δ c_v+Σ h_vi z_i. Then

    M ≤ Δ e + J a/L₀ ≤ (1+J)a/L₀,      E ≤ l M.

Hence (l+1)M<a. Also a/Δ≥A L₀ and log Δ≤s log L₀≤A L₀/2, so (2) fails. Using (1) gives

    T ≤ 1 + log W + CΔ + 2 l (1+J)a/L₀ + log Δ.

Since CΔ and log Δ are each ≤ a/L₀ and 1/L₀ ≤ 2(A/a)^(1/(s+1)), this implies (3).

This concerns a single chosen tree. A family may spread its total cost over many trees, have large off-tree payments or have many independent subtree costs. There is no uniform bound on a here.
