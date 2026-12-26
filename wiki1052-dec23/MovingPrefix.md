# A strict prefix gap without a condition on v₂(a)

Suppose there is a sequence of unitary perfect numbers with a=v₂(n) tending to infinity, n/8^a bounded above and the number b of distinct prime factors of Y=2^a+1 bounded. Use the [assignment notation](SparseComplement.md). No restriction on v₂(a) is needed.

After subsequence selection the Mersenne indices stabilising among children of seed rows form an infinite set I. Let h be the number of seed rows receiving infinitely many indices in I, labelling the rows consistently on the subsequence. For all sufficiently large k in I put S=Σ_{i in I, i<k} i. Then

    k ≤ D_h/(D_h+1) · S + O(1),    D_h = max(1,2^h−2).           (1)

The first three coefficients are 1/2, 2/3 and 6/7. Constants may depend on the stabilised data. This strengthens the coefficient one from [real approximation alone](Depth.md). When v₂(a) grows, the separate [joint estimate](JointPrefix.md) is stronger for h≥2. The new argument uses the order of vanishing at 2 of the full product, even if individual seed primes have no large power of two dividing their predecessor.

## Stabilisation in both absolute values

Write X_r=r^v_r(n) for a seed row. Since C=Σ_{r|Y prime} v₂(X_r+1)≤2b, the [nonseed estimate](SparseComplement.md) gives

    (9/2)^N W^(1/20) ≤ 162 · 2^(E+2b−1).

Thus N, W and the product of the B_q are bounded. Fix the number of seed rows and label them in increasing order of base. Pass to subsequences so each X_r is fixed or tends to infinity, the seed costs and remainders u_r are fixed, and V=∏ X_r/Y is fixed since it divides W. The finitely many children with B_q>1 can be labelled so their row and B_q are fixed and each t_q is fixed or tends to infinity. Stabilise also the parity of the number of all children on each row. Mersenne children have distinct prime indices because 2^i−1 is prime only for prime i. Diagonally stabilise for each fixed index its absence or its assigned seed row. This defines I and a partition by rows. All stabilisations of a finite initial segment hold eventually, with no assertion of simultaneous stabilisation of the whole infinite set.

For the real limit, absorb each fixed row X_r as an exact constant. On the divergent rows write X_r=(X_r+1)·X_r/(X_r+1) and expand X_r+1 as its fixed even multiplier times its children. Absorb the fixed non-Mersenne children as constants. Extract 2^t from each other child and B_q from each moving non-Mersenne child. With a fixed positive integer G and total extracted exponent T this gives

    V(2^a+1) = G 2^T ∏_{divergent rows} X_r/(X_r+1)
                         · ∏_{extracted children} (1−1/(B_q 2^t_q)).

The products are bounded below by a positive constant, since there are boundedly many non-Mersenne children and the distinct Mersenne indices have Σ 2^(−i) ≤ 1/2. Hence a−T is bounded and may be fixed. The product on the right after removing G 2^T tends to the product over the limiting Mersenne indices on divergent rows. This follows by the uniform geometric tail bound. If these indices were finite, they would all eventually occur, and the product at each such stage would be strictly below that limit because of the divergent rows. But the left after division is V 2^(a−T)(1+2^(−a))/G, strictly above its limit. Therefore I is infinite. Restoring any fixed-row Mersenne factors gives fixed positive integers A,B such that

    ∏_{i in I}(1−2^(−i)) = B/A.

For the binary limit, retain only the h rows with infinite limiting sets I_j. On each, absorb all fixed non-Mersenne children into the fixed even multiplier, and replace each moving non-Mersenne child by −1 modulo every fixed power of 2 eventually. Mersenne children outside any stabilised prefix also contribute −1 each, with sign determined by the stabilised parity. There are thus fixed signed nonzero even integers c_j with v₂(c_j) in {1,2} such that, writing

    z_j(k) = c_j ∏_{i in I_j, i<k} (1−2^i),

we have X_j ≡ z_j(k)−1 modulo 2^k eventually for each fixed k. This uses the sign from *all* Mersenne children, including those in the prefix. Each remaining row has finite limiting set and gives a fixed odd nonzero signed factor in the binary limit by the same calculation. Write C₀ for their product. Then

    F(k) = C₀ ∏_{j=1}^h (z_j(k)−1) − V ≡ 0 mod 2^k,

because ∏ X_r = V(2^a+1). For sufficiently large k in I the next index l in I is at least k+2. Exactly one z_j changes from k to l, being multiplied by 1−2^k. Consequently

    v₂(F(l)−F(k)) = k + v₂(c_j).

To infer the exact valuation even when l=k+2, observe that F(l) is divisible by 2^(l+1). In fact using the next index after l shows the difference has valuation ≥l+1 and the later F is divisible by at least 2^(l+1). Hence

    v₂(F(k)) = k + v₂(c_j).                                      (2)

## Why the real error cannot stay bounded

Write Q=∏_{i in I, i<k}(2^i−1). The positive integer

    d = A Q − B 2^S

satisfies d ≤ 2A 2^(S−k) by the geometric tail. If t is the previous index before k, then d+B 2^S is divisible by 2^t−1. Every positive multiple of 2^t−1 has at least t binary ones by [cyclic carrying](SparseComplement.md). Hence

    t ≤ popcount(d) + popcount(B),     S−k ≥ t−O(1).             (3)

In particular S−k tends to infinity. This also improves the real-only estimate for arbitrary rational products with distinct increasing integer indices.

## Eliminating an arbitrary initial group of rows

At each k order the h rows by s_j=Σ_{i in I_j, i<k} i, smallest first. Write p_j=s_1+...+s_j with p_0=0. Denote by Z and P the products of z_i and z_i−1 respectively, using subscripts u for the first j rows and w for the remaining rows. For 0≤j<h put p=p_j and s=s_(j+1). Then Z=λ Q with λ signed and |λ|=∏ |c_i|. Consider the integer

    R = A Z_u F(k) − C₀ P_u λ B 2^S.

The first term has valuation k+O(1) by (2), uniformly in j. The second has valuation S+O(1). By (3) the valuations eventually differ, so R is nonzero and |R|≥2^k. Expanding instead by the real error gives

    R = A C₀ Z_u P_u (P_w−Z_w) − A V Z_u + C₀ P_u λ d.

Both |Z_u| and |P_u| are O(2^p). Every term of P_w−Z_w omits at least one z_i with s_i≥s, so this difference is O(2^(S−p−s)). It follows that

    k ≤ p + max(S−s, S−k) + O(1),
    min(s_(j+1), k) ≤ p_j + S−k + O(1).                          (4)

Choose Δ=S−k+K with a fixed positive K covering the errors in (4). Until the first s_(j+1)≥k, induction gives p_j≤(2^j−1)Δ. If such a row occurs, k≤2^j Δ≤2^(h−1)Δ. Otherwise S≤(2^h−1)Δ, giving k≤(2^h−2)Δ+K. These give (1).

The lemma constrains every fixed finite number of infinite rows. It permits dense index sets, growing b and larger n/8^a. It gives no universal bound on a.

## Finite version for arbitrary size and support

This version requires no limiting data, bound on b or bound on n. Select f≥1 assigned seed children q with t_q≥2. Let k be their least t_q. Write h for the number of seed rows hit, J for the product of X_r on untouched seed rows, H=∏ B_q over the selection, and V=∏ X_r/Y as before. Put

    z_i = (−1)^(number selected on i) (X_i+1)/∏_{selected on i} q,
    s_i = log |z_i|,   S = Σ s_i,   L = a−Σ_{selected} t_q.

Order the hit rows by increasing s_i. The total dyadic budget gives L≥0. Suppose the minimum m of t_q+v₂(z_i) over selected children on their respective rows is attained just once, and a>m. Require L≥k and

    L ≠ m + Σ_{i≤j} v₂(z_i)   for each 0≤j<h.                     (5)

This excludes at most h values of L. In particular L>k+2h suffices. Then

    k ≤ D_h/(1+D_h) · S + log(JH) + log(4^h + V + 2^h(f+h+1)).  (6)

For the proof use the same Z,P notation as above. Write σ=sign Z. All B_q are odd since t_q≥2. In the product ∏ X_r=V(2^a+1), replace each hit row by

    X_i = z_i ∏_{selected on i}(1−B_q 2^t_q) − 1.

The constant term is JP. Every linear term has valuation t_q+v₂(z_i) since the other constant factors are odd. Higher terms have valuation strictly above m, even when two selected children share a row. Thus v₂(JP−V)=m by uniqueness and a>m. Also

    d = JH |Z| − V 2^L,    0 < d ≤ JH |Z| (f+h+1) 2^(−k).

Indeed the ratio V 2^L/(JH |Z|) is the product of 2^a/Y, all hit-row X_i/(X_i+1) and the selected 1−1/(B_q 2^t_q). Each loses at most 2^(−k).

For each proper prefix u of j rows, with complement w, (5) gives

    2^k ≤ |H Z_u (JP−V) − P_u σ V 2^L|.

Expand by the real error as before.

    H Z_u (JP−V) − P_u σ V 2^L
       = H J Z_u P_u (P_w−Z_w) − H V Z_u + P_u σ d.

Using |P_u|≤2^j |Z_u| and |P_w−Z_w|≤2^(h−j)|Z_w| 2^(−s_(j+1)), its absolute value is at most

    (4^h+V+2^h(f+h+1)) JH 2^(p_j+S−min(s_(j+1),k)).

Now (4) holds with Δ=S−k+log(JH)+log(4^h+V+2^h(f+h+1)). Applying the same induction, if no row reaches k we have S≤(2^h−1)Δ. Otherwise k≤2^(h−1)Δ. Both imply (6).
