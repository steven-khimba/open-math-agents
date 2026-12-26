# A strict growth loss for any fixed number of upward recipients

Let n be unitary perfect with a=v₂(n), m odd bases and H=log₂ of the largest odd full power. List the odd full powers in increasing order. An upward payment sends a prime power from a successor to a later row. Fix r≥1 and choose any r or fewer odd target primes. Let W be the log of the product of **all upward payments to other targets**, counting every copy. Then, subject to the same fixed-parameter [rational abc input](Height.md) as [Upward](Upward.md),

    H ≪_r (a+W+1) λ_r^m,    λ_r = ((√3)^(r+3) − 1/4000)^(1/(r+3)) < √3,     (1)

The implicit constant includes the abc constant at one fixed parameter depending only on r. The saving is small, but independent of n, the primes and the proportions of their payments. For one recipient [ResidueGrowth](ResidueGrowth.md) gives a better elementary constant.

In particular, if H≥2^((log₂(3)/2−o(1))a), then for every fixed r even after removing the r largest upward recipients by total received weight, the remaining log weight is at least 2^((log₂(√3/λ_r)−o(1))a). This also forces more than r distinct upward targets. It applies at the threshold where the estimate of Upward alone does not force any new targets. This does not exclude slower growth.

## Adjacent deficits

All logs are binary. Use suffix quantities I,L,D=L−I from [Upward](Upward.md), with X the current odd full power, M=X+1=A U, U the payment to later rows, J the part of X supplied from outside the suffix, and K=JA. Primes on symbols indicate subsequent indices. Write N=X'+1. We have

    D X=I+K D',     K I'=I M,      1≤D≤2^c I/M,    c=log(2m).

Set b=log I+c, w=log M, d=log D, k=log K, α=log A,

    f=2b−b'=b−w+k,     h=3b−b''=2f+f'−b.

Since D≥I/X, b−w≤d+c. Hence d+k≤f≤d+k+c and b'≤2b. At positions through m−2 use

    e=4η b + log rad(I U U') + Z + 10c+10,      H₀=h+e,

where (1−η)log z≤log rad(xyz)+Z for positive coprime x+y=z, 0<η<1/2, Z≥1. Subscripts on H₀ below refer to offsets, so H₁=h'+e', and similarly backwards. The notation H without a subscript remains the peak height.

Apply abc to I+(D+K D')=D M. The radical before reduction is bounded by rad(I U U') D A (D+K D'). On reduction one can divide this bound by the common gcd using the middle term, which pays for restoring the original height. Thus

    b ≤ e + d+α+max(d,k+d')
      ≤ e + 2f+f' − min(k+f', d+k').

In particular

    H₀ ≥ 0,    k' ≤ H₀,    min(f,f') ≤ H₀+H₋₁+c.                (2)

The last assertion uses k≤H₋₁ where defined. A further exact identity is f''=3f−2h+h'. At small loss over adjacent steps, at least one of the two f values must therefore be small, and a small f forces f'' small as well.

## Detecting overlap even when alternate steps pay the loss

Eliminating I' and D' gives

    D M N = I(M+N) + R,      R=D(M+N−1)−I+K K' D''>0,           (3)

since D(M−1)>I. There are also two other ways to arrange this equality:

    N(D M−I) = I M + R,         M(D N−I) = I N + R.

For each pair among I,M,N let G be its gcd. In the first form of (3) take the pair M,N. In the next two forms take I,M and I,N respectively. In each chosen form G divides R and the linear factor M+N, D M−I or D N−I. It also divides the remaining product term. **Dividing all three terms by G saves two factors G in the radical bound** because both R and the linear factor can be divided, whereas the height loses only one. Any further gcd can again be charged to R.

In detail the linear factor is bounded above by 2 D N, and R≤4 D N K K' D''. The radical apart from these two factors is at most rad(I U U') D A A'. The largest term before reduction is D M N in (3), and at least I M or I N in the rearranged forms. Since log I=b−c≥w−c, this gives a lower bound 2w−c in all three forms, in logarithmic units. Applying abc with this common bound gives

    log G ≤ 3d+2(w'−w)+2k+2k'+f''+e.                            (4)

Indeed the log of the largest term is at most 4b+1 in every form, and e includes the extra c and numerical constants. Further,

    w'−w ≤ b−f−d'+d+c ≤ 2f+k'+2c+e,
    f'' ≤ 3f+H₁+2e.

Therefore log G ≤ 12f+4H₀+H₁+6e, using 4c≤e.

## Forcing a loss within a fixed window

Write g_i=log gcd(I_i,U_i). For any s with s−2≥1 and s+1≤m−2 put P_s=Σ_{t=s−2}^{s+1}(h_t+2e_t). Each summand is nonnegative and covers both H₀ and e at its own position. By (2) one of f_{s−1},f_s is at most P_s. Apply (4) at that position. Each of its three pairwise gcds has log at most 18P_s. If the position is s this directly controls g_s. Otherwise I_s divides I_{s−1} M_{s−1}, so the other two gcds control g_s together. Thus

    g_s ≤ 40 P_s.                                                  (5)

Take n₀=r+3 consecutive positions starting at j, ending at j+r+2≤m−2, and put i=j+2, l=i+r. Let P be the sum of h_t+2e_t on this window. Let T be the log weight in I_l outside the chosen recipient set. For the r+1 integers I_i,U_i,...,U_(l−1), nominate one integer contributing most to each chosen surviving prime at l. Some integer remains unnominated. Its log is at most

    T + Σ_{s=i}^{l−1} (g_s+log J_s) ≤ T+161P.

Indeed all removed copies are charged to the J_s. Among surviving copies the total outside the largest contributor for a prime is at most the sum of successive overlaps with the cumulative previous contributions, as proved in [Overlap](Overlap.md). This uses no proportion assumption. Each position occurs in at most four P_s and Σ log J_s≤P by (2).

Now 2f≤b+h, so b'≥(3b−H₀)/2 and log U=b−f+log J≥(b−H₀)/2. Hence every listed integer has log at least b_i/2−P−c. Thus b_i≤2T+326P since c≤P. Also b_j≤b_i+P. With s₀=√3 and V_j=b_j+b_(j+1)/s₀, we have

    V_j ≤ 6T+1000P.                                                (6)

## Iterating with changing prime support

The exact potential identity is V_(t+1)=s₀ V_t−h_t/s₀. Using h_t+e_t≥0, then (6), gives

    V_(j+n₀) ≤ s₀^n₀ V_j − P/s₀ + 3 s₀^n₀ Σ e_t
             ≤ (s₀^n₀−1/2000)V_j + 4T + 3 s₀^n₀ Σ e_t.

Take η so small that 12 s₀^n₀ n₀ 2^n₀ η≤1/4000. This is a fixed parameter depending only on r. Partition positions 1 through m−2 into full windows of length n₀ and at most one final short window. At the start of each full window let

    R₀ = a+1+W+Z+10c+10
         + Σ log q over chosen primes previously paid upward.

Here previously means among U_t used to bound radicals in earlier windows, including their one-position lookahead. We have T≤a+1+W since all columns in I_l originate in Y=2^a+1 or in upward payments. Unless a new chosen prime appears in U_j,...,U_(j+n₀), each e_t≤4η b_t+R₀. Since b_t≤2^n₀ V_j we obtain

    V_(j+n₀) ≤ Γ V_j + K R₀,   Γ=s₀^n₀−1/4000,   K=4+3s₀^n₀ n₀.

As Γ≥2, V+K R₀ grows by at most Γ across such a window. On a window introducing a new chosen prime, the increase in R₀ is at most Σ log U_t over the window and lookahead, at most 2^(n₀+1)V_j. Also V_(j+n₀)≤2^n₀ V_j by b'≤2b. Such a window therefore costs a bounded factor depending only on r, and there are at most r of them.

Initially b₁=log Y+c. The final short window and the last transition to b_m cost a bounded factor. The case m=1 follows from I₁=X₁ directly. As b_m≥H, c=O(a+1), the iteration proves (1).

The analytic input here is only the rational abc inequality stated in [Height](Height.md), under the same evidence limitations there. The regrouping, overlap count and iteration are elementary.
